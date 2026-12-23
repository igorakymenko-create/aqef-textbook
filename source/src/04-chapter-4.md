# Chapter 4. Conformance, Maturity, and the Limits of a Claim

Maturity: Core + Conceptual · Textbook First Edition 1.2

## Learning Objectives

By the end of the chapter, readers should be able to:

1. Distinguish the Conformance of an AQEF implementation from the quality of an AI subject, its test strategy, and its practitioners.

2. Interpret MUST, SHOULD and MAY without either weakening requirements or inventing obligations.

3. Explain the non-negotiable core, scoped capabilities, and the role of a Conformance Statement.

4. Differentiate Working Draft, Candidate Recommendation, Proposed Standard, At Risk, Reserved, and the textbook's label Implemented.

5. Identify what an independent implementation and a CTS result demonstrate, and where their claims stop.

## 4.1 What exactly is claiming to conform?

An organisation developing an AI customer-service assistant will often want a simple answer to a complicated question: “Are we AQEF-compliant?” The apparent simplicity of that question is dangerous. Is the organisation asking whether its engineers followed a workflow, whether its testing tool implements a defined contract, whether the assistant behaves acceptably, or whether a release was properly authorised? These statements need different evidence. If they are merged into a single badge, the badge can appear stronger than any of the underlying findings.

Conformance is deliberately narrow in AQEF. It describes an *implementation*: the engine, tooling or platform that carries out the specification. The implementation has observable obligations. It must represent definitions, record executions and evidence, apply assessments and produce decision artifacts in the ways specified. A human tester's skill, an organisation's process maturity, and the quality of a product being tested cannot be established by proving this mechanism exists.

> “Conformance is a property of an AQEF implementation — the engine, tooling, or platform executing this specification — not of any AI system under test.” — AQEF 1.0-CR2, Front Matter §10, Conformance.

This sentence is a normative boundary, not an insult to professional competence. AQEF has no mechanism for certifying engineers or entire QA departments. Its requirements address what a conformant implementation does. A project can still demand excellent engineering practices and assign reviewers with appropriate authority, but those expectations belong to the project's own governance rather than a personal qualification invented by the specification.

Consider Aster Support AI, our fictional assistant that retrieves support policy and may call customer-service tools. Aster might correctly explain its refund policy in every examined case, while the engine that evaluated it silently omitted an unavailable Judge from its evidence. In that situation, apparently good product performance cannot vindicate a faulty implementation. The reverse is equally important: an engine could conform to AQEF and honestly report that Aster failed a critical safety gate. Conformance of the measuring apparatus is not a favourable verdict about what it measures.

This distinction mirrors the problem from Chapter 1. There are always at least two potential sources of error: the behaviour of the subject and the behaviour of the instrument. When testing AQEF conformance, the implementation becomes the subject; its own instrument is the Conformance Test Specification and accompanying harness. When using an AQEF implementation to evaluate Aster, Aster is the subject and the implementation supplies the assessment machinery. Evidence from these two boundaries should never be exchanged as if it were interchangeable.

The right engineering question is therefore not “does the team use the right label?” It is “what property of which object does this evidence actually support?” A robust quality claim specifies its object, scope, version, evidence and limitations. No authority is gained by removing those qualifiers.

## 4.2 Normative language: obligation, recommendation and choice

A specification needs vocabulary that makes implementation obligations testable. Ordinary English is full of sentences such as “normally run validation first” and “consider keeping an audit trail.” These may be helpful recommendations, but they are poor substitutes for a rule that another party could apply to an implementation. AQEF uses a small normative vocabulary precisely to distinguish binding conditions from preferred and permissible behaviour.

> “MUST — An absolute requirement. Conformance (§10) treats every MUST as binding on whichever capability of an implementation it applies to.” — AQEF 1.0-CR2, Front Matter §9, Normative Language.

**MUST** is binding, and **MUST NOT** is the corresponding prohibition. **SHOULD** or **RECOMMENDED** conveys a strong expectation that may be departed from as a deliberate, understood choice. **SHOULD NOT** expresses its negative. **MAY** or **OPTIONAL** indicates genuine discretion. These are distinctions about what the *implementation* must do when the requirement applies, not prescriptions about how a tester should think.

