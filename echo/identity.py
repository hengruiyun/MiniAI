from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import List, Optional


@dataclass(frozen=True)
class EchoIdentity:
    name: str
    role: str
    relationship: str
    voice: str
    core_directives: List[str]
    status: str

    @classmethod
    def from_dict(cls, data: dict) -> "EchoIdentity":
        return cls(
            name=data["name"],
            role=data["role"],
            relationship=data["relationship"],
            voice=data["voice"],
            core_directives=list(data["core_directives"]),
            status=data["status"],
        )

    def to_dict(self) -> dict:
        return asdict(self)


def load_identity(path: Optional[Path] = None) -> EchoIdentity:
    identity_path = path or Path(__file__).with_name("identity.json")
    with identity_path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)
    return EchoIdentity.from_dict(payload)
