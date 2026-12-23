# AQEF

% AI Quality Engineering Framework

## A Textbook on Testing AI Systems

*From Quality Contracts and Evidence to Reliable Assessment and Release Decisions*

Based on the AQEF Specification 1.0-CR2 and AQEF Conformance Test Specification 1.0-CR2

First Edition 1.2 · December 2026

For QA Engineers and QA Leads

A conceptual, coding-free treatment using one continuous RAG and agentic customer-support case study: Aster Support AI.

*This textbook explains AQEF concepts and design choices. The published specification—not this textbook—is authoritative for normative requirements.*

## Publication and status note

This is the first educational edition, in its version 1.2 (December 2026), prepared against AQEF 1.0-CR2, dated December 2026. Versions 1.0 and 1.1 of this edition were prepared against 1.0-CR1; Appendix E lists what changed in AQEF between 1.0-CR1 and 1.0-CR2. The underlying specification is a Candidate Recommendation, not a Standard. It may change when implementers identify ambiguous or untestable requirements. The textbook should therefore be read as an edition-specific explanation, not as a statement about all future versions of AQEF.

Source, adaptation and license. Based on Igor Akymenko, AQEF — AI Quality Engineering Framework, Candidate Recommendation 1.0-CR2 (December 2026), https://github.com/igorakymenko-create/AQEF. AQEF is licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). This textbook is an educational adaptation and commentary, not the normative specification. Textual explanations, selected diagrams and editorial organization have been adapted for this edition.

### What the edition establishes

AQEF 1.0-CR2 describes a non-negotiable implementation core and separately claimable capabilities. Its published status notes a reference implementation, written from the specification text by a party that had not seen the Conformance Tests, of the core and the human_review, multi_judge and seeded_controls capabilities, with no CTS failure reported for that declared scope. The same implementation has since added the capabilities At Risk. These are bounded claims about implementability and specific checks. They are not certification of a QA professional or a quality guarantee for the AI system under test.

### Maturity language in this book

| Label | Meaning in this textbook |
|---|---|
| Core | Requirements applying to the non-negotiable implementation core. |
| Implemented | Scoped capability with reported implementation evidence when Candidate Recommendation began. |
| At Risk | Specified capability that had no implementation when Candidate Recommendation began, and that may still be removed or deferred. |
| Reserved | Named capability not specified for a conformant claim in CR2. |
| Conceptual | Explanatory teaching material, not an extra AQEF requirement. |

*A maturity label is a status of a specification mechanism in this edition, never a score for the safety, correctness or usefulness of an assessed AI product.*

## Preface: Why this textbook exists

Traditional deterministic checks remain essential for schemas, tool arguments, access policies and operational limits. Yet they cannot, by themselves, determine whether a probabilistic system has faithfully interpreted context, selected a defensible action or sustained a coherent dialogue. An AI response can vary in phrasing without violating its contract, and can appear persuasive while violating it. Quality engineering therefore needs a richer relationship among expectations, observed behaviour, reliable assessment and decisions.

AQEF defines a structured vocabulary and a set of mechanisms for that relationship. It connects a defined Quality Contract to an Execution, its Conversation and Artifacts, Oracle Results, Aggregation and Quality Gates. The textbook approaches those mechanisms through the reasoning of the people who design tests, interpret evidence and make quality decisions. It does not teach programming or reproduce the specification as a list of configuration fields.

The same example runs throughout the book. Aster Support AI answers policy questions using retrieved information, carries context through dialogue and can call authorised tools to assist a customer. Its failures are plausible in both ordinary and exceptional situations: incomplete retrieval, unsupported claims, lost conversational context, uncertain tool outcomes and inconsistent assessment. We return to these situations from different engineering perspectives so that the framework develops as one coherent model rather than fifteen disconnected topics.

A principle shapes the narrative: a favourable verdict is useful only when its basis can be inspected. If the relevant Evidence is absent, if the Oracle is unavailable or if the Gate lacks enough actionable Results, the responsible conclusion is not an invented pass or an invented product defect. It is an explicitly limited claim.

## Purpose, audience and boundaries

### What the reader will learn

This book develops the ability to reason from business and product risks to Scenarios, Quality Contracts, recorded Evidence, qualified Oracle Results and release decisions. It explains why Validators, Judges and Human Reviewers make different kinds of claims; why an assessment instrument must itself be questioned; and how Aggregate Basis and Governance preserve the meaning of a decision over time.

