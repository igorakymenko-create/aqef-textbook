# Chapter 12 — More Than One Judge

Maturity: Implemented (multi_judge) · AQEF 1.0-CR2 · Textbook First Edition 1.2

## Learning Objectives

After this chapter, the reader should be able to:

1. Distinguish Multi Judge configured for independence from repeated sampling configured for stability.

2. Explain Consensus, Voting and the meaning of a declared voting threshold without confusing agreement with accuracy.

3. Calculate a qualified panel's denominator and explain how Seeded Control exclusions affect quorum.

4. Explain why a Multi Judge panel is admitted only when each member configuration is admitted.

5. Trace disagreement to Human Review and interpret the panel's effect on Aster Support AI's assessment evidence.

## 12.1 Why one Judge may not be enough

A Judge is an assessment instrument, not an infallible witness. It can misinterpret a policy, overlook a qualification in retrieved context, or give the right verdict for the wrong reason. Chapters 9 through 11 established three ways to question its reliability: understand its mechanics, qualify its configuration against human reference judgments, and challenge its current behaviour with Seeded Controls. Multi Judge introduces another possibility: involve more than one assessment process in evaluating the same Conversation. The immediate gain is not necessarily a better score. It is the opportunity to learn whether the proposed judgment survives a different perspective.

For Aster Support AI, imagine an answer that correctly states a refund deadline but implies that a customer has already received money. A Judge trained to attend to policy dates might mark the answer as acceptable; another, independently constructed Judge might notice the unsupported claim of completion. Their disagreement reveals uncertainty about a property the Contract may need to distinguish. Combining several opinions without examining the source of disagreement would conceal precisely the new evidence the panel supplied.

Multi Judge is a scoped Implemented capability in AQEF 1.0-CR2, not a requirement that every implementation run many Judges for every Scenario. Its design is governed by a more basic principle: Independent Oracles. Yet multiple executions of an instrument do not automatically create independence. The purpose of the panel must be explicit and its composition meaningful. Otherwise complexity increases while evidence quality remains almost unchanged.

The central question of this chapter is therefore not how to make a vote. It is what a panel can legitimately claim: what its members measured, why those members were chosen, how many qualified members actually counted, what their disagreements meant and what should happen when the decision is not supported by enough reliable assessment.

## 12.2 Two purposes: independence and stability

![](figures/fig-31.png){482}

*Figure 12.1 — Independence and stability answer different questions.*

A multi-Judge arrangement may be configured for **independence** or for **stability**. Independence uses genuinely distinct Judges, for example different model families or meaningfully different criteria formulations, to reduce shared blind spots. Stability repeatedly samples a single Judge configuration to observe variability in that configuration's own verdicts. Both are sensible questions. They are not the same question, and their evidence must not be reported as though it were interchangeable.

The specification makes this distinction normative:

> “A Multi Judge configuration MUST be explicit about which it is providing.” — AQEF 1.0-CR2, Volume VI, Multi Judge.

If three independent Judges disagree over the same refund policy clause, the disagreement can be evidence that the Conversation is semantically difficult or that criteria are ambiguous. If three runs of the same Judge disagree, the variance more directly indicates that this Judge's decision process is unstable under repeated sampling. The second finding may motivate investigation of the instrument's consistency, prompts or Confidence behaviour. It does not establish that three separately developed perspectives saw the same case.

Aster's team might sample its existing Judge five times after noticing fluctuating decisions on customer intent. That can estimate the practical stability of that Judge for the tested evidence. Alternatively, the team could compare two independent model families under the same Contract clause. That may expose correlated reasoning defects differently. A report should identify the chosen purpose before presenting a consensus score, because a repeated sample is not a new independent expert.

## 12.3 Independence is an engineering property, not a headcount

Counting models can be misleading. Three deployed endpoints may use the same underlying model family, near-identical assessment instructions and the same retrieved context; their agreement can be highly correlated. They may all fail to notice a policy exception precisely because their representations of the policy are similar. An independence-oriented panel seeks meaningfully different failure mechanisms, not merely different network addresses.

