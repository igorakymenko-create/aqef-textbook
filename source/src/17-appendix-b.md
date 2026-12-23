# Appendix B — Working Glossary

This **selected working glossary** is an educational quick reference, not a substitute for the complete alphabetical glossary in **AQEF 1.0-CR2, Appendix D** or the authoritative twelve definitions in Front Matter §8. Wording here is shortened for quick recall; where interpretation matters the specification controls. The Measurement Guide 1.6 maps its terms to these in its own Appendix E.

**Admission** — Agreement of a specific Judge configuration with a human-labeled Reference Set at a Project-defined threshold; the most recent accepted record controls. (Vol VI)

**Aggregate Basis** — The numbers of actionable and non-actionable Results, distinct Scenarios and distinct Executions supporting a Gate-read aggregate. (Vol I Ch 6)

**Artifact** — Auxiliary data captured during Execution beyond the Conversation, such as retrieval passages or tool-call traces. (Vol II)

**Baseline** — A past Execution of one Scenario with its effective Results, or one of those Results, explicitly approved as the reference standard for comparison. (§8; Vol X)

**Calibration** — Comparison of a Judge's reported Confidence with its observed accuracy over time against reference judgments. (Vol VI)

**Confidence** — Per-Result expression of an Oracle's uncertainty, distinct from the verdict and from statistical confidence in an aggregate. (§8)

**Conformance** — A property of an AQEF implementation, not of the AI system it tests. Scoped to the core and claimed capabilities. (§10)

**Constraint** — A deterministic, Validator-bound clause of a Quality Contract, without probabilistic Confidence. (Vol VII)

**Context** — State accumulated within an Execution across turns, distinct from fixed Variables and Environment. (Vol III)

**Conversation** — Ordered concrete transcript of Prompts and Responses produced by an Execution. (§8)

**Dataset** — Named, versioned input collection used to instantiate Scenarios through Variables. (Vol II/IV)

**Effective Result** — The final Result in a valid resolution chain for an Execution and Contract clause, subject to effective invalidation state. (Vol I Ch 6)

**Environment** — Named runtime configuration specifying model, prompt, tools and infrastructure target for an Execution. (Vol II)

**Evaluation** — Application of Judges to Evidence for semantic or subjective assessment after Validation. (§8)

**Evidence** — Conversation with its associated Artifacts; material an Oracle evaluates, not a separate domain entity. (Vol I/II)

**Execution** — The runtime realization of a Scenario in an Environment, producing exactly one Conversation, zero or more Artifacts, and one or more Results. (§8)

**Expectation** — Criteria-based Contract clause evaluated by a Judge or Human Reviewer with appropriate Confidence treatment. (Vol VII)

**Gate Result** — One evaluation of a particular Quality Gate, retaining outcome, reasons, value, threshold and Aggregate Basis. (App A)

**Human Reviewer** — A human Oracle used to assess ambiguous or high-stakes Evidence and provide reference judgments. (Vol II)

**Judge** — Probabilistic criteria-based Oracle producing a verdict and Confidence about subjective or semantic quality. (§8)

**Oracle** — Abstract assessment role realized as a Validator, Judge or Human Reviewer; each Result traces to one Oracle. (§8)

**Quality Contract** — Declarative criteria specifying which Oracles apply and what passing and actionable assessments mean. (§8/Vol VII)

**Quality Gate** — A named thresholded check over aggregated Metrics and an explicit evidence basis, blocking or advisory. (Vol I Ch 6)

**Reference Set** — Versioned collection of cases with human-established correct verdicts used for Judge Admission. (Vol VI)

**Release Decision** — Governed release outcome supported by applicable Gates and preserved Report/Snapshot evidence. (Vol I Ch 6)

**Result** — Recorded assessment by an Oracle of an Execution's Evidence against a Contract clause, including verdict and disposition. (Vol II)

**Scenario** — Reusable static definition of a testable situation with intent, inputs and governing Contract. (§8)

**Seeded Control** — A Scenario with known clean or defective Evidence that challenges an Oracle's current-run reliability. (Vol VIII)

**Semantic Regression** — A degradation against an approved Baseline in the assessed meaning of a Result, not literal text difference. (§8/Vol X)

**Snapshot** — Frozen broader release/project state, including Baselines and configuration, used for release comparisons. (Vol II/Vol X)

**Validator** — Rule-based deterministic Oracle that reports explicit Confidence inapplicability, not a probability. (§8)

**Variables** — Resolved input parameters used in deterministic Prompt Construction, as distinct from accumulated Context. (Vol III)
