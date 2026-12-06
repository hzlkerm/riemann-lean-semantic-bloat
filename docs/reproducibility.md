# Reproducibility

This checklist is intended to make each reported audit run independently verifiable.

## Before running

Record:

- Archive source URL and retrieval date
- Archive filename(s) and total size
- SHA-256 checksum of the downloaded archive
- Repository commit SHA
- Operating system and version
- CPU model and available memory
- Python version

## Run

From the repository root, run:

```bash
python3 bloat_analiz.py
```

Record the exact command, complete standard output, exit status, and any warnings or errors. Do not report only selected metrics.

## Run record template

| Field | Value |
|---|---|
| Date (UTC) | |
| Archive source | |
| Archive SHA-256 | |
| Repository commit | |
| OS / version | |
| CPU | |
| RAM | |
| Python version | |
| Command | |
| Exit status | |
| Output log | |

## Interpretation

The current script produces lexical, line-based indicators. Re-running it with the same source tree and software environment should reproduce the same counts, but elapsed time may vary. A matching checksum establishes archive identity, not the validity of any mathematical conclusion.
