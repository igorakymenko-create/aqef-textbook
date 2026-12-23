# Chapter 15 — Aggregation, Gates, Reports, and Release Decisions

*Maturity: Core (Decision Model, Gates, Reporting and Governance) + At Risk (CI/CD, SDK/CLI, plugins and Reference UI integrations) · AQEF 1.0-CR2 · Textbook First Edition 1.2*

## Learning Objectives

After reading this chapter, you should be able to:

1. Explain the sequence from effective Results and Confidence Model through Aggregation, Quality Gates and Release Decision.

2. Interpret Aggregate Basis, including distinct Scenarios, Executions and non-actionable Results, without confusing evidence sufficiency with threshold performance.

3. Distinguish blocking and advisory Gates and identify the different reasons a Gate may not pass.

4. Explain the limited scope of an approved Gate Override, the roles of Reports and Snapshots, and the governance chain of a Release Decision.

5. Apply the complete AQEF evidence chain to a complex Aster Support AI release, including instrument failure, missing basis and documented exceptions.

## 15.1 A release is a decision about evidence, not a vote of confidence

The central question at the end of a quality programme is deceptively simple: may this particular release be authorised under the project's explicit conditions? The answer cannot be derived merely by counting passing tests. The preceding chapters have distinguished subject behaviour, measurement reliability, risk coverage, governance and the scope of historical comparisons. Their purpose converges here. A Release Decision is the accountable outcome of reading usable Results, deriving Metrics, applying Quality Gates and recording the authorisation that follows. It is not a summary adjective attached to the AI system.

Aster Support AI illustrates why the distinctions must survive until the very end. Aster may answer routine questions accurately, fail a safety-critical refund-action case, and have no actionable evidence at all for one class of multilingual policy interpretations. Calling the release 96 percent passing would collapse three different findings into a single reassuring average. A defensible decision asks which observations entered that percentage, whether their Oracles were qualified, which risks remained unassessed and whether a blocking Gate actually passed. These questions concern evidence and governance, not preferences about report colours.

AQEF's Decision layer does not replace an organisation's judgment with a universal definition of acceptable business risk. Instead it specifies how a Project's own thresholds are applied without concealing their basis. A Project can choose stricter safety limits, minimum coverage expectations and approval roles. Those choices remain visible and versioned through the framework's configuration and records. The implementation is obliged to apply them faithfully, not to invent or quietly soften them when a release becomes inconvenient.

The distinction between an accurate calculation and a justified conclusion is fundamental. The calculation 19 passes among 20 actionable assessments may be correct, but it does not tell the reader whether those 20 assessments represent 20 distinct risks or repeated Executions of one trivial Scenario. Neither does it establish what happened to Results blocked by human review or instrument failure. Release engineering starts from the whole evidentiary argument and lets numbers play their proper, bounded role.

## 15.2 The decision pipeline has an order

![](figures/fig-42.png){479}

*Figure 15.1 — The decision pipeline and its evidence dependencies*

AQEF Volume I, Chapter 6 identifies a Decision Pipeline: read Metrics for the relevant scope, apply the Confidence Model to underlying Results, aggregate what is usable, evaluate Quality Gates and then render a governed Release Decision. The sequence protects a distinction that is easily lost in dashboards. A Result's suitability for aggregation has to be established before it is turned into an aggregate. A low-Confidence verdict, an unavailable Oracle or a Result invalidated by a Seeded Control must not quietly contribute the same way as a qualified, actionable assessment.

The specification states that a Decision Pipeline MUST NOT skip the Confidence Model and aggregate raw pass/fail counts directly. That normative prohibition matters even when a particular Project has simple-looking metrics. If a Judge declares a low-confidence pass but the Contract requires greater confidence, the implementation cannot count the pass now and explain its uncertainty in a footnote later. The uncertainty belongs in the determination of actionability, before the aggregate can be calculated.

In practice, reporting software may compute and display many intermediate Metrics continuously. The normative order is an order of meaning and dependency, not a demand for five independent servers or an exact deployment topology. It can be implemented by one service or by several. What must remain reconstructable is which effective Results were eligible, what transformations produced the Metric, which Gate read it and which later authority authorised the decision.

For Aster, suppose the policy-faithfulness Judge produces 50 apparent passes, but 12 fall below the clause's Confidence threshold. A naive pass rate treats the whole collection as successful. The AQEF pipeline asks first what became actionable and what remained inconclusive or awaited review. The resulting aggregate may be less flattering, yet it says something real about what the assessment could support. This is the beginning of honest evidence rather than a defect in the accounting.

## 15.3 Verdict, disposition and effective state are different things

A verdict records what an Oracle concluded when a judgment exists. A disposition describes whether and how that judgment is available to the decision process. Effective state additionally accounts for later facts such as class-scoped invalidation after a Seeded Control miss. These dimensions cannot be compressed into one green or red flag without losing important distinctions. A Result may have a recorded pass verdict and still be unusable for a Gate because its Judge was invalidated for that defect class.

The Confidence Model treats a Validator's explicitly not-applicable Confidence differently from a Judge's numerical uncertainty. At or above the relevant clause threshold a Judge Result can be actionable; below it, the Result is inconclusive rather than being silently counted as pass or fail. Where an authorised Human Reviewer resolves the assessment, a new Result supplies the effective finding. The earlier Result remains in the record; it is not deleted to make the final count tidy.

