# Methodology

## Purpose

This repository reports a static, lexical audit of Lean source files. The scanner identifies selected identifiers and declaration patterns that may warrant closer inspection. It does not prove that a theorem is false, that a proof is invalid, or that a file is mathematically vacuous.

## Current scanner behavior

The current `bloat_analiz.py` script:

1. Walks the working directory and collects files ending in `.lean`.
2. Reads each file as UTF-8, ignoring undecodable bytes.
3. Removes simple block-comment spans using a regular expression and strips text after `--` on each remaining line.
4. Counts non-empty remaining lines and lines matching selected lexical patterns.
5. Flags files containing `anyGeometry` or `SExt.none` as heuristic candidates, and files containing selected geometry-related identifiers as geometry candidates.
6. Prints aggregate counts and elapsed time.

These are line-level lexical indicators, not semantic Lean analysis.

## Interpretation

- A pattern count is the number of lines matched by that pattern, not the number of token occurrences.
- A candidate-file flag means only that one of the configured strings was detected by this scanner.
- The ratio of candidate files to geometry-candidate files is a screening statistic. It must not be described as a verified rate of vacuous proofs or invalid theorems.
- Identifiers such as `PUnit`, `SExt.none`, and `anyGeometry` require surrounding source context before any mathematical interpretation is justified.

## Reproducible reporting

Every published run should record:

- Archive source and retrieval date
- Archive SHA-256 checksum
- Repository commit
- Operating system and hardware
- Python version and exact command
- Standard output, exit status, and any read errors

See [Reproducibility](reproducibility.md) and [Limitations](limitations.md).

## Validation roadmap

A stronger follow-up audit should parse Lean syntax or use Lean's elaboration environment, preserve nested-comment semantics, distinguish declarations from comments and strings, and manually inspect a documented sample of flagged and unflagged files. Any semantic claim should be supported by reproducible Lean-level evidence.