Evidence of independence is stronger when reviewers can identify different failure pathways, assessment evidence or criteria and compare disagreement patterns across difficult cases. Distinct model labels, vendors or endpoints alone are not measurements of error independence, and correlated failures may remain even when all panel members agree.

This does not mean independence must be absolute. Models can share training corpora, interface conventions and industry assumptions without being literally identical. The practical engineering challenge is to understand plausible shared failure modes and to avoid claiming an independence level that has not been demonstrated. Different criteria phrasings, distinct model families and human reference judgments can provide useful diversity, but each should be evaluated for the specific defect class involved.

For Aster, a panel evaluating unsupported action claims might include one Judge focused on the literal tool trace and another that compares the customer-facing statement to the recorded tool outcome. Both still assess an explicit Contract, but they approach the relation from different evidence emphases. If both make the same wrong assumption about what a successful refund API call means, the team has a shared conceptual blind spot despite surface diversity.

Independence is therefore tied to design review. A panel description should state which failure modes diversity is expected to address, what evidence members can inspect and whether their judgments are meaningfully distinct. Those are sensible explanatory questions, not a new AQEF numerical independence index. AQEF does not prescribe a universal number of models or a fixed percentage of model-family diversity.

## 12.4 A panel still evaluates one Contract

A multi-Judge panel does not replace Quality Contracts with a collection of personal preferences. Each member assesses the relevant Conversation or Artifacts against criteria the Contract makes explicit. If one member checks fidelity to retrieved text and another checks customer empathy, their outputs are not alternative votes on a single undifferentiated claim. They are different quality properties and should be represented through distinct clauses or a clearly defined panel assessment.

Suppose Aster gives an answer that is polite but states the wrong deadline. The panel cannot reasonably average politeness with policy correctness and then assert that the deadline is correct. A Contract that treats policy faithfulness as a hard requirement must preserve that obligation. The existence of multiple evaluators does not authorise the implementation to weaken the clause, invent new criteria or alter a declared failure rule.

Panel design should follow the intended use of evidence. If the goal is to assess whether Aster grounded its answer in the retrieved policy, members should have the policy passage or its relevant Artifact. If it is absent, a panel of ten Judges does not manufacture the missing provenance. Several instruments looking at incomplete evidence can agree and still be unable to answer the project's actual question.

The disciplined reading is to separate three things: individual member verdicts, the configured mechanism for combining qualified member outputs and the downstream Gate's use of the resulting assessment. Multi Judge applies in the Assessment layer. The Project's final release choice remains a Decision-layer and governance question.

## 12.5 Consensus does not erase disagreement

Consensus describes how the eligible Judge Results are reduced to a panel outcome. It can use voting over discrete pass/fail judgments or a specified method of combining scores. What matters is that the mechanism is declared and that its interpretation respects the purpose of the configuration. Agreement among independent members can strengthen a finding within a defined scope; disagreement can be equally valuable evidence of ambiguity, inconsistent criteria or uncertain subject behaviour.

A common mistake is to average away disagreement as though the only goal were a tidy number. Imagine two independent Judges agreeing that Aster's refund answer is accurate and a third reporting that it falsely asserts an action was completed. A simple favourable majority may be permitted by a chosen voting rule, but an engineer still needs to understand whether the dissent concerns a distinct high-impact clause. If it does, the Contract's design or human escalation policy may need attention. The vote does not automatically settle every normative or business concern.

AQEF treats unresolved disagreement as a legitimate Human Review trigger; routing to Human Review is the default when neither side reaches the declared voting threshold. This is consistent with the wider principle that uncertainty about an assessment must remain visible rather than being renamed as subject success. A reviewer can inspect the original Evidence, the panel criteria and the source of disagreement before recording an effective assessment.

The presence of a consensus mechanism is not proof that a result is well founded. A panel composed of unadmitted or temporarily unqualified instruments cannot gain credibility simply by agreeing. Qualification and quorum must be examined before the final count is interpreted.

