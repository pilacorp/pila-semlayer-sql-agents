"""Append-only store of paid model turns: results-store/<run>/turns.jsonl plus shared blobs.

Nothing here rewrites or deletes a line. A turn is found again by its content key, in any run.
"""

from __future__ import annotations

import fcntl
import gzip
import hashlib
import json
import os
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterable, Iterator

from grounded_bench.submit_scoring import decode_rows, encode_rows

INLINE_ROWS = 50
STORED_ROWS = 1000  # queries that decide no score; the chosen and the last query keep every row
GZIP_ABOVE = 20_000  # bytes


def digest(data: bytes | str) -> str:
    return hashlib.sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def canonical(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def content_key(**parts: Any) -> str:
    return digest(canonical(parts))


class ResultsStore:
    def __init__(self, root: Path, secrets: Iterable[str] = ()):
        self.root, self.blobs = Path(root), Path(root) / "blobs"
        self.secrets = [s for s in secrets if s]
        self.blobs.mkdir(parents=True, exist_ok=True)

    # -- blobs ---------------------------------------------------------------------------------
    def put_blob(self, obj: Any) -> str:
        data = canonical(obj).encode()
        name = digest(data)
        path = self.blobs / f"{name}.json{'.gz' if len(data) > GZIP_ABOVE else ''}"
        if not path.exists():
            tmp = path.with_name(f"{path.name}.{os.getpid()}-{os.urandom(4).hex()}.tmp")
            with tmp.open("wb") as fh:
                fh.write(gzip.compress(data, mtime=0) if path.suffix == ".gz" else data)
                fh.flush()
                os.fsync(fh.fileno())
            tmp.replace(path)
        return name

    def get_blob(self, name: str) -> Any:
        plain = self.blobs / f"{name}.json"
        return json.loads(plain.read_bytes() if plain.exists()
                          else gzip.decompress(plain.with_name(plain.name + ".gz").read_bytes()))

    def put_rows(self, rows: list[tuple] | None, keep_all: bool = True) -> dict[str, Any] | list | None:
        if rows is None:
            return None
        kept = encode_rows(rows if keep_all else rows[:STORED_ROWS])
        return kept if len(kept) <= INLINE_ROWS else {"blob": self.put_blob(kept), "stored": len(kept)}

    def load_rows(self, stored: Any) -> list[tuple]:
        return decode_rows(self.get_blob(stored["blob"]) if isinstance(stored, dict) else stored)

    # -- lines ---------------------------------------------------------------------------------
    def append(self, path: Path, record: dict[str, Any]) -> None:
        """One line, on disk before this returns. A torn last line from a crash stays, on its own line."""
        line = json.dumps(record, ensure_ascii=False)
        for secret in self.secrets:
            line = line.replace(secret, "[redacted]")
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() and (packed := path.with_name(path.name + ".gz")).exists():
            tmp = path.with_name(path.name + ".tmp")
            tmp.write_bytes(gzip.decompress(packed.read_bytes()))
            tmp.replace(path)
        with path.open("ab+") as fh:
            fcntl.flock(fh, fcntl.LOCK_EX)
            size = fh.seek(0, os.SEEK_END)
            if size:
                fh.seek(size - 1)
                if fh.read(1) != b"\n":
                    fh.write(b"\n")
            fh.write(line.encode() + b"\n")
            fh.flush()
            os.fsync(fh.fileno())

    @staticmethod
    def read(path: Path) -> Iterator[dict[str, Any]]:
        """Lines of a .jsonl file, or of its .gz when only that is present. Torn lines are skipped."""
        packed = path.with_name(path.name + ".gz")
        if path.exists():
            fh = path.open("rb")
        elif packed.exists():
            fh = gzip.open(packed, "rb")
        else:
            return
        with fh:
            for line in fh:
                try:
                    yield json.loads(line)
                except ValueError:
                    continue

    def runs(self) -> list[str]:
        return sorted({p.parent.name for p in self.root.glob("*/turns.jsonl*") if p.suffix in (".jsonl", ".gz")})

    def turns(self, run: str) -> Iterator[dict[str, Any]]:
        return self.read(self.root / run / "turns.jsonl")

    def attempts(self, run: str) -> Iterator[dict[str, Any]]:
        return self.read(self.root / run / "attempts.jsonl")

    def find(self, keys: set[str]) -> dict[str, tuple[str, dict[str, Any]]]:
        """key -> (run, turn) over all runs, first paid copy wins."""
        found: dict[str, tuple[str, dict[str, Any]]] = {}
        for run in self.runs():
            for turn in self.turns(run):
                if turn["key"] in keys and (turn["key"] not in found or not turn.get("reused_from")):
                    found.setdefault(turn["key"], (run, turn))
        return found

    @contextmanager
    def only_runner_for(self, model: str) -> Iterator[None]:
        """Two processes on one model could pay for the same turn twice."""
        with (self.root / f"{model.replace('/', '_')}.lock").open("w") as fh:
            try:
                fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise SystemExit(f"another runner is already using {model} on this store") from None
            yield

    # -- turn cap ------------------------------------------------------------------------------
    def turns_started(self) -> int:
        """Every started attempt, over all runs: the ledger, or the stored turns if they are more."""
        ledger = sum(1 for _ in self.read(self.root / "turn-ledger.jsonl"))
        names = {p.parent.name for p in self.root.glob("*/*.jsonl*")}
        stored = sum(1 for run in names for t in self.turns(run) if not t.get("reused_from"))
        return max(ledger, stored + sum(1 for run in names for _ in self.attempts(run)))

    def unbooked_turns(self) -> int:
        """Turns in the store that the ledger does not list (0 unless the ledger was lost)."""
        return self.turns_started() - sum(1 for _ in self.read(self.root / "turn-ledger.jsonl"))

    def start_turn(self, entry: dict[str, Any], cap: int, unbooked: int = 0) -> bool:
        """Book one attempt in the ledger; False, booking nothing, once the cap is reached."""
        path = self.root / "turn-ledger.jsonl"
        with (self.root / "ledger.lock").open("w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if unbooked + sum(1 for _ in self.read(path)) >= cap:
                return False
            self.append(path, entry)
            return True
