from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


@dataclass
class EventRecord:
    event_type: str
    payload: dict[str, Any]
    timestamp: str
    prev_hash: str
    hash_value: str


class AppendOnlyEventLog:
    """Tamper-evident append-only log using per-record hash chaining."""

    def __init__(self, file_path: str = "backend/audit_log/events.jsonl") -> None:
        self.path = Path(file_path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("", encoding="utf-8")

    def append(self, event_type: str, payload: dict[str, Any]) -> EventRecord:
        prev_hash = self._get_last_hash()
        timestamp = datetime.now(timezone.utc).isoformat()
        canonical = json.dumps(
            {
                "event_type": event_type,
                "payload": payload,
                "timestamp": timestamp,
                "prev_hash": prev_hash,
            },
            sort_keys=True,
            separators=(",", ":"),
        )
        hash_value = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        record = {
            "event_type": event_type,
            "payload": payload,
            "timestamp": timestamp,
            "prev_hash": prev_hash,
            "hash": hash_value,
        }
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record) + "\n")
        return EventRecord(**record)

    def verify_chain(self) -> bool:
        prev_hash = "GENESIS"
        for line in self.path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            record = json.loads(line)
            canonical = json.dumps(
                {
                    "event_type": record["event_type"],
                    "payload": record["payload"],
                    "timestamp": record["timestamp"],
                    "prev_hash": record["prev_hash"],
                },
                sort_keys=True,
                separators=(",", ":"),
            )
            recomputed = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
            if record["prev_hash"] != prev_hash or record["hash"] != recomputed:
                return False
            prev_hash = record["hash"]
        return True

    def _get_last_hash(self) -> str:
        lines = [line for line in self.path.read_text(encoding="utf-8").splitlines() if line.strip()]
        if not lines:
            return "GENESIS"
        return json.loads(lines[-1])["hash"]