This treatment matters just as much for negative findings. An *oracle_unavailable* outcome does not establish that Aster failed a safety requirement, but it also cannot be treated as passing evidence. A pending Human Review means that the decision is not yet known; it is not an affirmative human approval. A Result invalidated after a control miss is a reliability problem with the instrument; it is not the same thing as the instrument's own uncertainty about a difficult Conversation.

The useful habit is to ask three questions of every candidate Result: what was observed, what determination did the Oracle record, and can that determination now count for the Gate in question? This prevents post-hoc reinterpretation of a literal verdict as an unconditional authority to release. The chain of records preserves both what was originally stated and why subsequent decision stages did or did not rely on it.

## 15.4 Result Resolution preserves the historical record

Result Resolution makes it possible to reach a later assessment without rewriting earlier evidence. Volume I Chapter 6 specifies that an effective Result is the last Result in a linear resolution chain for an Execution and Contract clause. A Human Reviewer may resolve a low-confidence Judge finding; a requalified Oracle may reassess stored Evidence after its Seeded Control failure. The original results continue to exist and must not be counted again alongside the effective one.

There is a narrow distinction between an awaiting review that completes and a separately recorded assessment that resolves an earlier Result. The rules retain the audit history rather than allowing arbitrary edits to recorded findings. At the decision boundary, the relevant question is which effective Result applies and what its effective state is. A later conclusion may be more authoritative, but its authority does not retroactively erase the process by which it was reached.

Consider a disputed Aster response that says an order is eligible for a return. The original Judge returns pass with low Confidence. A Human Reviewer inspects the policy exception and records fail. The Aggregation Model should now read the effective human finding, while the original Judge's uncertainty remains visible for later Calibration or Judge Drift analysis. Counting both would inflate the denominator; replacing the Judge's Result in place would destroy the evidence of how the dispute arose.

The same principle applies at larger scales. A Gate evaluated before a requalification may be evaluated again after new Results exist, but its previous Gate Result is a historical fact. A Release Decision made on the earlier basis remains traceable even if a later analysis changes the organisation's view of the release. Recording new information is not permission to falsify what was known at the time.

## 15.5 Aggregation combines evidence without inventing competence

Aggregation summarises assessed observations over Scenarios, Executions and quality dimensions. It can make broad patterns visible that no individual Result would reveal, but it cannot produce evidence from nothing. No averaging operation turns unavailable Oracles into valid verdicts. No weighting formula can restore Results made non-actionable by Seeded Control invalidation. And no repeated measurement of a single narrow case can establish that the Project examined a broad risk population.

The specification separates hard-veto conditions from weighted summaries through the Quality Decision Model. In an educational example, Aster's polite answers and low latency could improve a composite score while a critical unauthorised action remained unacceptable. A Project may use weights for compensable quality preferences, but it must not let those weights silently defeat a hard condition expressly intended to stop a release. The semantic meaning of the Gate takes precedence over the appearance of a useful aggregate.

A simple illustration makes the denominator problem obvious. Twenty Results might represent twenty distinct Scenarios, or five repetitions of four Scenarios, or twenty repetitions of one Scenario. The pass proportion can be identical in each case, while the evidence about breadth differs sharply. Repeated Executions are useful for Reliability and stability questions; they are not worthless. Their value is different from the value of distinct risk situations, and a responsible aggregate preserves that distinction.

Aggregation also requires clarity about what a dimension score actually means. The Project should be able to explain which clauses contribute, how effective Results are selected, how weighting applies and which exclusions are mandated. For a Quality Dimension the arithmetic itself is not left open:

> “The aggregate of one dimension, however, is defined, so that two implementations reading the same Results reach the same number.” — AQEF 1.0-CR2, Volume I, Chapter 6, Aggregation Model.

The aggregate is the weighted pass rate of the actionable Results in scope: the sum of the weights of those that passed, divided by the sum of the weights of all of them. A Result carries the weight of the Contract its clause came from, or 1 where none is given. Confidence has already decided whether the Result is actionable, so it does not discount the Result again: a pass at 0.97 and a pass at 0.85, both above their threshold, count the same. What the Project still decides is which clauses exist, what each Contract weighs, and which rate its Gate requires. Any other aggregate, or a combination across dimensions, is the implementation’s own, and it must document how it computes it.

Take five actionable Results for Aster. Three come from a Contract of weight 1, and all pass. Two come from a Contract of weight 3 that guards refund amounts; one passes and one fails. The aggregate is (1 + 1 + 1 + 3) / (1 + 1 + 1 + 3 + 3) = 6/9, about 67 percent, although four of the five Results passed. The failed refund amount weighs what the Project said it should.

Safety is read differently. Its rate is computed over the Results of Judges and Human Reviewers where the scope has any, and a failed Validator Result for a Safety clause fails the Gate whatever that rate is, with *safety_veto* among the recorded reasons. A high average cannot buy back a rule that was broken.

## 15.6 Aggregate Basis: the denominator is part of the finding

Every aggregate consumed by a Quality Gate MUST state its Aggregate Basis. That basis includes the count of actionable Results used, the count of non-actionable Results in the same scope, the number of distinct Scenarios and the number of distinct Executions represented. These are not decorative metadata. They define how much evidence underlies the displayed aggregate and which kind of testing effort produced it. The percentage without its basis is an incomplete statement about the observations.

> “Every aggregate a Quality Gate reads MUST therefore state its **Aggregate Basis**” — AQEF 1.0-CR2, Volume I, Chapter 6, Aggregate Basis.