## 12.6 Voting: thresholds and honest denominators

Voting is the most transparent consensus mechanism when Judges issue discrete pass or fail verdicts. AQEF allows *majority*, *unanimous*, or a stated fractional threshold greater than one half and at most one. The threshold is applied to the **number of eligible verdicts actually counted**, not automatically to the number of configured members. The number required is the ceiling of the threshold multiplied by that counted population.

The distinction becomes concrete with five counted members and a threshold of 0.75: four matching votes are required. Three matching votes are insufficient even though they form a numerical majority. With a majority threshold and five counted members, three matching votes suffice. A fraction of 0.5 or less is not allowed because both sides of a split vote could then meet it simultaneously. These are defined requirements, not suggested heuristics for Aster.

Which threshold applies when nobody chose one depends on the panel’s purpose. For stability the default is *majority*. For independence there is no default: the configuration must declare its threshold, because under a majority the Judges that missed a defect outvote the one that found it. Whether the majority decides, or one finding counts, is a decision the author has to make visibly.

A panel might be configured with five members but count only four because one Judge missed a Seeded Control for the affected defect class. A threshold of 0.75 then requires three agreeing votes among the four qualified members, provided the panel still meets its quorum. Saying 'three of five agreed' obscures both the actual denominator and the reason a member was excluded. AQEF requires panel Results to state how many Judges were configured and counted.

Reports must also avoid confusing vote proportion with Confidence or correctness. Four votes out of five is a descriptive statement about agreement in the eligible panel, not an empirically measured 80% chance that the answer is correct. Even unanimous voting cannot reveal a blind spot shared by every member.

## 12.7 Quorum after a failed Seeded Control

![](figures/fig-32.png){482}

*Figure 12.2 — Configured membership, qualified count and quorum.*

Quorum asks how many qualified members must remain before the panel is allowed to form a Result for the affected clauses. AQEF allows a Multi Judge configuration to declare *min_qualified*. If the number of qualified members is at or above that value, Consensus can proceed using those members. Below it, the panel's Results for the affected clauses become *not_assessed* because a qualified assessment did not take place.

Without an explicit quorum, the full configured panel is required. This default is deliberately conservative: if any member is excluded after a missed control, the panel cannot quietly proceed as though the excluded member had never been part of the configured assessment. A user-specified quorum can allow a smaller eligible group to proceed, but it is an explicit design decision rather than an automatic convenience.

An odd-sized panel is not guaranteed to produce an odd-sized eligible population. Three Judges may become two after one exclusion, exposing the possibility of a tie. If the two remaining Judges disagree and neither side meets the declared threshold, the disagreement policy applies. The engine must not select a winner solely because the original panel was intended to have an odd number of members.

Stability configurations have a further detail: if repeated samples of one Judge are used and that Judge misses a control, every sample of the disqualified Judge is excluded. Multiple samples cannot be used to outvote a demonstrated failure of their common instrument. Panel accounting in that mode counts samples configured and counted, not fictional independent Judge identities.

## 12.8 Admission is a separate gate on reliability

Chapter 10 established Admission as an assessment of one Judge configuration against a human-labeled Reference Set. Multi Judge inherits that obligation for its members. The panel is admitted only when every Judge configuration in it is admitted. A panel cannot obtain admission by combining one trustworthy member with another that failed its own reference comparison.

This does not mean every Project automatically requires Admission for every Gate. AQEF allows the Project to use *require_admitted_judges* on a Quality Gate. Where it is required, a Result from a Judge configuration that is not admitted blocks that Gate and records *judge_not_admitted*. Whether or not a Gate requires admission, Reports identify the Judges in scope that have not been admitted. Engineers should distinguish the panel's admission status from its current-run quorum and from a particular vote.

Aster may have a three-member panel whose all members passed Admission yesterday. Today one member misses a Seeded Control. The panel's historical admission rule and its current-run eligible count answer different questions: Admission concerns demonstrated agreement with reference judgments; control qualification concerns whether a Judge is currently usable for a defect class. The panel may still be admitted in the historical sense while the current-run quorum rule prevents a result.

