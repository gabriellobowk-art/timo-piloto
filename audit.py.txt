from __future__ import annotations
import hashlib
import json
from datetime import datetime, timezone

GENESIS = "0" * 64

def canonical(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, default=str).encode("utf-8")

def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def chain_entry(prev_hash: str, payload: dict, ts: str | None = None) -> dict:
    ts = ts or datetime.now(timezone.utc).isoformat(timespec="seconds")
    body = {"prev": prev_hash, "ts": ts, "payload": payload}
    return {**body, "hash": sha256_hex(canonical(body))}

def verify_chain(entries: list[dict]) -> bool:
    prev = GENESIS
    for e in entries:
        body = {k: e[k] for k in ("prev", "ts", "payload")}
        if e["prev"] != prev or e["hash"] != sha256_hex(canonical(body)):
            return False
        prev = e["hash"]
    return True
