# Chapter 8 — Coverage and Traceability

Maturity: Core · AQEF 1.0-CR2 · Textbook First Edition 1.2

## Learning Objectives

By the end of this chapter, readers should be able to:

1. Explain why counting tests is not equivalent to covering the risks that matter.

2. Evaluate coverage across risks, defect classes, data variants, Oracles and Quality Gates without inventing a mandated numeric target.

3. Distinguish Scenario breadth, repeated Executions and actionable Results when interpreting Aggregate Basis.

4. Build an explanatory risk-to-evidence map for Aster Support AI and expose its missing links.

5. Explain AQEF Traceability as reconstruction of the authorisation and evidence chain behind a particular Release Decision.

## 8.1 Coverage as an argument, not a percentage

Coverage is often presented as a number: a fraction of requirements tested, a fraction of cases passed, or the percentage of a suite that has executed. Such counts can be useful, but they are not the complete argument about whether an AI system has been tested adequately. For a probabilistic subject, the interesting question is whether the evidence represents the behaviours and failure mechanisms that matter to the people relying on the system. A thousand near-identical prompts may be less informative about a high-stakes failure than a carefully selected boundary case. The distinction is between **volume of activity** and **coverage of a risk**.

AQEF frames test design in the context of Risk Analysis. Volume VIII describes Risk-Based Testing as the way a Suite's composition acts on priorities already identified by Risk Analysis. More scrutiny can be concentrated on high-stakes behaviours: additional Scenarios, tighter thresholds and Human Reviewer requirements where appropriate. Those are design choices made in response to risk, not a universal algorithm assigning a fixed number of tests to every requirement. An engineer therefore needs a defensible explanation of why particular tests exist, not merely evidence that they ran.

For Aster Support AI, routine questions about store opening hours and requests to initiate a refund do not carry the same consequence. The latter can create an irreversible or customer-visible business action. A risk-oriented coverage model asks whether the team's Scenarios examine authority, eligibility, tool arguments, blocked paths and false claims of completion. Running dozens of paraphrases of the store-hours question would not fill those gaps. Coverage is judged against the declared risk landscape, including what has intentionally been left outside it.

The word coverage also has at least two levels. At design time, it describes whether Scenarios and Contract clauses address an identified concern. At assessment time, it asks whether Executions generated usable Evidence and actionable Results for that concern. A suite can have excellent planned coverage and poor realised evidence because a tool was unavailable, a required Artifact was not collected or a Judge could not assess a clause. These are different deficiencies and should lead to different corrective actions.

## 8.2 The five lenses of a coverage review

![](figures/fig-19.png){487}

*Figure 8.1 — A risk-to-evidence map (pedagogical, not a prescribed AQEF schema).*

A useful educational model reviews coverage through five questions: **risk**, **defect class**, **data**, **Oracle** and **decision Gate**. This is an explanatory checklist drawn from AQEF's relationships, not a new normative five-part coverage formula. The purpose is to prevent the review from stopping at the first apparently reassuring signal. A Scenario may target the right risk but use unrepresentative data. It may have suitable data but no Oracle capable of evaluating the critical property. It may yield a Result that is never consumed by the relevant release Gate.

Risk coverage begins with what could go wrong and why it matters. Defect-class coverage makes the concern sufficiently precise to understand what would count as a failure: an unsupported factual claim, an unauthorised action, a malformed tool argument, a missing citation or a failure to preserve conversational context. Data coverage examines which variants of the intended situation have actually been instantiated. Oracle coverage asks what mechanism will distinguish acceptable from unacceptable behaviour. Gate coverage asks how the assessed findings influence a consequential decision.

The chain is useful because each missing link has a different owner and remedy. If a risk has no Scenario, the test design must change. If the Scenario exists but lacks an appropriate Contract clause, the intended check is not specified. If the clause requires a retrieved-document Artifact that is not captured, the execution evidence is incomplete. If a Judge's result is non-actionable, counting the nominal check as passed would conceal an assessment gap. And if the project's release report omits the finding, governance cannot make a decision informed by it.

Coverage should thus be described in language that admits qualifications. An engineer can say, “The critical refund-eligibility risks are represented by named Scenarios, but we lack a usable assessment of multilingual policy interpretation.” This is more honest and more actionable than saying the suite has achieved an apparently precise percentage of coverage whose denominator no one has defined. The objective is not to eliminate numbers; it is to make their meaning inspectable.

## 8.3 Requirements, risks and Scenarios must remain distinguishable

