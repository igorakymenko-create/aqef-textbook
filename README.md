# AQEF Textbook — AI Quality Engineering

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

**A textbook on AI Quality Engineering: how to decide what to test in an AI system, how far
to trust the instruments that judge it, and how to turn their results into a release decision.**

First Edition 1.2 · 2026-12 · by Igor Akymenko

> **Informative.** This book explains the AQEF specification; it is not part of it and adds
> no requirement. It is written against **AQEF 1.0-CR2** and **CTS 1.0-CR2**; its Appendix E
> lists what changed since 1.0-CR1, for readers of the earlier versions. Where the book and
> the specification differ, the specification is right.

📄 **[Download PDF](https://github.com/igorakymenko-create/aqef-textbook/releases/latest)** · 💬 **[Report an issue](https://github.com/igorakymenko-create/aqef-textbook/issues)**

---

## What this book covers

- **Part I. The Problem and the Model** — why AI systems need a different approach; quality
  dimensions and risk; AQEF's principles and architecture; Conformance and its limits.
- **Part II. What to Test and How** — Scenarios, Quality Contracts, data and Evidence,
  coverage and traceability.
- **Part III. Evaluation, and Trust in It** — Validators, Judges and Human Review; Judge
  Admission and Calibration; Seeded Controls; panels of Judges.
- **Part IV. Application Areas** — RAG, agents and multi-turn dialogue; safety, regression
  and operational quality.
- **Part V. From Results to a Decision** — aggregation, Quality Gates, reporting and the
  release decision.

Capabilities that are **At Risk** or **Reserved** in AQEF 1.0-CR2 are labelled where they
appear.

## Related AQEF material

| | What it is | Status |
|---|---|---|
| [AQEF specification, 1.0-CR2](https://github.com/igorakymenko-create/AQEF/tree/v1.0-CR2) | The normative text this book explains | Candidate Recommendation 1.0-CR2, in public review until 2027-02-16 |
| [AQEF specification, current](https://github.com/igorakymenko-create/AQEF) | The latest revision of the same text | |
| [AQEF Measurement Guide](https://github.com/igorakymenko-create/AQEF/tree/main/guides/measurement) | Practical companion: from risk to a trusted measurement, with a metric reference and example Judge prompts | Informative, version 1.6 |
| [Conformance Test Specification](https://github.com/igorakymenko-create/AQEF/tree/v1.0-CR2/conformance-tests) | Tests for implementations of AQEF | CTS 1.0-CR2 |
| [aqef-reference-engine](https://github.com/igorakymenko-create/aqef-reference-engine) | A minimal implementation built from the specification text | Reference |

## Source

The book is built from the Markdown in [`source/src`](source/src) by
[`source/build/build.py`](source/build/build.py), which writes the Word file and the PDF.
Edit the Markdown, not the Word file.

## Reporting issues

- **About this book** (an unclear explanation, an error, a missing example): open an issue
  [here](https://github.com/igorakymenko-create/aqef-textbook/issues).
- **About the specification itself** (a requirement that is ambiguous or wrong): open it in
  the [AQEF repository](https://github.com/igorakymenko-create/AQEF/issues), where the
  Candidate Recommendation review is running.

## License

© 2026 Igor Akymenko. Licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).
You may share and adapt it for any purpose, provided you give credit.

Suggested attribution:
*Igor Akymenko, "AQEF Textbook — AI Quality Engineering", First Edition 1.2, 2026,
https://github.com/igorakymenko-create/aqef-textbook, CC BY 4.0.*
