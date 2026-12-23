# Appendix A — AQEF 1.0-CR2 Capability and Maturity Map

This map describes the *specification edition*, not quality certification of an implementation or AI product. AQEF 1.0-CR2 is a **Candidate Recommendation**, not an adopted Standard; its conformance requirements concern an **implementation**. A claim is always scoped to a published Conformance Statement. The CTS offers bounded evidence of implementation behaviour.

### A.1 Non-negotiable core

Every conformant implementation meets five logical responsibilities: **Definition**, **Execution**, **Evidence**, **Assessment**, and **Decision**. It also implements the seven Fundamental Principles: Contracts over Assertions; Validation before Evaluation; Independent Oracles; Deterministic Infrastructure; Probabilistic Subject; Everything is a Test; Everything has Confidence. Their logical responsibilities may share processes or machines.

Core includes Static Datasets and Dataset Versioning, Contracts, Evaluation mechanics, Results, the decision model, and traceable Gates. These are not separate feature claims that the implementer can silently omit.

### A.2 Scoped capabilities with implementation evidence when Candidate Recommendation began

**Human Review (`human_review`)**, **Multi Judge (`multi_judge`)**, and **Seeded Controls (`seeded_controls`)** were claimed together with the core by a reference implementation built from the specification text without access to the CTS. The published CTS found no failure for that stated scope. This neither certifies universal correctness nor requires every conformant implementation to claim all three extensions.

### A.3 At Risk — specified, without an implementation when Candidate Recommendation began

1. action_boundary — action-access declaration and enforcement reporting (Volume III).

2. dataset:generated and dataset:production_replay — additional Dataset sources (Volume IV).

3. plugins:validator, plugins:judge, plugins:dataset, plugins:report — plugins (Volume XVI).

4. ci_cd:<platform> — CI/CD integrations (Volume XIII).

5. sdk:<language> and cli — programmatic/client tooling (Volume XIV).

6. reference_ui — reference user interface (Volume XV).

An At Risk feature may be removed or moved to a later edition if the required implementation evidence does not appear. Its description in a volume is **not** proof that the feature has been implemented or independently conformance-tested.

**Implementation since then.** The reference engine has implemented every At Risk capability listed above. The published CTS run for 1.0-CR2 reports 234 cases passed, none failed, and 9 not applicable to the capabilities and features it claims. Implementation does not change a feature’s status: each remains At Risk until the Candidate Recommendation period ends. This is one implementation, tested by the project’s owner and not by a third party, so the labels in this book are unchanged.

### A.4 Reserved — named but not specified for claims in CR2

*dataset:synthetic* and *dataset_mechanism:<type>* (Data Mutation, Fuzzing, Edge Cases, Adversarial) are Reserved. In CR2 they cannot be claimed; configurations attempting to use those reserved mechanisms are rejected. This is distinct from using a conventional boundary- or adversarial-testing technique to author a Static Dataset by hand.

### A.5 How to read chapter maturity labels

**Core** marks generally applicable normative machinery. **Implemented** refers here to the scoped implementation evidence with which Candidate Recommendation began, not to a product certification. **At Risk** and **Reserved** follow the edition status above. **Conceptual** identifies the book's explanatory synthesis and is not an additional AQEF capability. A chapter may carry more than one label because it covers multiple kinds of material.

### A.6 Test types are not capabilities

Test Types (AQEF Volume IX) classify testing purposes. They are not scoped conformance capabilities and are not claimed in an implementation’s Conformance Statement.

**Authoritative basis:** AQEF 1.0-CR2 Front Matter §0 (Document Status), §9 (Normative Language), §10 (Conformance); Volume I Chapters 3–4; CTS 1.0-CR2. Check the edition before transferring this map to later versions.