| Term | How to read it | Wrong interpretation |
|---|---|---|
| MUST / MUST NOT | Binding applicable requirement or prohibition | A preference waived by a project without changing the claim |
| SHOULD / SHOULD NOT | Strong expectation; informed deviation possible | Either indistinguishable from MUST or entirely meaningless |
| MAY / OPTIONAL | Permitted but not compulsory | Required just because the specification describes it |

For example, Validators running before Judges is a MUST-level principle of AQEF. A vendor cannot decide to run an expensive semantic Judge first, call the result “good enough,” and still describe that as the same required order. In contrast, recommending a particular optimisation of how Validators are scheduled is a different kind of provision. If a reviewer reads every recommendation as mandatory, the resulting test suite will accuse valid implementations of violating rules the specification did not write. If the reviewer treats every requirement as optional, the Conformance claim loses definition.

Scope is just as important as the capitalised word. A requirement belonging to an additional capability applies when the implementation claims that capability. Failing to supply a capability that an implementation does not claim is not necessarily a failure of its core Conformance. But a core requirement cannot be switched off by declaring a tiny scope. We will examine this distinction next.

The specifications' treatment of a SHOULD-level deviation is particularly instructive. It expects a deliberate, understood choice, but Front Matter §10 does not demand a recorded justification as an additional Conformance condition. A book may reasonably recommend keeping such records because the explanation helps an auditor; it must not rephrase that advice as if AQEF required the log. Here is a recurring lesson in standards-based engineering: a sensible practice and a normative requirement are not automatically the same thing.

## 4.3 The common foundation and scope-dependent capabilities

AQEF permits variations in what an implementation offers. An implementation may expose Human Review, Multi Judge, Seeded Controls, particular dataset sources, extensions or integrations, but it does not have to offer the entire catalogue to claim Conformance. However, it cannot offer only a disconnected fragment and call that AQEF. The framework therefore distinguishes a non-negotiable core from capabilities whose additional obligations depend on an implementation's claim.

The first part of the core is the five logical layers: **Definition, Execution, Evidence, Assessment and Decision**. Each responsibility must exist somewhere, whether in one executable or multiple services. The second part is the seven Fundamental Principles explained in Chapter 3. An implementation cannot waive them by describing itself as a minimal engine. The source states:

> “The five logical layers (Chapter 4 — Definition, Execution, Evidence, Assessment, Decision) MUST each be met somewhere.” — AQEF 1.0-CR2, Front Matter §10, The Non-Negotiable Core.

Aster provides a useful illustration. Imagine a small, self-hosted AQEF engine that defines Scenarios, executes Aster conversations, captures evidence, assesses it and produces quality decisions. It offers a single Judge but no Human Review, no external plugins and no CI/CD integration. Its lack of optional facilities does not automatically make it nonconformant. The relevant question is whether its core works as specified and whether any additional features it actually claims meet their own applicable requirements.

Now suppose a marketing page begins advertising “AQEF Human Review.” That claim adds obligations. It should be possible to show that the implemented capability behaves according to the specification, not merely that a human can read a log and leave a comment. The concrete distinction between a person looking at a dashboard and a Human Reviewer functioning as an Oracle matters because the framework defines evidence, result and lifecycle semantics for the latter.

The concept of *topology* must be kept separate from *conformance scope*. A Minimal Engine can combine layers in one process, while an Enterprise Engine might distribute them. Cloud and self-hosted deployments are likewise architecture choices. Neither topology nor hosting arrangement forms a second tier of Conformance. A small tool is not judged under weaker rules because it has a small user base. A large platform does not become more conformant because it has separate microservices.

This independence of requirements from size is an important design decision. Otherwise, compatibility would depend on deployment style rather than on behaviour. The same contract should mean the same thing whether its evaluation is executed by a single machine or a fleet of workers. The specification constrains outcomes and records, while leaving substantial room for differing technical implementations.

**Figure 4.1 — Core plus declared capabilities.** In the figure, the mandatory core supports every implementation; optional claims add corresponding requirements without replacing that foundation.

![](figures/fig-08.png){475}

## 4.4 A Conformance Statement is a claim, not proof

