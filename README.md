[![DOI](https://zenodo.org/badge/github/1479852665.svg)](https://doi.org/10.5281/zenodo.24730997)

# Empirical Audit of Vacuous Abstractions and Semantic Bloat in LLM-Generated Formal Proofs

## Abstract
Kernel checking establishes that accepted Lean terms satisfy the kernel's rules; it does not, by itself, establish that a formalization captures the intended mathematical problem. This repository presents a **static lexical screening audit** of a Lean 4 source archive associated with a formal proof project for the Riemann Hypothesis. The scanner searches for selected identifiers and patterns that may merit contextual review. It is not an AST-based or semantic analyzer, and its findings do not prove that any theorem is false, any proof is invalid, or any file is vacuous.

## Key Empirical Findings (Full Archive Audit)
Previously reported archive-run figures are listed below as reported measurements. They should be independently reproduced against the stated archive and scanner version before being treated as verified results. The current scanner uses line-based regular expressions, not AST analysis:

| Metric | Count / Percentage | Technical Significance |
| :--- | :---: | :--- |
| **Total `.lean` Files** | 175,187 | Full unmodified original archive (`SHA-256` verified) |
| **Clean Lines of Code** | 15,531,759 | Excluding single-line (`--`) and block (`/- -/`) comments |
| **Theorems & Definitions** | 961,130 | Total formal declarations generated |
| **Geometric Interface Files (`GeoP`/`SExt`/`OAt`)** | 203 | Files declaring algebraic/geometric structures |
| **Files flagged by `anyGeometry` / `SExt.none`** | **75 (36.95%)** | Heuristic lexical candidates; not proof of vacuity |
| **Lines matching `anyGeometry`** | 118 | Lexical matches; surrounding Lean context must be inspected |
| **Lines matching `SExt.none`** | 169 | Lexical matches; not a semantic conclusion |
| **Lines matching `PUnit`** | 8,886 | Lexical matches; not necessarily trivial or inappropriate use |

## Structural Mechanism of the Bypass
The repository previously highlighted `OverIx.lean` (lines 19–55) for contextual inspection of `OAt`, `GeoP`, `anyGeometry`, and `LamAre`. The presence of these names motivates a source-level case study, but a claim that a geometric obligation is bypassed must be established by inspecting the actual definitions, elaborated terms, and theorem dependencies. Identifier matches alone are insufficient.

## How to Reproduce
1. Download the original archive (`lean.tar.gz.part01` to `part14`) from `alpo.ge` and verify SHA-256: `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`.
2. Extract the archive and place `bloat_analiz.py` in the root directory.
3. Run:
   ```bash
   python3 bloat_analiz.py
   ```


## Methodology, limitations, and reproducibility

- [Methodology](docs/methodology.md) explains exactly what the current scanner measures.
- [Limitations](docs/limitations.md) documents known sources of false positives and false negatives.
- [Reproducibility](docs/reproducibility.md) provides a run-record checklist.

**Interpretation warning:** “flagged” means that a configured text pattern was detected. It does not mean “proven vacuous”, “invalid”, or “mathematically empty”. The scanner's current comment handling is approximate and does not correctly model nested Lean block comments. Counts are line matches, not token-occurrence counts.


## Topics and discoverability

This repository is relevant to research and tooling around Lean 4, formal verification, theorem proving, large language models, static source analysis, and reproducible research. Its scanner provides lexical screening only; findings require contextual and, where appropriate, Lean-level validation.

Suggested GitHub repository topics (add these in the repository's **About → Topics** field):

`lean4` · `formal-verification` · `theorem-proving` · `large-language-models` · `static-analysis` · `program-analysis` · `reproducible-research` · `mathematics`

## Cite this work

The repository includes [CITATION.cff](CITATION.cff) for citation metadata. The archived research record is available through the [Zenodo DOI](https://doi.org/10.5281/zenodo.24730997).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidance on reproducibility, tests, and scientific claim standards.