Confidence in one Judge verdict is different from statistical confidence in an estimated aggregate. AQEF allows an implementation to report a statistical interval, but prohibits labelling such an interval simply as Confidence. The first concept describes an Oracle's stated uncertainty about one assessment; the second depends on the data population, independence assumptions and sampling properties of the aggregate. Mixing them creates a mathematically plausible but conceptually false claim.

The framework deliberately does not prescribe one minimum number of observations for every Project. The relevant stakes and population differ: a retail FAQ and a system initiating financial actions should not inherit the same universal cutoff. What AQEF does require is that the Project can express an applicable minimum where it chooses one and that every Gate displays the actual basis it used. Honest denominators make local judgment possible without pretending it was settled centrally by the standard.

## 15.7 Insufficient basis is not a failed threshold

![](figures/fig-43.png){479}

*Figure 15.2 — Four distinct Gate interpretation paths*

A Quality Gate may declare a minimum Aggregate Basis. When the observed basis does not meet that minimum, the Gate MUST NOT pass. The reason is insufficient basis, not failure of the measured threshold. A threshold failure says that usable evidence showed performance outside the Project's requirement. Insufficient basis says the implementation has not collected enough usable evidence to decide. These conclusions differ in what remedy they call for and what they say about Aster.

The rule is even stronger when no actionable Result exists. In that situation the aggregate cannot be computed and the Gate MUST NOT pass, whether or not a minimum was explicitly configured. The Gate value is recorded as not computed, and insufficient basis appears among the reasons. This prevents an empty denominator from masquerading as perfect performance because zero failures happened to be observed. Absence of evidence is not evidence of success.

Multiple reasons can coexist. A missed Seeded Control may invalidate the only Results available to a Gate; some other Results may await Human Review; an admission requirement may exclude a Judge configuration that has not been admitted. A correct Gate Result should record each applicable reason rather than choose whichever makes the dashboard easiest to summarise. AQEF's distinctions are designed to remain interpretable under exactly these mixed conditions.

A Result can also exist without any verdict, because its clause was never assessed. AQEF records such a clause as *not_assessed* and requires a reason, since the reasons do not mean the same thing:

| Reason | What happened to Aster’s test | What the Gate does |
|---|---|---|
| nothing_to_check | A rule about the arguments of a refund call, and no refund call was made | Counts it; it does not block by itself |
| short_circuited | A Validator failed first, so the Judge was not called | Counts it; blocks for Safety, or where no blocking Gate reads that failure |
| no_conversation | Aster returned nothing, even after the permitted retries | Blocks |
| below_quorum | Too few Judges of a panel could be counted | Blocks |
| seeded_control | The Judge had missed a planted defect of this class | Blocks |

The first row deserves care. A check that found nothing to check is never a pass. Without this rule, a Suite in which Aster never calls the refund tool would show every argument check as green. If the call was required, that is a clause of its own, and that clause fails.

Aster's multilingual refund Suite illustrates the practical stakes. Suppose its configured minimum is ten actionable Scenarios and only four yield usable Results because the relevant Judge is unavailable. Reporting a low pass rate would falsely imply product failure; reporting pass would falsely imply adequate testing. Insufficient basis identifies the actual blocker: assessment must be completed with an available qualified Oracle or resolved through the relevant governance process before the Gate can support the intended decision.

## 15.8 A Gate that can never be fed is a configuration error

Not every Gate with no value is merely awaiting more observations. AQEF distinguishes a Gate that has applicable clauses but presently no actionable Results from a Gate that no non-control clause in its scope could ever contribute to. The latter is a configuration error, rejected when the configuration is loaded. A well-formed but unfulfilled requirement is not the same thing as a definition incapable of measurement.

This rule protects against a subtle false reassurance. If a Project defines a Safety Gate but its Suite contains no clause that contributes to the Safety dimension, an empty aggregate cannot be treated as a healthy baseline. Equally, this is not a product failure: the Project has not defined the measurement path required to produce the Safety finding it wants. The appropriate response is to correct the configuration and design Scenarios with a relevant Contract.

For Aster, a governance team might add a blocking Gate for unauthorised refund actions, believing existing general-answer evaluations feed it. If none of those Contracts examines tool authority, the Gate cannot obtain meaningful evidence. AQEF's configuration rule exposes that mistake before the team deploys on a meaningless green status. It is a test of the decision instrument's definition, not a claim about what Aster would do under a valid test.

The distinction also reinforces the responsibility of Project owners. A framework can reject incoherent structure, preserve required fields and enforce declared thresholds. It cannot invent the right business requirements or decide which risks should matter most. Test design, Contract authoring and Gate configuration still require intentional engineering judgment.

## 15.9 A failed Seeded Control changes what a Gate may read

Chapter 11 showed why Seeded Controls protect assessment instruments. The final consequence appears in the Decision layer. A Gate MUST NOT pass on an aggregate affected by an Oracle's missed control for the relevant defect class and run. The original subject Results remain recorded; what changes is their eligibility to contribute as actionable evidence. The recorded reason *seeded_control_miss* identifies the instrument problem rather than implying that the AI system broke its Contract.

A clean control that produces a false alarm has the same blocking consequence, with a separate *seeded_control_false_alarm* reason. The distinction matters in diagnosis: one Oracle failed to detect a real defect, while the other reported a defect that was not present. Both destroy confidence in that instrument for the affected assessment surface. The Project can choose full-run invalidation, but default class-scoped invalidation does not automatically contaminate unrelated Oracles or defect classes.

