# Limitations

This project is a lexical screening tool. Its output should be interpreted as a set of leads for further review, not as a formal assessment of proof correctness.

## Known limitations

- **No Lean parser:** the scanner does not parse Lean syntax, elaborate declarations, or inspect proof terms.
- **Comment handling:** the regular-expression removal of block comments does not correctly model nested Lean block comments. Line comments and block comments inside strings can also produce misleading results.
- **Line-based counts:** each pattern is counted at most once per line, regardless of how many occurrences appear on that line.
- **Heuristic labels:** the presence of `anyGeometry` or `SExt.none` does not establish that a file, theorem, or proof is vacuous.
- **Context matters:** `PUnit`, `SExt.none`, and geometry-related names may be legitimate in context. Their presence alone is not evidence of an error.
- **Silent read failures:** the current scanner skips files it cannot read and does not report a complete error inventory.
- **Reproducibility:** elapsed time depends on hardware, operating system, storage, Python version, and process configuration.

## Recommended language

Use phrases such as “lexically flagged candidate”, “pattern occurrence”, and “requires semantic review”. Avoid describing flagged files as proven empty, vacuous, invalid, or mathematically meaningless unless a separate Lean-level analysis establishes that conclusion.

## Future improvements

1. Replace regular-expression comment stripping with a nested-comment-aware lexer.
2. Distinguish code, comments, and string literals.
3. Report unreadable files and per-file findings.
4. Add configurable paths and worker counts.
5. Validate a sample of findings using Lean syntax/elaboration and documented manual review.