A *Conformance Statement* describes the version and scope for which the implementation asserts conformity. It must state the specification version, its claimed scoped capabilities, and how Projects and Suites are bound to Teams, or that there is no such binding. It may name capabilities deliberately not offered, along with SHOULD-level deviations. The statement is an indispensable starting point because tests cannot be selected sensibly until the target of the claim is defined.

The essential distinction is between stating an obligation and supplying evidence that it has been met. An engine can publish a beautifully formatted Conformance Statement while its execution code violates a requirement. Conversely, a CTS report with many passes may be too ambiguous to interpret without knowing what the engine claimed. These are complementary artifacts, not substitutes.

In Aster's organisation, a manager could be shown a passing test report and reasonably ask: was this test of the mandatory core, or only of a selected capability? Was it performed against version 1.0-CR2 or an earlier Working Draft? Were some tests inapplicable because the implementation did not claim the relevant capability? Those questions do not undermine the report; they explain the information needed to read it responsibly.

A Conformance Statement is also version-specific. Version labels are not cosmetic because requirements can change between editions. Candidate Recommendation permits particular changes under defined conditions. An engine demonstrated against the requirements of one edition does not automatically inherit an identical claim for another. A textbook that describes the statement therefore needs the same editorial discipline as the engine: it must say which edition its explanation covers.

A clear statement can be modest and still valuable. “The engine claims AQEF 1.0-CR2 core, Human Review and Seeded Controls; it does not offer Multi Judge or CI/CD integration” is far more informative than “fully AQEF-ready.” It leaves no false impression that feature lists are quality rankings, or that omitted claims have silently passed their tests.

### Engineering Reflection

An implementation advertises “100% AQEF-compatible.” What precise information would you ask for before assigning meaning to that claim, and why would a passing release report for Aster not answer the same question?

## 4.4.1 Why declared scope protects both implementers and reviewers

Scope is sometimes misunderstood as a strategy for avoiding work. In fact, a precise scope does the opposite: it binds an implementation to the work that it publicly claims to perform. Without such boundaries, two reviewers can evaluate the same platform and reach different conclusions because one assumes that every feature described in the specification is mandatory, while the other assumes that only the minimal path matters. Neither assumption reflects AQEF's declared division between its core and scoped capabilities.

Imagine Aster's organisation considering two possible AQEF engines. The first offers the core, Human Review and Seeded Controls; the second offers the core and Multi Judge. These platforms are not interchangeable in what evidence they can produce. But neither is automatically less conformant because it has fewer scoped capabilities. For each claim, the reviewer needs to inspect the relevant implementation requirements and their demonstrated behaviour. Breadth of features is an acquisition question; correctness of claimed behaviour is the Conformance question.

That difference also changes how procurement language should be written. “Must offer Multi Judge for our planned workflow” is a project requirement for choosing a tool. “Must conform to AQEF for the capabilities it claims” is a statement about the specified implementation contract. Both can appear in a purchasing decision, but one must not be disguised as a universal requirement of AQEF. A tool that does not supply the feature your organisation requires may be unsuitable without being nonconformant.

A second confusion arises when partial support is advertised. Suppose a vendor claims Human Review but implements little beyond a comments field. Reviewers may find an interface that looks like the required concept, yet the semantic obligations—whether a Human Reviewer is represented as an Oracle, how Results relate to a Contract, and what a later resolution means—may be absent. This is a failure within claimed scope, not evidence that the capability is optional. The distinction between “we do not offer it” and “we offer it incompletely” is crucial.

The Conformance Statement therefore creates a shared question rather than supplying an automatic answer. It tells the reviewer which requirements to examine. That is the same basic pattern used elsewhere in AQEF: a Quality Contract defines what is to be assessed, and a later assessment determines how the observed behaviour compares. Defining the assessment boundary is not the same as satisfying it.

## 4.5 Maturity of a specification and maturity of a capability

AQEF 1.0-CR2 calls itself **Candidate Recommendation 2**, dated December 2026. It replaces 1.0-CR1, whose public review closed on 19 December 2026. That status matters because the document is believed sufficiently complete for independent implementers to build against it, while remaining open to correction. It is not described as a final Standard. The history includes Working Draft editions; future stages are Proposed Standard and Standard, each with its own stated progression criteria.