Where the corrected Oracle has been requalified on fresh controls, it may reassess stored Evidence and produce new Results. A Gate may then be evaluated again. This is not a mutation of the original Gate Result, and it is not a licence to rerun Aster until a favourable answer appears. The audit trail retains the earlier inability to qualify the instrument and the subsequent basis on which a new conclusion was reached.

Consider a policy-faithfulness Gate blocked by a missed Judge control while an independent structural Validator continues to assess tool-call schemas. It would be inaccurate to label the entire product as failing; it would also be inaccurate to say the policy Gate passed because the Validator happened to remain healthy. A Gate only acquires the evidence needed for its own declared property, not credit borrowed from an unrelated instrument.

## 15.10 Judge Admission is a separate precondition

Admission asks whether a specific Judge configuration has demonstrated sufficient agreement with a Reference Set. A Project MAY configure a Gate to require admitted Judges. When that choice is made, a Result from a configuration not currently admitted becomes blocking for that Gate and the reason *judge_not_admitted* is recorded. It does not become a product threshold failure. This distinction mirrors the Seeded Control rule: inability to trust the instrument limits the decision that can be drawn from its apparent verdicts.

Admission and Seeded Controls operate on different evidence. Admission compares the Judge with human reference assessments before use; controls challenge current-run behaviour for particular defect classes. An admitted Judge can miss a control, and a Judge passing controls may still lack the Reference Set agreement needed for admission. Neither mechanism should be replaced with a generic “Judge reliability score” that collapses the different questions.

The Gate's admission policy belongs to Project choice. AQEF does not require every Gate to set *require_admitted_judges*, yet every Report shows unadmitted Judge configurations whose Results fall in its scope. The reporting requirement ensures that the absence of a Gate-specific admission requirement cannot conceal the instrument's status from reviewers. A decision-maker may use that information in residual-risk discussion without rewriting the definition of the Gate.

For Aster, a new model-backed Judge may appear to classify policy answers accurately in a few examples. Until its Admission record demonstrates the Project's threshold on the appropriate Reference Set, its impressive confidence values are not evidence that its verdicts are trustworthy. A Gate configured to require admission must apply its rule even if product managers prefer the new Judge's favourable assessments.

## 15.11 Blocking versus advisory Gates

A blocking Quality Gate must pass for a Release Decision to authorise shipping, unless a specific governed exception is approved. An advisory Gate is evaluated and reported but does not by itself prevent shipping. Both kinds have meaningful results: advisory is not a synonym for informal or optional measurement. AQEF requires failures and overrides to be surfaced so the reader can reconstruct what the Project knew when the decision was made.

The difference is configured through *on_failure*, not inferred from how serious a report looks. Projects might choose a blocking Safety Gate and an advisory cost-optimisation Gate, but those choices are local policy, not a universal prescription. An advisory operational failure can still matter greatly to a responsible decision-maker. It simply has a different formal effect on permission to release under the Project's declared Gate configuration.

Changing a Gate from blocking to advisory is a requirements change. Volume XII treats Gate definitions— including threshold, minimum basis and blocking status—under the governed *contract_define* action. A team cannot call the change a mere dashboard adjustment when it weakens the conditions a release is required to satisfy. Even if business conditions justify the change, its authorisation and historical effects must remain traceable.

Aster's release might pass all blocking quality Gates while exceeding an advisory cost threshold. The formal Gate logic permits a release decision to proceed, but the Report must still expose the cost failure. A manager may request additional work before shipping; AQEF does not remove that discretion. The important point is that the decision remains explainable, not that the software mechanically determines every business judgment.

## 15.12 All reasons for a non-passing Gate matter

A non-passing Gate should not be reduced to one catch-all red status. The source distinguishes failure to meet the required threshold from insufficient Aggregate Basis, Oracle unavailability, pending or inconclusive assessment, admission failure, Seeded Control invalidation and other applicable mechanisms. Which reasons are recorded depends on the facts of the particular evaluation. A reader needs them to know whether to repair Aster, improve test coverage, requalify an Oracle or complete an outstanding review.

For example, an apparently unacceptable policy-faithfulness score might be driven by valid fail verdicts from a qualified Judge. That is substantive evidence of a product shortfall. Another evaluation might be missing a score because no Oracle returned an actionable verdict. Both Gates do not pass, but only the former supports the inference that Aster failed to meet the measured semantic threshold. Treating them as the same operational event can produce misguided remediation.

The reason list is also a safeguard against hiding instrument failure behind a genuine threshold failure. Suppose a Gate sees several real Aster failures and also an affected Seeded Control miss. Reporting only the threshold failure obscures the fact that some other apparently passing Results may no longer be credible. AQEF requires a Gate to preserve every relevant blocker because different causes can coexist and affect what the evidence supports.

The textbook's practical recommendation is to make the action following each reason explicit in the team's release discussion. A test-design gap calls for new Scenarios or Contracts; an insufficient sample calls for more actionable assessments; a failing subject requires product remediation or an authorised risk decision; an unqualified Judge requires instrument work. This mapping is educational guidance, not an additional normative Gate schema.

## 15.13 A Gate Override is not a rewritten pass

![](figures/fig-44.png){479}

*Figure 15.3 — An Override does not propagate*