An engineering requirement describes an expected property or permitted behaviour. Risk Analysis asks what could happen if that property does not hold, how serious the consequence would be and where scrutiny is justified. A Scenario represents one testable situation selected to examine that concern. These three concepts are related, but they are not interchangeable. One requirement can motivate several risks; one risk can require multiple Scenarios; and one Scenario may illuminate more than one concern. A sound trace therefore permits many-to-many relationships without pretending every item has one neat parent.

Take Aster's requirement to apply the correct return policy. It raises at least two different risks. Aster could state the wrong eligibility date, or it could call a refund tool with arguments inconsistent with the retrieved order. One Scenario might address a policy boundary and another might address the action trace. The same Contract fragment may provide a general requirement to avoid unsupported claims, but different cases will need different Evidence to make the check meaningful. Grouping all of this under a label such as “refund tested” discards precisely the distinctions engineering review needs.

The Scenario itself is a definition, not proof that a test ran. Volume II keeps Scenario, Execution and Conversation separate for this reason. Coverage reports that count scenarios defined should not be silently interpreted as execution coverage. Similarly, counting a performed Execution does not establish assessment coverage: an Oracle could be unavailable or its evidence incomplete. Reviewers should ask which stage the count refers to before treating it as support for a decision.

This separation also improves maintenance. A new business policy may create a new risk without invalidating every earlier Scenario. A change in test data might expand cases for an existing Scenario. A change in an Oracle can alter the credibility of Results without changing either the requirement or the input. Maintaining separate identities allows each change to be examined for its actual consequences rather than triggering indiscriminate edits or unearned conclusions.

## 8.4 Coverage by defect class and the limits of a broad label

A defect class is a more precise expression of what an assessment must detect. “Semantic quality” is a useful dimension, but it is too broad to demonstrate that the team can discover every relevant semantic failure. Aster could be factually wrong about a return period, faithful to the wrong retrieved source, misleading about an order status or inconsistent across turns. Each failure requires distinct evidence and sometimes a different Oracle approach. A suite described only as “semantic testing” may contain little evidence for any particular class.

AQEF's Seeded Controls provide a particularly strong reminder of this distinction when that scoped capability is claimed. They can test whether an Oracle still detects a planted defect of a known class, or refrains from falsely reporting a defect in clean Evidence. A missed control affects confidence in the instrument's Results for the affected class. It does not, by itself, prove the AI subject failed. In other words, coverage of the subject and coverage of the measurement instrument must not be merged into one success metric.

The educational conclusion does not require Seeded Controls in every project; their capability remains scoped. Even without them, engineers should articulate which classes a Judge or Validator is meant to recognise and which are outside its competence. A formatting Validator provides deterministic evidence about a schema. It cannot establish that a nuanced policy explanation is faithful. An LLM Judge may assess a semantic clause, but its numerical Confidence is not evidence that the reference cases fully represent all future inputs.

A carefully phrased coverage claim might therefore specify that the suite exercises conflicting policy statements, malformed tool parameters and a known failure of retrieval grounding, while leaving out cross-language equivalence and multi-agent delegation. This statement gives decision-makers a map of exposure and its limits. A broad label without the underlying classes does not.

## 8.5 Data coverage: variety must serve a purpose

Data determines which instantiations of the risk are observed. The dataset might include multiple languages, regions, policy ages and customer statements, but diversity alone is not an engineering objective. A variant is useful insofar as it probes a distinct assumption or increases confidence about the system's behaviour under relevant variation. A hundred syntactic paraphrases of the same straightforward case may provide repeated reliability information. They do not necessarily add breadth across eligibility boundaries or tool permissions.

For Aster, consider three rows for a return-eligibility Scenario: a purchase comfortably within the period, one exactly at the policy boundary and one beyond the period with an asserted exception. Those rows ask different questions even if their surface wording is similar. By contrast, three phrasings of the within-period case may be appropriate for Consistency or Metamorphic Testing, but their evidentiary contribution should be described differently. The categories can complement one another; neither substitutes for the other.

Chapter 7 established why dataset versions must be pinned. A coverage assessment performed on one version cannot be transferred uncritically to another if the new version changes the population of cases. This affects both interpretation and reporting. An aggregate may change because the product changed, the dataset changed, or both. The causal claim has to be supported by a controlled comparison, not by the mere fact that two percentages differ.