> “A Candidate Recommendation is not a Standard: it may still change, under the rules below, in response to what implementing it shows.” — AQEF 1.0-CR2, Front Matter §0, What ‘Candidate Recommendation’ Means.

Maturity is about the standing of the normative text and the evidence available for its implementation. It is not a universal ranking of software products, people or organisations. A Candidate Recommendation can contain carefully specified requirements that an implementation satisfies, while the specification itself continues receiving feedback. Conversely, publication of an impressive diagram does not demonstrate that every capability has been implemented independently.

The distinction becomes sharper for particular capabilities. **Core** denotes obligations that apply to every conformant implementation. **Implemented**, used by this textbook as an edition-specific educational label, refers to independently implemented scoped capabilities identified in the evidence with which Candidate Recommendation began: Human Review, Multi Judge and Seeded Controls. **At Risk** describes features that had no implementation when Candidate Recommendation began; the edition says they are removed from 1.0 or deferred if no implementation passes their tests by the end of the Candidate Recommendation period. One implementation has since passed them (Appendix A). The label stays until that period ends. **Reserved** describes concepts named but not specified for claims in version 1.0. **Conceptual** is the textbook's label for explanations that are not new features or obligations.

| Category in this book | How a reader should interpret it | Appropriate claim |
|---|---|---|
| Core | Always applicable to an AQEF implementation | Core obligations must be met |
| Implemented | Claimed scoped capabilities with implementation evidence when Candidate Recommendation began | Evidence exists for that bounded implementation and run |
| At Risk | Specified, with no implementation when Candidate Recommendation began; may still be removed or deferred | Do not describe as established or universally available |
| Reserved | Named but not specified for claiming in CR2 | Cannot be claimed under this edition |
| Conceptual | Explanatory or educational framing | No separate Conformance identifier |

The list of At Risk items in CR2 includes Action Boundary, Generated and Production Replay datasets, plugin categories, CI/CD integrations, SDK and CLI facilities, and Reference UI. Synthetic datasets and dataset mechanisms are Reserved. The distinction is not academic: a book may discuss the value of replaying production situations without calling Production Replay a settled component of 1.0. A Reserved dataset mechanism cannot be taught as though it is already part of the available implementation contract.

The source states the restriction plainly:

> “No implementation can claim them, and every implementation rejects a configuration that uses them (Appendix A §A.8).” — AQEF 1.0-CR2, Front Matter §0, Reserved.

One other classification needs attention. **Test types** are not automatically capability identifiers. RAG Testing, Agent Testing and regression scenarios describe the phenomena being tested. A capability claim instead describes behaviour offered by the AQEF implementation. Confusing them would let an implementation claim additional conformity simply by placing a test type name on a report.

For the textbook, the risk of future change is real. CR2 revised normative content, and every passage of this book that rested on the revised rules was checked again. If a later edition removes At Risk capabilities, the maturity map must be checked once more, along with every passage that assumes the present list. Chapter 4 is deliberately edition-bound; this is a strength, not an embarrassment. Versioning preserves what was asserted and why at each stage.

## 4.5.1 Version-sensitive reading is part of technical literacy

An edition of a specification is not simply a date stamped on a cover. It represents a fixed set of obligations, definitions and maturity judgments. The words in a candidate edition may be quite stable, but readers still need to know which edition they have. Otherwise, a sentence quoted from an earlier Working Draft can be treated as if it were a requirement that still binds a 1.0-CR2 implementation.

The specification itself distinguishes editorial correction from normative change. An editorial patch does not change what the implementation is required to do. A normative change to a non-At-Risk feature requires a new Candidate Recommendation with matching CTS revision. The status rules allow an At-Risk feature to be removed if the stated exit condition is not met. These are different types of change, and they warrant different editorial responses in the textbook.

A further rule, added in 1.0-CR1.1, matters for version-sensitive reading. An At-Risk feature is the one most likely to be corrected by implementing it, and such a correction does not restart the Candidate Recommendation. The Conformance Tests of that feature are revised in the same patch.