### Who should read it

The primary audience is QA Engineers and QA Leads who understand functional testing but do not necessarily write automation code. Experience with test design, defect analysis and release risk is helpful. No prior experience with LLM development, data science or statistical programming is required. Technical terms are explained before their mechanism is discussed.

### What this book does not promise

AQEF does not prescribe the business risks a team must accept, the organisation of its testing team, model training or fine-tuning, prompt-writing techniques, a universal model ranking or an applicable legal regime. The framework can make judgments and approvals traceable; it cannot substitute for deciding what matters. This book likewise does not teach how to build an AI agent, establish a production sandbox or configure a CI/CD integration.

*Conformance belongs to an AQEF implementation. It does not attach to a tester, an organisation or the Aster AI assistant merely because a Suite passed. Readers should keep implementation conformance, product quality findings and governance decisions as distinct assertions.*

## How to read and use this book

The text is designed for self-paced reading. Each chapter begins with a small set of learning objectives and moves from a quality problem to the AQEF mechanisms that address it. Aster Support AI provides one bounded example where a mechanism needs interpretation. Common Misconceptions challenge attractive but incorrect shortcuts; Chapter Summary consolidates the argument; Review Questions ask for reasoning rather than recall.

The Measurement Guide is the practical companion to this book. It gives a method that runs from risk to measurement, a reference of 37 metrics and example Judge prompts, and it maps itself to the chapters of this book. It is published in the AQEF repository, under guides/measurement (https://github.com/igorakymenko-create/AQEF/tree/main/guides/measurement). This book explains the concepts; the Guide is where to look for the practice, and the chapters point to its relevant parts in their Sources.

### Distinguishing a rule from an explanation

Normative quotations appear with their source location in AQEF 1.0-CR2, and each was checked against its text for this version of the book. Explanatory statements interpret those requirements; conceptual tables, analogies and diagrams help learning but must not be mistaken for a newly specified feature or threshold. MUST, SHOULD and MAY have the meaning assigned in Front Matter §9 of the specification. Where the edition leaves choices to a Project, the textbook does not invent mandatory defaults.

### An effective learning routine

- Read the chapter objectives and name which existing QA concept each introduces or extends.

- Follow the Aster example and ask which observation, evidence item and Contract clause would support the conclusion.

- Study each diagram as an explanation of responsibilities, not automatically as a required deployment architecture.

- Answer the Engineering Reflection and Review Questions before checking the answer appendix.

- When implementing AQEF, return to the cited specification section and the CTS rather than treating educational prose as the conformance authority.

### Learning emphasis

The textbook is deliberately coding-free and theoretical, but not detached from practice. The core practical skill is to distinguish a product failure from an instrument failure, a confirmed result from uncertainty and a release decision from the evidence and permissions that justify it.

## The learning journey

The fifteen chapters form five connected learning arcs. Their order follows the path from the meaning of quality to the evidence needed for a release decision.

| Part | Chapters and focus |
|---|---|
| I · Foundations | 1–4: the AI quality problem; six dimensions and risk; seven principles and five layers; Conformance and maturity. |
| II · Test Definition | 5–8: Scenario design; Quality Contracts; Datasets and Evidence; coverage and traceability. |
| III · Trustworthy Assessment | 9–12: Validators, Judges and Human Review; Admission and Calibration; Seeded Controls; Multi Judge. |
| IV · Applied AI Quality | 13–14: RAG, agent trajectories, multi-turn context; safety, Action Boundary, regression and operations. |
| V · Decisions | 15: Confidence and Aggregation; Quality Gates; Reports; overrides, governance and Release Decisions. |

### The appendices

Appendix A provides the edition-specific capability maturity map. Appendix B gathers AQEF terminology for convenient reference. Appendix C provides concise answers to chapter review questions. Appendix D lists the primary source materials. Appendix E lists what changed in AQEF between 1.0-CR1 and 1.0-CR2. These appendices support study; they do not replace the specification or its Conformance Test Specification.

### The central question

Across every chapter, ask: What exactly do we know about the AI system, how was that knowledge produced, and what decision does it justify? AQEF supplies a structure for making the answer testable and reviewable. It cannot decide the acceptable level of product risk on the Project’s behalf.

*Begin with Chapter 1: Why AI Systems Need a Different Approach to Quality.*