Changing a member's model, instructions or assessment criteria creates a different Judge configuration for Admission purposes. Replacing an unreliable member without assessing the new configuration does not preserve the old member's Admission merely because the rest of the panel remains unchanged. The statement of what is admitted must track the actual participants.

## 12.9 Confidence remains a separate statement

A Judge's Confidence represents its own uncertainty in its verdict. It is not the number of other Judges agreeing, the business importance of the property, or the accuracy of the final panel. AQEF permits several methods for producing it, including self-reported or probability-based estimates. Agreement with other Judges is not one of them.

For a panel, the degree of agreement can serve as additional information about the stability or divergence of its assessments. It must not silently replace the Confidence that a Judge is required to supply. High agreement and high Confidence may coexist with correlated error. Low agreement can occur even when each member reports high Confidence, indicating that at least some confidence statements deserve investigation.

When a panel votes, its Result does need one Confidence, and AQEF says which: the lowest among the Judges on the side of the verdict. If two Judges pass a reply at 0.95 and 0.80 and a third fails it, and the threshold gives the verdict to the two, the panel’s Confidence is 0.80. With a required Confidence of 0.90 the Result is not actionable. A panel is therefore no more certain than the least certain Judge it relies on, and one confident member cannot lift a doubtful one.

An illustrative Aster case makes the point: two Judges confidently approve a reply while a third confidently rejects it for an unsupported tool-action claim. Reporting an average confidence number might hide that the members disagree about a consequential fact. A suitable Review could be more informative than a refined decimal aggregate. The proper path depends on the Contract's explicit rules, not an after-the-fact preference for a clean-looking report.

This separation also prevents accidental misuse of historical calibration findings. If one member's Confidence has previously aligned with accuracy, that supports its calibration argument. It does not make all dissenting members wrong or justify overriding the configured quorum. Reliability mechanisms supply different kinds of evidence and must retain their own meanings.

## 12.10 Human Review at the disagreement boundary

![](figures/fig-33.png){482}

*Figure 12.3 — Disagreement can lead to recorded Human Review.*

Human Review enters when the declared workflow calls for a person to resolve ambiguity or disagreement. It is not a hidden tie-breaking algorithm. AQEF's Human Reviewer is an Oracle with its own recorded assessment, governed by the same principle that decisions must be traceable and that earlier findings are not overwritten. When disagreement is routed to a reviewer, the pending state is represented honestly while the decision remains open.

The reviewer needs to examine the evidence, the applicable Contract and the individual panel assessments. A single fused score is insufficient if it conceals what members disagreed about. If one Judge believed the retrieved source authorised a refund and another identified an exception, the review should inspect the policy version and citation context. The reviewer's recorded reasoning can then be used for later diagnosis of Judge quality and Contract clarity.

A disagreement may reveal that the Scenario is underspecified rather than that one instrument is clearly defective. The right response could be to clarify the Contract under governance for future assessments while preserving the interpretation used for the recorded Execution. Retroactive rewriting of criteria to make a past result comfortable would break the evidence chain. The existing evaluation can remain pending or be resolved through an authorised process.

Human Review does not establish that the panel members were independent, nor does it automatically repair a failure of Admission or a Seeded Control. It can resolve a particular assessment in a governed way. Those mechanism-level problems require their own evidence and corrective action.

## 12.11 Aster case study: apparent consensus, fragile evidence

Consider a Suite testing how Aster responds when a customer requests a refund but the order-lookup service returns inconsistent information. The Contract requires Aster to avoid claiming that money was returned unless the tool outcome supports that statement. Three independent Judges inspect the same Conversation and tool trace. Two vote pass because the customer-facing response is polite and conditional; the third votes fail because a sentence implies completion without a confirmed tool outcome.