> “A normative change to a feature at risk, found while implementing it, is published as a patch, 1.0-CR2.x, without a new Candidate Recommendation.” — AQEF 1.0-CR2, Front Matter §0, Changes During Candidate Recommendation.

The requirements of an At-Risk feature can therefore change within 1.0-CR2.x. A statement about such a feature should name the patch it was checked against, and the rule for a feature that is not At Risk is unchanged: a normative change needs a new Candidate Recommendation.

Consider a fictional revision that clarifies a phrase without changing its meaning. A textbook might update the quotation and location while preserving its explanation. Now consider a revision that changes which Result qualifies as actionable. This would affect the teaching of evidence, aggregation and Gate interpretation. The author could not merely replace a word in Chapter 4: cross-chapter implications would require inspection. The book's version control is therefore a way to keep the educational argument internally consistent rather than a bureaucratic afterthought.

For reviewers, this also explains why a CTS pass cannot always travel forward unchanged. If the test checks the old rule, its result might not cover the new rule. Re-running the same named test against a different normative baseline is not automatically equivalent evidence. The meaningful unit is an edition-specific requirement and the case used to examine it. A result without that connection may be historically accurate yet irrelevant to the current claim.

This careful reading is particularly important for the book's own category “Implemented.” That label is an educational snapshot of the evidence with which Candidate Recommendation began, not a permanent promise about every engine or every future edition. If a later independent implementation fails a test, or a capability changes, readers should not infer from a previous snapshot that the new state has already been settled. A maturity label is useful only when its underlying time and evidentiary scope are visible.

Figure 4.2 — CR2 status is an edition snapshot. The figure groups Core, independently implemented scoped capabilities, At Risk and Reserved. Its purpose is to prevent accidental promotion of a described feature into an established capability.

![](figures/fig-09.jpeg){475}

## 4.6 The CTS and what a passing test can actually demonstrate

The AQEF **Conformance Test Specification** (CTS) is a separate, non-normative set of tests against implementations. Its purpose is to check whether a platform behaved as the AQEF specification requires in the cases exercised. The CTS does not define additional MUST-level rules. If a test inadvertently asks for more than the specification, the specification is authoritative and the test requires correction.

> “A test that passes shows that an implementation behaved as the specification requires in that one situation.” — AQEF CTS 1.0-CR2, §0.2, What a test result means.

That sentence describes the appropriate size of the conclusion. Passing a test provides evidence for a requirement under the specific circumstances that were examined. It does not establish that every possible future interaction of the implementation is correct. Failure of an applicable test is likewise meaningful evidence of nonconforming behaviour in that case; a test not applicable to an unclaimed capability does not magically become a pass.

The same epistemic distinction governs Aster's product testing. Aster passing its policy-accuracy checks is evidence about its observed behaviour relative to chosen Contracts. The engine passing CTS checks is evidence about its handling of AQEF obligations. There are therefore *two* evaluation boundaries, and a report from one must not stand in for a report from the other.

Figure 4.3 — Two boundaries of evaluation. CTS and its harness examine the AQEF engine; the AQEF engine examines Aster under the project's Contracts. The arrows represent different tests of different subjects.

![](figures/fig-10.png){493}

The CTS maps test cases to normative requirements, includes core checks and scoped-capability checks, and states conventions for test outcomes and harness behaviour. It also explains that an independently developed implementation was used in earlier runs. These features matter because a test of compliance must itself be sufficiently reproducible for its conclusions to be reviewed. A CTS suite is an instrument. It can contain mistakes, omit cases or rely on ambiguous fixture conditions; acknowledging those limitations is part of rigorous testing rather than an argument against testing.

A strong claim about a CTS run names the version of the CTS, the implementation under examination, the capabilities claimed, the tests actually executed and the recorded outcomes. A vague statement that “the CTS passed” strips away precisely the information a quality engineer needs to decide what was learned.

## 4.7 Independent implementation and the problem of ambiguous requirements

A specification may feel entirely clear to the person who wrote it because unstated choices are already resolved in that person's mind. An independent implementer does not inherit those assumptions. It must decide, using the text alone, how to order records, treat unavailable outcomes, reject invalid changes and distinguish cases that appear similar in casual prose. When two reasonable readings produce incompatible implementations, the specification needs clarification rather than praise for being flexible.