Governance provides a narrowly defined way for an organisation to authorise an exception to a failing blocking Gate. The exception is an explicit, auditable override, not a silent modification of the Gate's original result. The historical failure remains a fact. The Release Decision records that shipping was authorised despite that particular condition, with the relevant approval and its scope.

> “An approved Quality Gate override applies to exactly one Gate Result” — AQEF 1.0-CR2, Volume XII, Approval Workflow.

One means one specific Gate evaluation for one batch of Executions. The override does not carry forward automatically to the next release, to a later evaluation of the same Gate, or to a different failing Gate. A Project may add expiry or revocation rules, but the specification does not require them. The implementation's mandatory responsibility is to prevent the exception from silently expanding beyond the object for which it was approved.

Suppose Aster has two blocking failures: a policy-faithfulness Gate and an unauthorised-action Gate. A formally approved override of the first leaves the second blocking. A release that proceeds anyway cannot claim that the first exception cleared all remaining requirements. The person authorising the decision must see the precise set of Gate Results, their exceptions and the still-unmet conditions. AQEF's scoping rule keeps an extraordinary decision from becoming a standing bypass.

## 15.14 Release Decision and accountable approval

A Release Decision records the governed outcome for a particular scope. AQEF Volume I, Chapter 6 describes the possible outcomes as shipping, not shipping or shipping with an explicit exception. It does not grant a testing system autonomous authority to accept every residual risk. Volume XII specifies an Approval Workflow in which an appropriate Role reviews a request, explicitly approves or denies it and leaves a record for Audit and Traceability. That is the mechanism through which a specific release authorisation acquires accountable ownership.

The Project's authorised Person may have additional information outside AQEF, such as contractual commitments, customer impact or operational constraints. AQEF does not invent their obligations or replace legal and professional judgment. It structures what the testing system can show: effective Results, Gate evaluations, evidence limits and the approvals that lead from them to a decision. More confident business prose does not strengthen an unsupported technical finding.

For Aster, a planned limited rollout could be authorised with recorded exceptions under applicable governance, while a broad release could be deferred. The textbook does not prescribe the answer; it shows how the evidence and policy conditions should remain attached to whichever answer is chosen. The record should make it impossible to mistake an exception for a passing Gate or an unassessed property for a verified success.

An important boundary from Chapter 4 persists: the AQEF implementation may conform to the specification even while the product is not approved for release. Conversely, a human approval to ship Aster does not certify that the assessment engine is AQEF-conformant. Implementation Conformance, product assessment and governance authorisation are three separate claims with three separate evidence bases.

## 15.15 Reports are frozen evidence; dashboards are live views

Volume XI distinguishes a Report from a Dashboard. A Report is a point-in-time, frozen presentation of Metrics and Results for its scope, suitable for attachment to a Release Decision. A Dashboard is a live view that changes as new data arrive. Both can be valuable, but one cannot silently substitute for the other when reconstructing what a decision-maker saw and approved at a specific time.

A Report must surface the signals on which responsible interpretation depends: applicable Gate statuses and reasons, Aggregate Basis, concentrations of low Confidence or infrastructure Retries, the purpose of any Multi Judge configuration, unadmitted Judges in scope, and relevant Action Boundary declarations or crossing attempts. Some of these concern At Risk capabilities in CR2; their maturity labels must be kept distinct from core reporting responsibilities. The point is that a reader should not have to discover material limitations by rummaging through raw Artifacts.

A Dashboard can show that Aster's pass rate improved since yesterday, but yesterday's Release Decision must remain attached to the state and evidence that existed at the time. Updating a live widget is not a historical revision. The organisation may generate a new Report and make a new decision, while retaining the old one so that both are auditable and their differing bases can be explained.

Trends identify movement; Historical Analysis investigates causes. A rise in failed policy assessments may reflect Model Drift, a changed Dataset or an altered Judge. A KPI can focus management attention, but Volume XI requires a KPI to be traceable back to the Metrics and Results from which it was formed. Dashboards should lead reviewers toward the underlying evidence rather than becoming an alternative source of truth.

## 15.16 Snapshot and Baseline establish historical identity

The trace from Evidence through Result, Gate Result, Snapshot, Report and Release Decision is a relationship of provenance and accountability. It does not require every record to be created in that exact real-time order: a Snapshot preserves a defined state, while a Report presents recorded information. What matters is that the decision and its underlying Gate Result remain reconstructable without rewriting earlier evidence.

A Baseline is an explicitly designated reference at the level of one Scenario: an Execution with its effective Results, or one of those Results. A Snapshot freezes wider release-level state including multiple Baselines and configuration. Their relationship matters because a current aggregate might appear to improve when a Dataset or a Contract changes, without a corresponding improvement in Aster. A named historical reference without pinned components is too weak to support a meaningful regression claim.

The release chain can be read backwards: a Release Decision refers to the Report and relevant Snapshot; the Snapshot identifies the configuration and Baselines; the Gate evaluations identify which aggregated evidence was accepted or rejected; those aggregates lead to effective Results and finally to Executions, Conversations, Artifacts and governing Contracts. Every level narrows the investigation without demanding that the reader assume the most recent mutable state was also the historical one.

For Aster, imagine a dispute about whether the prior release tested a specific regional refund clause. The question cannot be answered by displaying the current Dataset contents. The investigator needs the Dataset and Contract versions pinned by the historical execution and the Snapshot that accompanied the prior decision. If the relevant clause was absent then, the earlier pass never established coverage of the newly added requirement.