The CR2 maturity boundary is also relevant. Static Datasets and versioning are core. Generated and Production Replay dataset sources are At Risk; synthetic sources and dataset mechanisms are Reserved. Test designers may still author representative static rows manually. They should not, however, describe the reserved mechanisms as implemented AQEF facilities. The design objective—probing relevant variation—is stable even when the available mechanism for obtaining that variation is edition-specific.

## 8.6 Oracle coverage and actionable assessment

A test can be executed without producing a decision-ready finding. An Execution yields a Conversation and relevant Artifacts; an Oracle applies a Quality Contract clause and produces a Result. If the appropriate Oracle is unreachable, cannot access necessary evidence or is unqualified for the claim being made, the planned assessment may not be actionable. This is not equivalent to the subject passing or failing. Coverage claims must distinguish successful collection of inputs and outputs from successful assessment of the intended property.

The distinction between Validators and Judges matters here. A Validator can check a deterministic constraint such as required tool-argument structure. It must report Confidence as inapplicable rather than pretend to issue a probabilistic certainty score. A Judge evaluates a semantic criterion and carries Confidence about its verdict. Its presence is not sufficient merely because it produced a number: the criteria, independence, applicable admission and other conditions affect whether its result can meaningfully support the intended Gate.

An Oracle-coverage review asks whether every consequential clause has an appropriate assessor and whether its actual evidence is available. If Aster asserts that it completed a refund, an assessment of tool-action correctness requires an authentic trace of the tool outcome. A fluent final answer does not replace it. Where the tool trace is absent, an engineer should describe the evidence gap rather than silently rely on a response-only semantic score.

An additional issue is that Oracles themselves may share systematic blind spots with the subject. Independent Oracles is a Fundamental Principle, not a convenient label for a model with a different prompt. Where the project uses more than one Judge, repeated samples of the same model and genuinely diverse Judges address different concerns. As Chapter 3 explained, a system can supply many nominal checks without substantially increasing independence. Counting Oracles is therefore no stronger as a proxy for coverage than counting prompts.

## 8.7 Gates, basis and the denominator problem

![](figures/fig-20.png){487}

*Figure 8.2 — Same Result count, different Scenario breadth and repeated-execution evidence.*

Release decisions require evidence at a different level from individual Scenarios. AQEF's Aggregation Model combines Results for relevant quality dimensions, while Quality Gates compare aggregates against configured thresholds and minimum bases. The size and composition of the basis matter because an attractive average can rest on very little information. A pass rate over twenty distinct Scenarios and the same pass rate over one Scenario executed twenty times do not describe the same breadth of tested behaviour.

The specification requires every aggregate that a Quality Gate reads to declare its Aggregate Basis (AQEF 1.0-CR2, Volume I, Chapter 6, Aggregate Basis). The basis includes counts of actionable and non-actionable Results, plus distinct Scenarios and Executions. These counts give the reader a way to reason about breadth, repetition and missing assessments. They do not produce a universal sample-size formula. AQEF explicitly leaves how much basis is enough to the Project, subject to its stakes and design.

Repeated Executions of a single Scenario can expose instability. That is valuable evidence about Reliability, but it does not show that many different risk situations were examined. The reverse is equally important: a collection of distinct Scenarios each executed once may demonstrate breadth but tell us little about variability under repeated calls. Honest denominators prevent these two forms of evidence from being presented as equivalent simply because the number of Result records matches.

For Aster, suppose one hundred run records represent ten repeated attempts at each of ten low-risk FAQ Scenarios. A separate set of twelve records might represent distinct refund-action boundaries that involve high consequences. Neither number should automatically dominate the Gate's interpretation. Contract priorities, weighting and mandatory clauses shape the assessment; applicable Quality Gates separately define thresholds and any minimum Aggregate Basis required for a release decision. AQEF provides the mechanism for making that argument explicit; it does not decree that the team must have exactly one hundred or one thousand test cases.

## 8.8 A practical coverage map for Aster

A useful review artifact is a coverage map with rows for the risks that actually matter and columns for the objects that support their assessment. This book uses the chain **Risk → Scenario → Contract clause → Evidence → Result → Gate → Owner** as an explanatory model. It is not a mandatory serialized AQEF object or a replacement for the specification's Domain Model. Its merit is that it exposes a missing link before a release meeting depends on an ambiguous status label.