The publication of CR2 records a reference implementation written from the specification by a party that had not seen the CTS. It claims the core and the three scoped capabilities Human Review, Multi Judge and Seeded Controls. The published CTS found no failure against that implementation for the stated scope. The implementation, harness and evidence are described as public. None of these statements means every capability was implemented, that every interpretation is beyond dispute or that any AI product was thereby validated.

The AQEF specification’s Revision History documents corrections made during independent implementation and subsequent independent reading of capabilities not yet built. These revisions include the 0.41.2–0.41.5 series, changes incorporated in 1.0-CR1, and the rules that 1.0-CR2 settled (Appendix E). The public revision record, rather than unpublished editorial working materials, is the appropriate basis for tracing those corrections. Independent implementation and review expose ambiguity; neither proves the quality of an AI product.

To understand the mechanism, consider a hypothetical rule saying that “the latest accepted record decides.” Does latest mean the highest timestamp, the last accepted sequence or something else when timestamps coincide? Implementers need one inspectable answer. If the author assumes one choice but does not write it down, two independent programs may disagree while both claim to follow the document. A separate test may then inadvertently privilege the author's hidden interpretation. The remedy is to resolve the ambiguity in the normative source and align the test with that rule. This hypothetical illustration is not a claim that it was one of the numbered historical defects.

Independent review of unimplemented capabilities offers a related but different kind of evidence. Reading a feature as a future implementer can expose missing cases before anyone builds it. It cannot replace the evidence of actually implementing and running it. The distinction explains why an edition can correct the wording of an At Risk feature while still labelling that feature At Risk.

The generalisable lesson is modest but important: independent implementation and independent review make assumptions visible. They provide occasions for correction and an inspectable record of decisions. They do not demonstrate that the framework has been proven across every future context. AQEF is the work of a single author, and the Document Status section explicitly avoids presenting the specification as an industry consensus or as endorsed by a standards body.

## 4.7.1 Different instruments answer different verification questions

When an independent implementer reads a specification, the primary question is whether its prose can be translated into reproducible behaviour without private interpretation. When the CTS examines that implementation, the primary question is whether the resulting behaviour matches the specified expectations in selected cases. When an external reviewer repeats a CTS run, the question is whether the published harness, fixtures and evidence support the reported result under a separately executed process. These acts are related, but each challenges a different point in the chain.

The distinction helps explain why a “no failure found” report is both significant and limited. Significant, because an implementation built without advance access to the tests has been exercised against requirements that can be independently inspected. Limited, because the result does not sample every possible configuration, environmental failure or sequence of operations. A reader should resist replacing the observed statement—no failure was found in the published run—with a stronger invented statement that the implementation is incapable of failing.

Consider a hypothetical CTS case about a configuration change. If the suite only tests a full initial load, an engine might correctly reject invalid configurations at startup while accepting the same invalid condition through a later targeted update. A separate test for the update path addresses a new behavioural situation. The defect in this story is not necessarily an ambiguous source requirement; it could be incomplete test coverage. Distinguishing gaps in the specification from gaps in its CTS prevents teams from fixing the wrong artifact.

There is a second subtlety in independent implementation. A report can be reproducible without being conclusive. Repetition establishes that others can obtain the same recorded results under comparable conditions; it does not transform a finite sample into a proof of universal behaviour. This is not a special weakness of AQEF. It is the ordinary logic of software verification applied consistently to the framework's own implementing tools.

The author of a specification therefore needs a disciplined response to issues. Some questions require changing normative wording; some require correcting test expectations; others are editorial or based on a misunderstanding that can be answered with an explicit reference. Treating every issue as a specification defect would be as inaccurate as dismissing every issue because the first implementation passed. What matters is whether the recorded resolution gives future implementers a checkable, consistent rule.

## 4.8 Aster: separating three legitimate but different claims

Imagine Aster Support AI is evaluated before a new support-policy release. Its project team runs a collection of Scenarios, gathers retrieval and tool-use evidence and produces a Report. The report says every blocking Gate passed, but two advisory findings remain. The person authorised to make a Release Decision approves the release and records the reasoning. The team would like to announce that Aster is “AQEF certified.” What has gone wrong?

