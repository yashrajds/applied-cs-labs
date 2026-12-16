# File Integrity Lab

A standard-library utility that builds a JSON manifest containing SHA-256 digests for explicitly selected files, then checks those digests later.

## Use

```bash
python forensics/hash_manifest.py create evidence.json ./sample.bin
python forensics/hash_manifest.py verify evidence.json
```

The command reads input files without changing them. Keep the manifest with the files you want to verify.

## Computational ideas

- Streaming large files in fixed-size blocks
- Cryptographic hashing and deterministic serialization
- Comparing expected and observed state

## Scope

A matching digest can show that the bytes match a prior manifest. It does not establish provenance, acquisition time, chain of custody, or who handled a file.