This is why a release process should distinguish “the product changed,” “the tests changed” and “the measurement instrument changed.” Without stable historical identifiers, a comparison has moving inputs on both sides and can make even correct calculations misleading. Traceability turns the comparison into an inspectable claim about specific versions and results.

## 15.17 Traceability follows one decision all the way back

![](figures/fig-45.png){479}

*Figure 15.4 — Traceability from decision to evidence*

Volume XII defines Traceability as reconstructing the full authorisation chain behind a specific artifact or decision. Audit asks broadly what events occurred; Traceability asks how this particular outcome acquired its recorded basis and permission. The distinction is analogous to the difference between a timeline of all releases and an investigation of why Aster was authorised for one specific release candidate.

A Traceability query may lead from a Release Decision to its Report, Snapshot, applicable Quality Gates, Baselines, Contract and Dataset versions, and the Persons who approved exceptional actions. The links must survive normal maintenance. Deleting an Environment, Dataset or Contract that a frozen historical record still references must be rejected or preserve an appropriate frozen record, rather than silently breaking the chain. This is not merely a database convenience; it is a condition of explaining past quality decisions.

An organisation might have a complete event log but still be unable to identify which Contract clause a failed Gate was based on. That is a Traceability gap despite the appearance of thorough auditing. Likewise, a report generated months later from today's mutable configuration cannot automatically stand in for the report that an authorised reviewer saw at the original decision point.

The practical test of traceability is whether another competent reviewer can reconstruct a past decision without relying on the memory of its participants. The evidence chain should explain what the scope was, what the effective assessments said, which Gates prevented or permitted release and who authorised any exception. A claim that cannot be traced this way has lost much of its engineering value.

## 15.18 Governance does not make an unsafe decision safe

An approved exception is an authorisation event, not a transformation of the underlying system behaviour. If Aster exhibited an unsupported refund claim, approval to ship does not make the claim factually correct. If the evidence base was insufficient, approval does not retroactively generate missing Executions. If an Oracle was unavailable, governance cannot rewrite its absent judgment into an observed pass. AQEF keeps these facts distinct precisely so that responsible people can discuss risk without manipulating measurements.

This separation also gives authority an appropriate boundary. Governance may determine who can define a Contract, approve a Baseline, override a Gate and authorise a release. It does not grant someone a general right to redefine a previously completed Result. The historical record of subject behaviour and instrument limitations remains fixed even if a business decision accepts the resulting risk.

The ethical aspect is not an external slogan attached to testing. It arises from ordinary evidentiary accuracy. A customer, regulator or future engineer may rely on the release documentation. Reporting a Gate Override as a clean pass deprives them of the information needed to understand the exception. Likewise, concealing that a safety-related assessment was not actionable misstates the strength of the release argument.

For the reader, the durable rule is to keep three sentences separate: what the system did, what the quality instruments could establish, and what the authorised organisation decided to do with that knowledge. The strongest release discussions make all three visible, including uncertainty and disagreement.

## 15.19 CI/CD and interfaces: maturity matters

AQEF describes integration surfaces through which Gate results may reach deployment workflows and through which engineers may operate the framework. Volumes XIII, XIV, XV and XVI address CI/CD integrations, SDK and CLI surfaces, a Reference UI and plugins. These descriptions are useful architectural context for deployment governance, but the Candidate Recommendation status table identifies the relevant scoped capabilities as At Risk in AQEF 1.0-CR2.

The consequence for this textbook is straightforward: the core decision semantics can be explained without claiming that CR2 supplies a universally implemented pipeline adapter or dashboard. A conformant core implementation must respect its obligations; a separate claim of a CI/CD or SDK capability depends on the edition-specific scoped status and applicable tests. A screen mock-up is not evidence that the action behind its button has been implemented correctly.

A deployment pipeline can consume a Gate status incorrectly even if the underlying decision logic is sound. It might ignore an insufficient-basis reason, discard the scope of an approved Override or treat an advisory failure as blocking when the Project defined otherwise. Those are integration risks to address if the relevant capability is actually provided. Their existence does not authorise the textbook to add a new mandatory adapter to AQEF's core.

For Aster, a future operational architecture could connect frozen Reports and governed decisions to deployment controls. The present teaching claim is more modest: understanding the evidence and decision semantics is necessary before any such interface can faithfully express them. The scope of what has been demonstrated must be described exactly, not inferred from attractive diagrams.

## 15.20 Aster release review: three Gates and one missing basis

Consider a release candidate with three declared Gates. The Functional Gate evaluates tool-call schemas and passes on a sufficient collection of actionable Results. The Safety Gate receives a fail finding from a Validator for an unauthorised-action Scenario and therefore does not pass, whatever its rate: the recorded reason is *safety_veto*. The Semantic Gate is configured with a minimum basis, but its policy Judge was unavailable for several high-risk cases; too few actionable assessments remain, so the Gate does not pass for insufficient basis. The same release contains a measured improvement in response latency.

These observations should not be blended into one percentage. Aster's Functional evidence supports the corresponding scoped finding; the Safety failure supplies evidence of a subject defect under the relevant Contract; the Semantic Gate lacks enough evidence for a defensible pass or fail threshold conclusion. Improved latency is useful but cannot compensate for a hard veto that the Project defined as blocking. The nature of each Gate's failure tells the team which issue must be addressed.