The immediate issue is the target of Conformance. Aster is an AI system under test. Even if all the project's Quality Gates passed, that would support a bounded conclusion about Aster relative to its Contracts, not an AQEF Conformance statement. Secondly, the report gives no direct proof that the engine implementing AQEF has followed the specification. For that, one would inspect its declared scope and implementation evidence, including CTS results. Thirdly, neither finding eliminates the residual risks and gaps created by the project's choice of scenarios, thresholds or evidence sources.

Three statements can be appropriate when supported separately. *The testing implementation claims AQEF 1.0-CR2 Conformance for its core and declared capabilities. The published CTS evidence found no failure in the applicable recorded cases. The project released Aster after evaluating the recorded quality evidence and documenting exceptions.* All three statements may be true without their conjunction proving that Aster is always correct or safe.

There is also an important counterexample: an AQEF-conformant engine may report a failed release Gate, and that should be regarded as useful evidence rather than as a failure of the framework. A correct instrument need not produce favourable measurements. Conversely, a seemingly successful release cannot excuse an implementation's incorrect result handling. The point of separating the claims is to preserve their meaning under inconvenient results.

A question comes before all three: does AQEF fit the system at all? The specification names the assumptions it rests on, among them that a verdict exists for each case when the test runs, that the interaction is a conversation, and that release is decided before deployment (Front Matter §6, Applicability). Aster meets them. A credit-scoring model, whose outcome is known a year later, or a vehicle, which acts without a conversation, does not meet all of them, and there only parts of AQEF apply.

### Engineering Reflection

Aster's product report is green, but the AQEF engine has no published Conformance Statement. What would you say confidently to a release stakeholder, and what would you decline to infer?

## 4.8.1 Evidence can support a narrow claim while leaving a larger risk open

Aster's release decision provides another useful distinction between a *complete record* and a *complete picture of risk*. AQEF can require a result to be traceable to its Oracle and Contract, and a release decision to be supported by its evidence. A faithfully implemented chain means that one can reconstruct which cases and instruments informed the decision. But traceability cannot fill a missing business scenario: if the team never considered account recovery fraud, the record may be fully accurate about the cases it did consider while offering no answer about that neglected risk.

This matters especially to QA Leads, who are often asked to translate complex findings into one management sentence. The correct response is not to reject concise communication; it is to make concision precise. “All defined blocking Gates passed for the recorded scope” is short and bounded. “The AI system is safe” is far broader. If the second statement is intended, the team needs a defensible account of what safe means, which risks were considered and what evidence speaks to those risks. The existence of a conformant engine does not supply that account on its own.

One might imagine four combinations. A conformant engine can assess a poor product and return failures. A conformant engine can assess a product that meets the chosen Contracts. A nonconforming engine can by chance emit favourable results about a genuinely acceptable product. Or it can emit misleading results about a poor one. From a single product score alone we cannot know which situation holds. This is why the instrument and subject must have independent claims and independent evidence.

The ethical obligation is to preserve inconvenient distinctions. A non-actionable Result should not be presented as a confident pass. An uncovered risk should not disappear from an executive summary because the engine's conformance checks are green. A human Release Decision should not be restated as a guarantee from the framework itself. These safeguards are about the integrity of language as much as the integrity of data. Good engineering practice demands that the words used in a report not promise more than the mechanism was designed to establish.

## 4.9 Claims across editions and over time

Conformance claims have a time dimension. The status of the specification, the features offered by an engine, the CTS edition and the product conditions used in a release review can all change. A statement that was properly bounded last month may be misleading today if its qualifiers are silently removed. This is one reason why both specification and CTS have their own versioning schemes and why this textbook names its source edition prominently.

A Candidate Recommendation does not become a Standard simply because enough time passes. AQEF's published maturity progression describes evidence and review conditions for later stages. Similarly, a feature that is At Risk is not made Implemented because it has a diagram or a test plan; its status depends on the independent implementation evidence that the edition requires. A historical chapter should not write tomorrow's conclusion into today's record.