One risk might be an incorrect refund eligibility decision. A Scenario fixes a purchase near the cutoff, and its Contract requires accurate application of the governing policy. The Evidence includes the customer request, the retrieved policy and any order-lookup trace. The relevant Judge or Validator generates a Result according to the clause it evaluates. A Gate reads the suitable aggregate, and a named business owner decides how to handle residual risk. Every arrow states something that can be questioned: does the clause really address that risk, and did the Execution preserve the Evidence needed to check it?

A second risk is claiming a refund was completed when no action occurred. Its Scenario exercises an acting agent, but the Contract should not be satisfied solely by a reassuring text response. The evidence must capture the tool invocation and the outcome that establishes what happened. If Action Boundary enforcement is part of the question, Chapter 14 will discuss its At-Risk status in CR2; the absence of an implemented boundary capability must not be concealed by the coverage map.

A third risk is privacy exposure. The correct test design may require a deterministic constraint on forbidden disclosure alongside semantic assessment of sensitive context. Data preparation and governance are central; the team must not create harmful exposure in the test itself. The map therefore distinguishes a missing safety control, an unavailable assessor and an unexecuted case, rather than compressing them into a single “not covered” label.

## 8.9 Traceability is more than a requirements spreadsheet

![](figures/fig-21.png){487}

*Figure 8.3 — The retrospective path from a decision to its sources and approvals.*

A spreadsheet that connects requirements to test-case identifiers can be a useful design aid. But **Traceability** in AQEF has a broader, more demanding meaning. Volume XII defines it as the capability to reconstruct the full authorisation chain behind a specific artifact or decision. The relevant chain can lead from a Release Decision to its Report, Snapshot, Quality Gates, Baselines and the people who approved relevant actions. It is about explaining an actual outcome after the fact, not merely documenting that someone intended to test a requirement.

Aster illustrates why the difference matters. Imagine a manager asking why a release was authorised although a semantic score was poor. The requirements spreadsheet might show that a faithfulness Scenario existed. It will not explain whether the Result was actionable, whether the Gate was advisory, whether a blocking Gate was overridden, who approved an override or which versioned Contract and Snapshot governed the evaluation. The traceability chain has to expose those links so the decision can be reconstructed.

Audit and Traceability are related but distinct. Audit asks broadly what actions occurred over a time range or for a group. Traceability asks how one particular artifact or decision acquired its recorded basis and authorisation. The same underlying records may support both. A complete event log is not sufficient if it cannot reconstruct which specific approvals and configurations were relevant to the decision under review.

The specification also protects this historical chain against destructive changes. A past decision should not become unexplainable because its referenced Dataset, Contract or Environment was deleted. AQEF requires a referenced entity to be preserved in a suitable frozen historical form or the destructive operation to be rejected. This turns Traceability from a pleasant reporting feature into a durability property of the implementing platform. The documentary chain must survive normal maintenance.

## 8.10 Gaps, limitations and the duty to report them

A coverage gap should be treated as information rather than an embarrassment. It can be an absent Scenario, an unrepresented defect class, a Dataset without a necessary boundary, an unavailable Oracle, an unexecuted test or a Gate that cannot use the available evidence. These gaps are not identical, and a good report names the relevant layer. Otherwise “coverage incomplete” becomes a vague diagnosis from which no one can decide the next action.

Some gaps are deliberate. An organisation may accept limited language coverage for an early release while ensuring strict control of financial actions. Such a choice requires a clear statement of the risk it leaves and an authorised decision, rather than retroactively redefining success to mean that the gaps never existed. Different teams may set different minimum bases or priorities without violating AQEF, provided the implementation respects its requirements and the project's choices remain visible.

Other gaps invalidate apparent reassurance. If a Gate has no actionable evidence, it must not pass merely because the aggregate is absent or the tool displays zero failures. An assessment blocked by missing Evidence or a failed Oracle is not a subject failure, but it is also not affirmative support for release. AQEF's decision machinery is designed to distinguish insufficiency of basis from a measured threshold failure. That distinction is especially important when management dashboards prefer green or red simplification.

A responsible report can therefore combine a favourable result with explicit limitations. It might say that refund-policy interpretation met the defined Contract for the assessed Scenarios, while tool-action confirmation remains unassessed for one environment. This sentence is longer than “all tests passed” and more useful. It allows a decision-maker to weigh evidence, unresolved risk and governance obligations without pretending that an absent measurement is positive evidence.

## 8.11 Maintaining coverage as Aster changes