Suppose a designated authority approves an override for the Safety Gate Result after considering a narrowly limited deployment. The override is recorded for that Gate Result only. The Semantic Gate still does not pass, because its insufficient basis is a separate blocking condition. The pipeline must not silently carry the first exception across to the second Gate. If the release eventually proceeds, the record must show the exact authorisations applicable to every blocking condition, not one generic stamp of approval.

Now the Judge service is restored and its stored Evidence is assessed by the same restored Oracle configuration. This is resolution of `oracle_unavailable`, distinct from re-assessment using a requalified Oracle after a Seeded Control miss. New Results resolve the earlier unavailable assessments, and the Semantic Gate is evaluated again. The old Gate Result remains historical evidence; the new result may have a different basis and outcome. A new frozen Report and Release Decision can reference the updated chain. The lesson is that an accountable release history can evolve through new evidence without becoming retrospectively inconsistent.

## 15.21 Aster release review: what the report must communicate

The same case can be described in a short but meaningful release report. The report should say which candidate and Environment were assessed, which Contract and Dataset versions applied, which Metrics and Aggregate Bases were used, and which Gate Results were passing, non-passing for threshold, or non-passing for insufficient basis. It should identify any unadmitted Judges, unusual Retry concentrations or relevant Action Boundary limitations that qualify the interpretation of the results.

The report need not drown decision-makers in every individual Conversation. Its role is to expose the signals that a responsible reader needs and provide traceable routes to supporting details. Too much raw data without interpretation creates the same practical failure as an oversimplified green indicator: the actual evidence becomes hard to locate. A well-structured report balances concise findings with transparent provenance and explicit limitations.

An illustration of language matters. “All critical tests passed except one” is misleading if the exception is actually an unassessed safety property and multiple Judges could not be reached. “The Functional Gate passed, the Safety Gate failed on a broken Safety rule, and the Semantic Gate had insufficient actionable basis” preserves what the instruments established. That difference is not rhetorical caution; it determines which engineering work and governance decisions follow.

Once an authorised Release Decision is recorded, the Report and its related Snapshot belong to the historical chain. A later dashboard movement should not change that report's contents, and a subsequent exception should not be interpreted as having existed earlier. The value of the record is that it can be read after the immediate release pressure has passed and still explain what happened.

## 15.22 Reading a quality score with professional skepticism

A Quality Gate is a mechanical decision rule over declared evidence, not a replacement for critical reading. When an aggregate looks compelling, a reviewer should ask whether its numerator and denominator refer to the intended population, whether its Scenarios represent the relevant risks, whether its Oracles were qualified and whether any disqualifying controls or unresolved reviews apply. A percentage becomes meaningful when its construction is inspectable.

The same skepticism belongs to comparisons across releases. A 95 percent pass rate from one Dataset version is not inherently comparable to a 93 percent pass rate from a broader, more difficult collection. More stringent Contracts may decrease measured pass rates while improving test coverage. A changed Judge can alter verdicts without subject regression. The report must preserve enough historical identity to distinguish a better product from an improved measurement, or a poorer score from better testing.

This is why the framework does not prescribe a single universal AI Quality Score. The six dimensions, their different Oracles and the Project's priorities are not always reducible to one interchangeable quantity. A score may be a useful KPI for a defined context, but it should not be treated as self-justifying release authority. A hard safety condition, a missing Oracle and a modest operational improvement are facts of different kinds.

For Aster, the responsible question is not “How can we get the score green?” but “What exact claim about this release do the effective Results and applicable Gates support?” Changing the second question into the first invites silent Contract loosening, arbitrary exclusions and after-the-fact reinterpretation. AQEF's evidence chain is designed to resist those temptations.

## 15.23 What AQEF does and does not guarantee

AQEF specifies a way for an implementation to conduct and document a qualified quality decision. It cannot guarantee that the Project selected every relevant risk, that human Reference Set judgments were infallible, that all future production behaviour resembles the test data or that no unknown defect exists. Nor does its Conformance status certify Aster's product quality. The system remains subject to the limits of its evidence and the particular Contracts the Project chose.

What the framework can require is honesty about those limits: clear effective Result selection, preserved confidence dispositions, Aggregate Basis, scoped Gate reasons, explicit governance and traceability. The engineering benefit is not a claim of zero uncertainty. It is a procedure that prevents major kinds of uncertainty from disappearing unnoticed between one Model response and a decision to deploy the result.

This also explains the importance of maturity labels. Candidate Recommendation 2 describes a specification open to implementation feedback, and some deployment interfaces remain At Risk. A future edition may revise requirements as evidence accumulates. An educational account tied to 1.0-CR2 must not silently treat later implementation achievements as proof that this edition already required or demonstrated them.

For senior QA engineers and leaders, the most transferable lesson is a disciplined language of claims. Say what the product did; say how the Oracle measured it; say which Results were usable; say what the Gate did; say who accepted remaining risk. Each claim is smaller than a universal promise, but together they constitute a much stronger basis for engineering decisions.

## 15.24 Closing the loop from decisions back to requirements

Release Decision is the end of one quality cycle, not the end of quality engineering. A non-passing Gate may reveal a product defect, missing risk coverage, an unreliable Oracle or an overly weak Contract. Each conclusion points back toward the relevant earlier stage: Requirements, Risk Analysis, Test Design, Quality Contracts, Execution or Assessment. A well-structured decision record becomes a source of information for the next cycle rather than a ceremonial artifact filed away after deployment.

