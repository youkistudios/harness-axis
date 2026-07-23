import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from harness_axis.cli import main as cli_main
from harness_axis.core import forge_plan, review, scan, verify, write_manifest

ROOT = Path(__file__).parents[1]
FIXTURE = ROOT / "fixtures" / "synthetic-small"


class HarnessAxisTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.target = self.tmp / "target"
        shutil.copytree(FIXTURE, self.target)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_review_creates_verified_complete_run(self):
        out = self.tmp / "run"
        result = review(self.target, out, 100, 1_000_000)
        self.assertEqual(result["status"], "COMPLETE")
        self.assertTrue((out / "HARNESS-AXIS.html").is_file())
        self.assertTrue(verify(out)["ok"])

    def test_target_is_unchanged(self):
        before = scan(self.target, 100, 1_000_000)["snapshot_id"]
        review(self.target, self.tmp / "run", 100, 1_000_000)
        after = scan(self.target, 100, 1_000_000)["snapshot_id"]
        self.assertEqual(before, after)

    def test_output_inside_target_rejected(self):
        with self.assertRaisesRegex(ValueError, "outside target"):
            review(self.target, self.target / "run", 100, 1_000_000)

    def test_existing_output_rejected(self):
        out = self.tmp / "run"; out.mkdir()
        with self.assertRaisesRegex(ValueError, "must not already exist"):
            review(self.target, out, 100, 1_000_000)

    def test_partial_is_explicit(self):
        out = self.tmp / "run"
        review(self.target, out, 1, 1_000_000)
        coverage = json.loads((out / "COVERAGE.json").read_text())
        self.assertEqual(coverage["status"], "PARTIAL")
        self.assertTrue(coverage["limit_reached"])

    def test_symlink_not_followed(self):
        (self.target / "outside-link").symlink_to(self.tmp)
        result = scan(self.target, 100, 1_000_000)
        self.assertIn("outside-link", result["coverage"]["symlinks_not_followed"])
        self.assertFalse(any(r["path"].startswith("outside-link/") for r in result["artifacts"]))

    def test_symlink_target_is_bound_into_snapshot(self):
        link = self.target / "route"
        link.symlink_to("docs/source.md")
        before = scan(self.target, 100, 1_000_000)["snapshot_id"]
        link.unlink(); link.symlink_to("generated/source-copy.md")
        after = scan(self.target, 100, 1_000_000)["snapshot_id"]
        self.assertNotEqual(before, after)

    def test_text_budget_exhaustion_is_partial(self):
        out = self.tmp / "run"
        review(self.target, out, 100, 10)
        coverage = json.loads((out / "COVERAGE.json").read_text())
        self.assertEqual(coverage["status"], "PARTIAL")
        self.assertTrue(coverage["content_skipped"])

    def test_excluded_directory_is_visible_and_partial(self):
        (self.target / "build").mkdir(); (self.target / "build" / "hidden.md").write_text("hidden")
        out = self.tmp / "run"; review(self.target, out, 100, 1_000_000)
        coverage = json.loads((out / "COVERAGE.json").read_text())
        self.assertEqual(coverage["status"], "PARTIAL")
        self.assertIn("build", coverage["excluded_directories"])

    def test_finds_authority_conflict_missing_ref_and_duplicate(self):
        result = scan(self.target, 100, 1_000_000)
        ids = {f["id"] for f in result["findings"]}
        self.assertTrue({"AUTHORITY-CANDIDATES", "MISSING-REFERENCE", "DUPLICATE-BYTES"}.issubset(ids))

    def test_static_score_is_capped(self):
        out = self.tmp / "run"; review(self.target, out, 100, 1_000_000)
        score = json.loads((out / "SCORE.json").read_text())
        self.assertLessEqual(score["score"], 40)
        self.assertIsNone(score["maturity_band"])
        self.assertFalse(score["ranking_eligible"])

    def test_manifest_detects_tamper(self):
        out = self.tmp / "run"; review(self.target, out, 100, 1_000_000)
        (out / "SCORE.json").write_text("{}\n")
        with self.assertRaisesRegex(ValueError, "manifest mismatch"):
            verify(out)

    def test_manifest_cannot_omit_required_artifact(self):
        out = self.tmp / "run"; review(self.target, out, 100, 1_000_000)
        lines = [line for line in (out / "MANIFEST.sha256").read_text().splitlines() if not line.endswith("  WIRES.json")]
        (out / "MANIFEST.sha256").write_text("\n".join(lines) + "\n")
        with self.assertRaisesRegex(ValueError, "required artifacts"):
            verify(out)

    def test_manifest_rejects_path_traversal(self):
        out = self.tmp / "run"; review(self.target, out, 100, 1_000_000)
        with (out / "MANIFEST.sha256").open("a") as handle:
            handle.write("0" * 64 + "  ../outside\n")
        with self.assertRaisesRegex(ValueError, "unsafe manifest path"):
            verify(out)

    def test_manifest_rejects_unlisted_artifact(self):
        out = self.tmp / "run"; review(self.target, out, 100, 1_000_000)
        (out / "injected.html").write_text("<script>bad()</script>")
        with self.assertRaisesRegex(ValueError, "inventory mismatch"):
            verify(out)

    def test_atlas_rejects_dangling_output_symlink(self):
        run = self.tmp / "run"; review(self.target, run, 100, 1_000_000)
        out = self.tmp / "atlas.html"; out.symlink_to(self.tmp / "missing")
        self.assertEqual(cli_main(["atlas", str(run), "--target", str(self.target), "--output", str(out)]), 2)

    def test_atlas_rejects_output_inside_frozen_run(self):
        run = self.tmp / "run"; review(self.target, run, 100, 1_000_000)
        self.assertEqual(cli_main(["atlas", str(run), "--target", str(self.target), "--output", str(run / "extra.html")]), 2)
        self.assertFalse((run / "extra.html").exists())

    def test_atlas_rejects_symlinked_output_parent(self):
        run = self.tmp / "run"; review(self.target, run, 100, 1_000_000)
        real = self.tmp / "real"; real.mkdir(); link = self.tmp / "linked"; link.symlink_to(real)
        self.assertEqual(cli_main(["atlas", str(run), "--target", str(self.target), "--output", str(link / "atlas.html")]), 2)
        self.assertFalse((real / "atlas.html").exists())

    def test_atlas_escapes_self_consistent_hostile_sidecars(self):
        run = self.tmp / "run"; review(self.target, run, 100, 1_000_000)
        score = json.loads((run / "SCORE.json").read_text()); score["score"] = "<script>alert(1)</script>"
        (run / "SCORE.json").write_text(json.dumps(score))
        coverage = json.loads((run / "COVERAGE.json").read_text()); coverage["files_observed"] = "<img src=x onerror=alert(1)>"
        (run / "COVERAGE.json").write_text(json.dumps(coverage))
        write_manifest(run)
        out = self.tmp / "atlas.html"
        self.assertEqual(cli_main(["atlas", str(run), "--target", str(self.target), "--output", str(out)]), 0)
        html = out.read_text()
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertNotIn("<img src=x onerror=alert(1)>", html)

    def test_forge_is_plan_only_and_baseline_bound(self):
        run = self.tmp / "run"; review(self.target, run, 100, 1_000_000)
        out = self.tmp / "plan"
        result = forge_plan(run, self.target, self.target / "change.json", out)
        plan = json.loads((out / "PLAN.json").read_text())
        approvals = json.loads((out / "APPROVALS.json").read_text())
        self.assertFalse(result["mutation_supported"])
        self.assertFalse(plan["mutation_supported"])
        self.assertFalse(approvals["grants_mutation"])
        self.assertEqual(plan["baseline_snapshot_id"], verify(run)["snapshot_id"])

    def test_forge_rejects_unsafe_change_path(self):
        run = self.tmp / "run"; review(self.target, run, 100, 1_000_000)
        change = self.tmp / "bad.json"; change.write_text('{"paths":["../escape"]}')
        with self.assertRaisesRegex(ValueError, "safe target-relative"):
            forge_plan(run, self.target, change, self.tmp / "plan")

    def test_forge_rejects_output_inside_run_or_target(self):
        run = self.tmp / "run"; review(self.target, run, 100, 1_000_000)
        change = self.target / "change.json"
        with self.assertRaisesRegex(ValueError, "frozen run"):
            forge_plan(run, self.target, change, run / "plan")
        with self.assertRaisesRegex(ValueError, "reviewed target"):
            forge_plan(run, self.target, change, self.target / "plan")

    def test_commands_reject_wrong_target_identity(self):
        run = self.tmp / "run"; review(self.target, run, 100, 1_000_000)
        other = self.tmp / "other"; other.mkdir()
        with self.assertRaisesRegex(ValueError, "does not match"):
            forge_plan(run, other, self.target / "change.json", self.tmp / "plan")


if __name__ == "__main__":
    unittest.main()