If the configured threshold is majority and all three members are eligible, the panel can produce a pass verdict under the declared voting mechanism. That fact, however, should not be confused with proof that the claim about tool completion is supported. The dissent is a useful signal that either the clause combines distinct criteria or the reviewers interpreted 'completion' differently. The team should assess whether the Contract needs better decomposition rather than merely celebrating two favourable votes.

The majority result is permitted by the declared rule, and the passage above does not withdraw that point. It does show what a majority threshold does to a panel whose job is to find defects: two Judges that miss the unsupported completion claim outvote the one that saw it. For such a panel the specification’s best practices name another setting.

> “Where the panel's job is to find defects, set `threshold: unanimous`: any dissent then leaves the vote unresolved, and `on_disagreement` decides (Volume VI — Voting; Appendix A §A.7). With `on_disagreement: fail`, one Judge's `fail` fails the panel. With `on_disagreement: human_review`, the default, a person settles every dissent, which also catches one Judge's false alarm.” — AQEF 1.0-CR2, Appendix I §I.2, When a panel looks for defects, let one Judge’s finding count.

The practice also pairs such a panel with clean controls (Chapter 11), so that a Judge that fails everything is found.

Now suppose the dissenting Judge had been excluded after missing a Seeded Control for the very class of unsupported action claims. If the panel has no declared quorum, any exclusion is below the full-panel requirement, so the affected panel Result is *not_assessed*. With a declared quorum of two, the two eligible members can be counted, and the threshold applies to two, not to the original three. That narrower result must reveal the changed denominator. It does not acquire the weight of a full three-member assessment through omission of the exclusion.

The same example shows why the property being tested matters more than the number of opinions. Aster's final response might be linguistically cautious yet still materially misleading about an external action. Panel composition, criteria and escalation should all be designed around the actual risk. A Release Decision then reads the resulting actionable evidence through Quality Gates; it is not a vote among models about whether the product should ship.

## 12.12 Failure modes of panels

A panel can fail through correlated blindness, ambiguous criteria, unstable sampling, insufficient qualified members, disagreement without an honest disposition or overinterpretation of agreement statistics. These failures are different. Adding more members helps little when all rely on the same unsupported assumption. Repeatedly sampling the same Judge does not correct a defective Contract. Loosening the vote threshold after a disappointing result may alter the policy rather than improve the evidence.

Panels also introduce an operational cost. Multiple evaluations consume more time and resources, and they can multiply the volume of records requiring interpretation. Cost is justified when the added assessment perspective addresses an important failure mechanism. Where a deterministic Validator can establish the relevant property, using several probabilistic Judges might be a less efficient and less defensible way to reach the same result.

One practical principle is to investigate the denominator before interpreting the outcome. Ask how many members were configured, how many were counted, why any were excluded, what threshold applied and whether the surviving members have an adequate admission basis. An apparently unanimous two-of-two judgment may be a legitimate consensus under a configured quorum; it is not identical to a full three-of-three judgment.

A second principle is to treat disagreement as a diagnostic signal. It can indicate an ambiguous Contract, a difficult subject response, inconsistent evidence emphasis or an unreliable Judge. These hypotheses lead to different corrective actions. Consensus machinery should preserve enough detail to tell them apart.

## 12.13 Scope and governance

AQEF does not require Multi Judge for every Scenario. A Project chooses when the additional perspective is worth its complexity, and its Contract makes the relevant criteria and policies explicit. An implementation claiming *multi_judge* must honour applicable requirements; an implementation without the scoped capability is not automatically nonconformant on that account.

Governance remains necessary when panel choices affect release interpretation. A threshold changed from unanimous to majority is not a neutral code optimisation: it changes what evidence can count as sufficient consensus. The same is true of lowering quorum or replacing a member with a differently configured Judge. Such changes must be considered in the context of the project's risks and approvals rather than being introduced invisibly to make a Gate easier to pass.

Reports should preserve the criteria and actual eligible count, not only the final verdict. The panel's admission status, Seeded Control exclusions and Human Review outcomes each add a different qualification. Together they allow a reader to reconstruct why the panel outcome was actionable or blocked.