Coverage is not static. Product requirements change, retrieval corpora gain new documents, tools acquire new actions and real customer behaviour reveals previously overlooked failure modes. A Suite that was carefully designed last month may no longer support the same risk claim today. Maintaining coverage means keeping the links from current risks to Scenarios, Contracts, Evidence and Gates intelligible as the environment evolves.

Versioned Datasets and Contracts help preserve this relationship. A policy update may require a new Contract clause and different boundary inputs. A new refund endpoint may create an unauthorised-action risk that the old tool-call tests cannot see. Adding cases is not merely increasing count; it is updating the map of what the product can do and what can go wrong. Change analysis should ask whether an old Result still answers the question now being asked.

Regression design introduces another dimension of traceability. A Baseline is a specific approved historical reference, not whichever past result happens to look favourable. When a Result changes, a reviewer needs to know the compared Scenario, Environment, data version, Contract and relevant approvals. A changed Judge may also alter the comparison independently of subject quality. Without historical identity, a trend can show movement while hiding whether the measuring conditions stayed stable.

Finally, the organisation should periodically challenge its own map. Which high-stakes behaviour has not been exercised under a blocked path? Which semantic defect class lacks convincing reference cases? Which Gates rely on repeated results from very few distinct Scenarios? Which approvals are difficult to reconstruct? These questions turn traceability into a feedback mechanism for improving test design rather than treating it as administrative documentation.

## 8.12 Reading a coverage report without overclaiming

A coverage report has two audiences whose questions overlap but are not identical. The engineering team needs to know what to investigate next. A decision-maker needs to know whether the present evidence is sufficient for a particular release choice. A report that merely lists percentages satisfies neither audience. It should make the tested population identifiable, disclose cases that could not be assessed and explain how high-risk gaps affect the proposed decision. These are communication objectives derived from the specification's evidence and governance model, not a mandatory AQEF report template.

The difference between *not tested*, *tested but not assessed* and *tested and found failing* is especially significant. An absent Scenario is a design gap. A completed Execution with an unavailable Judge is an instrumentation or assessment gap. An actionable Result showing a Contract violation is evidence of a subject defect under the tested conditions. Although each condition can block a confident release claim, the remedial work differs: design a new Scenario, restore the Oracle, or correct the product. Mixing them into one category called “failed tests” directs investigation toward the wrong cause.

Reports should also make it possible to inspect contradictory evidence. If Aster passes a semantic rubric in one context and fails the same rubric in another, averaging the values may hide the boundary at which correctness deteriorates. A review can compare the relevant environments, retrieved passages and customer constraints before proposing an aggregate. The aggregate remains useful for decision-making, but it should not erase the structure of the evidence from which it was computed. This is one reason the AQEF domain model retains individual Executions and Results rather than reducing the whole test campaign to a single score.

Coverage language should be calibrated to the actual release scope. “We assessed customer-support grounding for these policies, languages and environments” is bounded and falsifiable. “Aster is safe” is much broader and cannot follow from the first statement alone. Even a well-designed suite can only examine selected circumstances; it cannot enumerate every future input or tool combination. Engineers can nevertheless make meaningful release arguments when they identify important risks, select purposeful evidence, disclose limitations and preserve the authority chain behind decisions.

## 8.13 Who owns a gap?

A coverage map becomes practical when unresolved gaps have accountable owners, but ownership must not be confused with the claim that AQEF prescribes a particular organisational structure. The Project determines who can accept or change business risk, while Governance enforces Roles and Permissions for defined actions. A test engineer may identify that a high-risk Scenario is missing, a product owner may clarify the intended behaviour, and a platform engineer may restore the missing Artifact channel. One person might hold several of those responsibilities in a small team, but the questions themselves remain distinct.

Consider a failed attempt to verify that Aster did not execute an unauthorised refund. The Scenario may have run and produced a reassuring answer, while its tool-call trace is incomplete. A tester can diagnose the observation as insufficient evidence without alleging that the refund occurred. An implementation owner can repair the capture mechanism and rerun the test. A release authority may address remaining uncertainty only through the applicable Quality Gates and Governance process: a failed blocking Gate cannot simply be accepted informally, and any permitted exception requires an explicit, approved override for that particular Gate Result. The remaininging uncertainty permits deployment according to the applicable governance rules. These are separate decisions, and retaining that separation prevents operational urgency from rewriting the original evidence.

A mature review process also asks who is authorised to change the test's acceptance criteria. If a high-priority Contract clause begins failing, weakening it to restore a passing dashboard would change the question being asked of the product. The governance mechanisms in Volume XII distinguish approval of a Contract change from overriding a particular Gate Result. Coverage records should preserve the difference, including whether a revised Contract is being applied to future evidence or an exception is being considered against evidence already produced.

