"""Case management utilities."""
import json
import os
from datetime import datetime
from typing import Dict, Any


class Case:
    """Represents a legal case."""
    def __init__(self, case_id: str, defendant_name: str, *,
                 plaintiff_name: str = "", description: str = ""):
        self.case_id = case_id
        self.defendant_name = defendant_name
        self.plaintiff_name = plaintiff_name
        self.description = description
        self.created = datetime.now().isoformat()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "case_id": self.case_id,
            "defendant_name": self.defendant_name,
            "plaintiff_name": self.plaintiff_name,
            "description": self.description,
            "created": self.created,
        }

    def save(self, filepath: str) -> None:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=2)

    @classmethod
    def load(cls, filepath: str) -> "Case":
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        instance = cls(
            data["case_id"],
            data["defendant_name"],
            plaintiff_name=data.get("plaintiff_name", ""),
            description=data.get("description", "")
        )
        instance.created = data.get("created", instance.created)
        return instance