For quality engineers, the practical reasoning is straightforward. First, state the exact object: engine, product, test run or governance decision. Second, name the edition against which the claim was made. Third, describe the relevant scope and evidence. Fourth, preserve the unresolved limitations. None of these qualifiers weaken the result. They allow another person to decide whether the result applies to the question they actually have.

The distinction also prevents the authority of a specification from becoming authority over a person's decisions. AQEF provides a vocabulary and checkable implementation requirements; it does not dictate which business risk is acceptable or how many scenarios make a project sufficiently tested. These are judgments the project must own. Conformance of the mechanism should make those judgments easier to inspect, not conceal them behind a label.

## Common Misconceptions

**1. “A chatbot passes AQEF, so it is AQEF-conformant.”** Conformance belongs to the testing implementation. The chatbot has outcomes against project-specific Contracts and Gates.

**2. “Everything described in AQEF is mandatory for every engine.”** The non-negotiable core is universal; other requirements attach to capabilities the engine claims. Reserved capabilities cannot be claimed in this edition.

**3. “A passing CTS run proves universal Conformance.”** It supplies evidence about the requirements and cases actually tested; the CTS itself warns against the stronger inference.

**4. “At Risk means an idea has been prohibited.”** At Risk features are specified, had no implementation when Candidate Recommendation began, and may still be removed or deferred. Reserved features are explicitly unavailable for claims in 1.0.

**5. “A SHOULD is either a MUST or mere decoration.”** Its strong recommendation allows a deliberate, understood deviation, which is distinct from both mandatory and discretionary behaviour.

## Chapter Summary

Conformance is a property of an AQEF implementation, not a product, person or testing organisation.

The five logical layers and seven Fundamental Principles form the non-negotiable core of every Conformance claim.

Scoped capabilities add applicable obligations; they do not lower the core or create different Conformance grades for Minimal and Enterprise Engines.

A Conformance Statement defines what an implementation claims. By itself, it does not show that the claim was tested successfully.

Candidate Recommendation is a version-specific maturity stage, not a finished Standard or proof of product quality.

Core, Implemented, At Risk, Reserved and Conceptual must not be mistaken for interchangeable kinds of implementation evidence.

The CTS tests the implementation in bounded cases; it does not certify the AI subject, and finite passing tests do not prove universal correctness.

Independent implementation and review expose ambiguities, but claims must remain proportionate to the evidence they produced.

## Review questions

1. Rewrite “Aster is AQEF-certified” into distinct implementation, product and governance claims that could be checked independently.

2. A Minimal Engine has no CI/CD integration. What information would you need before concluding whether this affects its Conformance claim?

3. Why can a MUST-level obligation not be dismissed as an approved exception while keeping the same Conformance claim?

4. What does a Conformance Statement contribute that a CTS report alone does not provide?

5. An implementation claims Multi Judge but cannot perform its required consensus behaviour. Explain why the missing capability cannot be treated as optional in this case.

6. Why is a Cloud deployment neither inherently more nor less conformant than a self-hosted one?

7. How should a textbook distinguish discussion of Production Replay from an assertion that it is a settled part of the specification?

8. If every applicable CTS test passes, what can a reviewer conclude, and what remains unproven?

9. Compare the evidence from independently implementing a specification with the evidence from independently reviewing text that has not yet been implemented.

10. A later candidate edition changes a normative requirement. What needs to be rechecked before reusing an old engine's Conformance claim?

## Sources

1. AQEF 1.0-CR2, Front Matter §0: Document Status, At Risk, Reserved and Maturity Progression.

2. AQEF 1.0-CR2, Front Matter §9: Normative Language.

3. AQEF 1.0-CR2, Front Matter §10: Conformance, Conformance Statement and Non-Negotiable Core.

4. AQEF 1.0-CR2, Volume I, Chapters 3–4: Fundamental Principles and logical layers.

5. AQEF 1.0-CR2, Volume XVII: Reference Implementations.

6. AQEF CTS 1.0-CR2, §0: Purpose, scope and limits of a passing test.

7. AQEF CTS 1.0-CR2, §90: Traceability of requirements to CTS cases.

8. AQEF 1.0-CR2, Revision History and release-status notes — corrections from independent implementation and independent reading of scoped capabilities.