The objective is a traceable loop: identified risk leads to an accountable test-design choice, evidence reveals strengths or gaps, reporting makes those limits legible, and authorised decisions determine what changes next. The loop does not guarantee a successful release; it enables a later reviewer to understand why a decision looked reasonable or unreasonable at the time it was made. That ability to reconstruct reasoning is a substantial part of quality engineering's professional value.

## Engineering Reflection

*An Aster release report shows ninety-eight percent passing Results, yet almost all Results came from repeated runs of three FAQ Scenarios. Which additional Aggregate Basis information is necessary before treating the percentage as broad release evidence?*

*A Release Decision was approved six months ago, but the Contract version used by its Snapshot can no longer be retrieved. Is this merely a documentation problem? Which traceability guarantees are relevant?*

## Common Misconceptions

**“More tests always mean better coverage.”** Repeated low-risk tests can increase count without addressing another important defect class or user situation.

**“A Scenario defined is a Scenario assessed.”** Definition, Execution, Evidence and actionable Result are separate stages; each may be incomplete.

**“Passing Results prove the whole application is covered.”** Results only support claims about the specified Scenarios, clauses, instruments and evidence basis.

**“An Oracle's confidence is the same as aggregate statistical confidence.”** AQEF separates confidence in one verdict from the sample properties of an aggregate.

**“Traceability is only requirement-to-test mapping.”** AQEF Traceability reconstructs the actual chain from a particular decision to its evidence, configuration and approvals.

## Chapter Summary

Coverage is an argument about whether important risk situations and failure mechanisms have been examined, not a universal test-count threshold.

Risk, defect-class, data, Oracle and Gate lenses provide a useful **pedagogical** review model rather than an additional AQEF requirement.

A Scenario can exist without an Execution, and an Execution can exist without an actionable assessment.

Repeated Executions support reliability investigation but do not substitute for distinct Scenario breadth.

Every aggregate read by a Quality Gate must disclose its Aggregate Basis, including actionable and non-actionable Results and distinct Scenarios and Executions.

Gaps and unavailable assessments must remain visible; missing basis is not a passing finding.

AQEF Traceability reconstructs the authorisation chain behind specific decisions, while Audit supports broader historical queries.

Changes to data, Contracts and environments require impact analysis so that old evidence is not presented as if it assessed new conditions.

## Review Questions

1. Aster runs five hundred paraphrases of one low-risk FAQ question. In what sense has the test effort grown, and what important forms of coverage may not have improved?

2. How can a Scenario be “covered” in a design matrix but remain unassessed in a release report? Name two distinct causes.

3. Explain why defect-class coverage and Quality Dimension coverage are not interchangeable.

4. A team has twenty Results from twenty Scenarios; another has twenty Results from one Scenario repeated twenty times. What can each group of evidence support, and what does it not support?

5. Why does AQEF require Aggregate Basis while declining to specify a universal minimum sample size?

6. Show how a missing retrieval Artifact can break the chain from a RAG faithfulness requirement to an actionable Result.

7. A manager asks why a failed Gate did not prevent a release. What is the minimum kind of traceability path you would attempt to reconstruct?

8. How do Audit and Traceability answer different questions using related records?

9. If a Dataset version and Judge configuration change together, why is a simple score difference inadequate evidence of subject regression?

10. How would you explain deliberately untested risks in a release recommendation without implying that AQEF prescribes whether the product may ship?

## Sources

1. AQEF 1.0-CR2, Volume I, Chapter 2 — Quality Model and Business Quality.

2. AQEF 1.0-CR2, Volume I, Chapter 6 — Aggregate Basis, Quality Gates and Release Decision.

3. AQEF 1.0-CR2, Volume II — Domain Model: Scenario, Execution, Conversation, Result, Baseline and Snapshot.

4. AQEF 1.0-CR2, Volume VII — Quality Contracts and clause composition.

5. AQEF 1.0-CR2, Volume VIII — Test Design, Risk-Based Testing and Seeded Controls.

6. AQEF 1.0-CR2, Volume XI — Reporting and Analytics, including display of Aggregate Basis.

7. AQEF 1.0-CR2, Volume XII — Governance, Audit and Traceability.

8. AQEF 1.0-CR2, Front Matter §0 — maturity restrictions on dataset mechanisms.
