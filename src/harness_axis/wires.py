"""Static relationship projection; references never imply activation."""
from typing import Any

def edges(observations: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [item for item in observations if item.get("type") == "reference"]