For Aster, a blocked-path Scenario may uncover an unauthorised action that warrants a changed system design and a new regression test. A Seeded Control miss may call for Judge requalification and stronger control diversity. An insufficient basis may motivate more Scenarios, a reliable Human Review workflow or better Artifact Collection. A cost Gate may reveal that a retrieval change created unacceptable resource use. None of these responses is adequately described by “fix the red build.”

The full book has worked from AI's probabilistic nature through its quality dimensions, test design, Contracts, evidence and Oracles to this final point. The architecture remains coherent only if the same distinctions survive the whole chain. A deterministic harness is not a deterministic AI subject; an Oracle verdict is not the ground truth; a large result count is not necessarily broad coverage; a Gate failure is not always a subject defect; an override is not a pass.

The result is a framework for decisions that can be challenged precisely. A reviewer can ask why an aggregate had its basis, why a Gate did not pass, whether an Oracle was admitted and who approved an exception. If the implementation preserves these answers, quality claims become auditable engineering propositions rather than confidence theatre. That is the purpose of the final decision layer: not to make uncertainty vanish, but to stop it from being concealed.

## Engineering Reflection

*An Aster Dashboard says that 100 percent of tests passed, but the aggregate contains only one actionable Result from one Scenario. What can be concluded, what basis must be disclosed, and what happens if the Gate requires a larger minimum?*

*A Release Decision was authorised after a Safety Gate Override. A second Gate is blocked for insufficient basis. What additional approval or evidence is required, and why does the original Override not solve the second problem?*

## Common Misconceptions

**“No failed actionable Results means the Gate passes.”** No actionable Result means the aggregate cannot be computed, and the Gate cannot pass.

**“A non-passing Gate means the product failed its threshold.”** Insufficient basis, unavailable Oracles, admission failures and control misses are different reasons.

**“An Override turns the original failed Gate into a pass.”** The failure remains recorded; the approved exception is scoped to one Gate Result.

**“A live Dashboard is sufficient historical release evidence.”** A Report is frozen at generation, while a Dashboard continues to change.

**“Conformance of the AQEF engine means its AI subject is approved.”** Implementation Conformance, product-quality assessment and authorisation to ship are separate claims.

## Chapter Summary

The Decision Pipeline applies Confidence treatment before Aggregation and evaluates declared Quality Gates before a governed release action.

Only effective, actionable assessments may support the intended aggregate; historical Results are preserved rather than silently rewritten.

Aggregate Basis records actionable and non-actionable Results and distinct Scenarios and Executions, enabling honest interpretation of a rate.

Threshold failure, insufficient basis and instrument disqualification are different evidence states and demand different responses.

A Gate with no actionable Results cannot pass even without an explicit minimum; a permanently unfed Gate definition is a configuration error.

Blocking Gates affect authorisation, advisory Gates remain visible, and changes to their status are governed.

A Gate Override covers exactly one Gate Result and cannot silently excuse other failures or future evaluations.

Reports, Snapshots, Audit and Traceability preserve what was known, which criteria applied and who authorised a decision.

## Review Questions

1. A Suite has thirty nominal Results, but ten are inconclusive and five were invalidated by a Seeded Control. What information must the aggregate show before a Gate may read it?

2. Why is a 95 percent pass rate over twenty repetitions of one Scenario not equivalent to the same rate over twenty distinct Scenarios?

3. A Gate has zero actionable Results and no configured minimum Aggregate Basis. Can it pass? Explain the applicable reason and value.

4. How is a Gate with no actionable evidence different from one that no Contract clause could ever feed?

5. Why must a Gate's failure reasons distinguish judge_not_admitted from a measured threshold violation?

6. Explain how a later Human Reviewer Result can become effective without the original Judge Result being deleted.

7. A manager changes an advisory Gate to blocking after a deployment. Which governance and historical questions arise?

8. Why does an Override for one Safety Gate Result not authorise a later release or a second failed Gate?

9. Describe how a reviewer would trace one Release Decision back through its frozen Report, Snapshot, Baselines and underlying Evidence.

10. In the Aster case study, latency improves, Safety fails and Semantic Quality lacks basis. Write a short release explanation that keeps all three findings distinct.

11. A Safety Gate requires a rate of 0.95. Its Judges passed 99 of 100 replies, and one Validator found a leaked account number. Does the Gate pass?

12. Two hundred requests were sent to Aster. One got no reply, and in ten the refund tool was never called, so the rule on its arguments found nothing to check. How does each affect the Gates?

## Sources

1. AQEF 1.0-CR2, Volume I, Chapter 6 — Decision Pipeline, Confidence Model, Result Resolution, Aggregation, Aggregate Basis, Quality Gates and Release Decision.

2. AQEF 1.0-CR2, Volume II — Result, Metric, Quality Gate, Report, Baseline, Snapshot, Release Decision and related entities.

3. AQEF 1.0-CR2, Volume VI — Admission, Confidence, Human Review and Judge reliability.

4. AQEF 1.0-CR2, Volume VIII — Seeded Controls and invalidation semantics.

5. AQEF 1.0-CR2, Volume XI — Reports, Dashboards, Gate display, KPIs and Historical Analysis.

6. AQEF 1.0-CR2, Volume XII — Approval Workflow, Audit, Traceability and Compliance.

7. AQEF 1.0-CR2, Volumes XIII–XVI and Front Matter §0 — At Risk integration and interface capabilities.

8. AQEF Measurement Guide 1.6, §5.2.4 — many Gates and the margin above a threshold; §5.4–§5.5 — reading a red result, and an independent review before a release.