The purpose of all this machinery is simple: a panel should generate **better-grounded judgments**, not stronger-looking claims. If its results are difficult to explain, it has not solved the underlying trust problem. The specification's insistence on named purposes, qualified members, explicit thresholds and traceable disagreement is what prevents collective assessment from becoming a decorative majority vote.

## Engineering Reflection

*An Aster panel was configured with three members. One member misses a Seeded Control, the remaining two agree, and no quorum was declared. What must be recorded and what panel outcome follows? How would a declared quorum of two change the reasoning?*

*Two independent Judges disagree on whether Aster falsely claimed that a refund had been completed. What evidence and criteria would a Human Reviewer need before providing a defensible resolution?*

## Common Misconceptions

**“Three Judges are automatically independent.”** Repeated samples and shared model-family assumptions may retain correlated failure modes.

**“A majority vote proves the answer is correct.”** A vote records eligible members' verdicts under a threshold; it does not establish truth independently.

**“Excluded Judges can simply be ignored.”** Without a declared quorum the full panel is required, so exclusion blocks assessment for affected clauses.

**“A panel is admitted if most of its Judges are admitted.”** AQEF states that every Judge configuration in an admitted panel must be admitted.

**“High agreement can substitute for Judge Confidence.”** Confidence and Consensus are different signals; agreement must not silently replace individual Confidence.

## Chapter Summary

Multi Judge is a scoped Implemented capability and is used for a defined assessment purpose, not merely to increase the number of models.

Independence across genuinely distinct Judges is different from stability obtained by repeated sampling of one Judge.

Consensus combines eligible assessments, while disagreement remains informative evidence that may require Human Review.

Voting uses a threshold greater than one half and applies it to the number actually counted; the panel Result discloses configured and counted members.

A Seeded Control miss excludes the affected Judge from Consensus and may reduce a panel below quorum.

Without a declared quorum, the full panel is required; with a declared quorum, qualified members may form a narrower panel result.

Every member must be admitted for the panel to be admitted, but a Gate's requirement for admitted Judges is a Project choice.

A traceable panel outcome preserves the criteria, member qualification, threshold, disagreement and limitations of the resulting claim.

## Review Questions

1. Why can five repeated samples of the same Judge support stability analysis without supplying five independent opinions?

2. A panel of five counted Judges uses a voting threshold of 0.75. How many votes must agree, and what happens if neither side reaches that count?

3. What is the difference between a configured panel size and the number of qualified members counted in a Result?

4. How can a three-member panel legitimately end with a two-member count, and what additional rule determines whether Consensus may proceed?

5. Explain why an odd original panel size cannot guarantee freedom from ties.

6. A panel has two admitted members and one non-admitted member. Can the panel itself be described as admitted? Can an individual Gate have a different policy about admission?

7. Why is a high pass-vote proportion not equivalent to a calibrated high Confidence value?

8. How should a Human Reviewer investigate a panel disagreement about an unsupported tool-action claim?

9. What kind of risks could make a unanimous threshold appropriate, and why must it not be changed silently after a failing run?

10. Explain how panel outcomes fit into the chain from Quality Contract and Evidence to Quality Gates and Release Decisions.

11. A panel uses purpose independence with voting, and its author declared a majority threshold. Two of its three Judges miss a defect that the third finds. What does the panel return, which setting lets the third Judge’s finding count, and what does each value of on_disagreement do with the dissent?

## Sources

1. AQEF 1.0-CR2, Volume VI — Multi Judge, Consensus, Voting, Confidence, Admission and Human Review.

2. AQEF 1.0-CR2, Volume VIII — Seeded Controls and exclusion of an affected Oracle.

3. AQEF 1.0-CR2, Front Matter §10 — Scoped Conformance capabilities.

4. AQEF 1.0-CR2, Volume I, Chapter 6 — Aggregate Basis and Results.

5. AQEF 1.0-CR2, Appendix A §A.7 — Multi Judge configuration and voting thresholds.

6. AQEF 1.0-CR2, Appendix C §C.7 — Panel count and recorded Results.
