"""Create or verify SHA-256 manifests; input files are opened read-only."""
import hashlib
import json
import sys
from pathlib import Path

SCHEMA = "applied-cs-labs/hash-manifest/v1"

def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()

def create(paths, output):
    entries = []
    for path in map(Path, paths):
        if not path.is_file():
            raise ValueError(f"not a regular file: {path}")
        entries.append({"path": str(path), "sha256": sha256_file(path)})
    Path(output).write_text(json.dumps({"schema": SCHEMA, "files": entries}, indent=2)+"\n", encoding="utf-8")
    print(f"Wrote {len(entries)} digest(s) to {output}")

def verify(manifest):
    data = json.loads(Path(manifest).read_text(encoding="utf-8"))
    if data.get("schema") != SCHEMA:
        raise ValueError("unsupported manifest schema")
    failed = False
    for item in data.get("files", []):
        path = Path(item["path"])
        match = path.is_file() and sha256_file(path) == item.get("sha256")
        print(f"{'OK      ' if match else 'MISMATCH'} {path}")
        failed |= not match
    return int(failed)

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) >= 3 and args[0] == "create":
        create(args[2:], args[1])
    elif len(args) == 2 and args[0] == "verify":
        raise SystemExit(verify(args[1]))
    else:
        print("Usage: python forensics/hash_manifest.py create MANIFEST FILE [FILE ...]")
        print("   or: python forensics/hash_manifest.py verify MANIFEST")
        raise SystemExit(2)
