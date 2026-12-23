# Chapter 9 — Validators, Judges, and Human Review

Maturity: Core + Implemented (human_review), as applicable · AQEF 1.0-CR2 · Textbook First Edition 1.2

## Learning Objectives

After completing this chapter, readers should be able to:

1. Distinguish a Validator, a Judge and a Human Reviewer by the nature of the Oracle and its evidence.

2. Explain Validation before Evaluation and why an unavailable Validator is not a failed subject.

3. Interpret verdict, Confidence, inconclusive, and awaiting-review states without collapsing them.

4. Describe how an effective Result can change without erasing the historical assessment record.

5. Select appropriate Oracle roles for Aster Support AI's structural, semantic and policy-sensitive risks.

## 9.1 The assessment instrument is part of the system of evidence

![](figures/fig-22.png){490}

*Figure 9.1 — The assessment boundary*

A completed interaction is not yet a quality verdict. The Conversation and its Artifacts describe what Aster Support AI said, which passages its retriever supplied, and which tools it attempted to use. Assessment begins only when a defined Oracle reads that Evidence against a Quality Contract. This distinction is crucial because the Oracle can itself be wrong, unavailable, or inappropriate for a particular property. A well-preserved response is a valuable observation even if its assessment has not yet been completed.

The central architectural division is between deterministic Validators, probabilistic Judges, and Human Reviewers. They are not three interchangeable ways to give an answer a score. Each produces a different kind of claim and requires different treatment of Confidence. A structural check can determine whether a tool argument conforms to its declared shape. A semantic assessment may judge whether a policy explanation is faithful to the retrieved text. A person may resolve a genuinely contested interpretation. The design problem is selecting the right kind of evidence-producing instrument for each clause.

The division does not assign virtue to machines or humans. A deterministic instrument is reproducible but may be configured to check the wrong property. A probabilistic instrument may assess sophisticated meanings but can disagree with a competent reference reviewer. A human can examine context carefully while also being inconsistent or biased. Trust does not come from choosing a universally superior Oracle. It comes from making the mechanism, criteria, limits and record inspectable.

Aster's return-policy explanation illustrates the stakes. If a response lacks a mandatory field, a Validator should make that structural determination. If it contains every field yet invents a refund exception, the correct shape tells us almost nothing about semantic correctness. A Judge or Human Reviewer must read the substantive claim against the governing policy evidence. The two checks can produce different conclusions without contradiction, because they answer different Contract clauses.

## 9.2 What makes a Validator deterministic

A Validator is an Oracle whose check is rule-based and deterministic. AQEF binds the check to target Evidence and to one or more Quality Contract clauses. For the same Evidence and its own versioned configuration, a Validator must reach the same Result. In Volume V the requirement is expressed in terms of a pure function: a Validator cannot obtain different answers merely because the current time changed, another service returned different data, or randomness entered the check.

> “A Validator's Result MUST depend only on its target evidence” — AQEF 1.0-CR2, Volume V, Validator Architecture.

A latency Validator demonstrates the subtlety. Latency itself is measured during Execution and recorded as an Artifact. Later Validation reads that recorded measurement against a threshold. The Validator must not substitute the time it takes to execute the validation check. Otherwise an identical archived Execution could pass on one day and fail on another because the assessment infrastructure was busy. Separating measurement from assessment protects reproducibility.

Determinism is a property of the instrument's check, not of the subject's output. Aster may generate different replies in two genuine Executions. The Validator can return different Results for those different pieces of Evidence without violating purity. What it may not do is vary its verdict for the same recorded Evidence and unchanged check configuration. This is why the phrase deterministic Validator is compatible with a probabilistic AI subject.

Validators are appropriate where correctness can be stated as an unambiguous rule: required structure, schema conformance, tool selection and argument format, forbidden strings or patterns, step ordering, and recorded cost or latency thresholds. Determinism does not imply that the chosen rule captures the entire business requirement. A Validator confirming that a refund action has the right argument fields cannot establish that the customer was entitled to that action.

## 9.3 Validation before Evaluation, and what short-circuiting means

AQEF gives Validation a defined place in the Execution-to-Result pipeline. Validators run before Judges for the same Execution. The rationale combines efficiency and evidentiary clarity. There is little reason to spend resources asking a probabilistic Judge whether a malformed payload communicates a policy correctly if the payload already violates a mandatory structural Constraint. More importantly, a favorable semantic opinion should not blur a hard deterministic failure that prevents downstream use.

> “Validators MUST run before Judges for a given Execution.” — AQEF 1.0-CR2, Volume I, Chapter 3, Validation before Evaluation.

This principle is not an arbitrary convention. It preserves the difference between what can be established mechanically and what requires interpretation. In Aster, imagine a tool-call argument containing a field with the wrong type. An elegant customer-facing explanation does not compensate for the invalid action request. Validation identifies the failing clause and the pipeline records the corresponding outcome before any Judge has an opportunity to make that defect appear less important.

Inside the Validator Engine, cheapest-first ordering is a SHOULD, not an unconditional MUST. A schema check may precede a more expensive structural analysis, but the implementation can have a deliberate reason to order its deterministic checks differently. The normative requirement is that the Validator stage precede the Judge stage. Conflating those two levels is a common source of invented conformance rules.

A failed Validation can short-circuit later Evaluation. Yet the meaning of the short-circuit depends on *why* Validation stopped. If a Validator completed and returned fail, the product Evidence violated the checked Constraint. If a Validator could not run, or lacked indispensable Evidence, no such verdict exists. Both can prevent the next stage, but only one constitutes a demonstrated product failure. A trustworthy report keeps the distinction visible.

A short-circuit skips only the Judges. Every Validator of the Contract still runs, so one failing rule does not hide another. Each clause a Judge would have assessed is then recorded as *not_assessed*, with the reason that it was short-circuited, and is counted among the Results that were not actionable. It must not vanish, because the omission can matter. Suppose a latency rule that only an advisory Gate reads fails, and the faithfulness of the answer is therefore never judged. No blocking Gate answers for the failure that caused the skip, so the unchecked clause itself blocks the Gate that reads it. A skipped Safety clause always does.

## 9.4 Composition is not aggregate quality scoring

Several Validators may contribute to the assessment of one clause or Execution. Their results can be composed through AND, OR, or a hard-veto condition as permitted by the Contract. A clause requiring both correct argument structure and a valid tool name may use conjunction. Another may accept any one of several approved formats. A safety-critical condition may veto the clause regardless of what other checks passed.

This composition concerns deterministic assessments within a particular Execution. It is not the same operation as the later Aggregation Model, which combines Results across Executions and quality dimensions for Quality Gates. Aster could have several Validators composing one structural verdict while a release Gate separately considers hundreds of scenario results. Collapsing the two operations produces misleading claims about what a number represents.

The boundary also matters for human review. Human judgment is not a replacement for an explicit hard-veto Validator when the Contract demands an unconditional rule. Nor should a rigid Validator be used to pretend a contextual semantic criterion has become deterministic. Contracts over Assertions means the Project specifies which concern each instrument addresses; it does not mean every concern can be made a boolean string comparison.

Engineers reviewing a composition policy should ask whether the logical combination matches the original intent. An OR across two Validators may be appropriate when either of two approved representations is acceptable. It is not appropriate simply because an AND caused failures in a release candidate. The decision about acceptable behaviour belongs in the Contract and its governance process, not in a hidden attempt to obtain a favorable outcome.

## 9.5 Unavailable is not failed

The most consequential distinction in the Validator lifecycle may be the difference between a failed check and a check that never completed. A Validator can crash, time out, or discover that necessary Evidence was not captured. In these cases the Oracle is unavailable for that assessment. AQEF records the condition rather than manufacturing a fail verdict against the AI subject.

> “A Validator that cannot complete it ... has reached no verdict: its Result is oracle_unavailable ... never fail” — AQEF 1.0-CR2, Volume V, Validator SDK.

Consider a completed Aster interaction for which the required retrieval trace was not saved. A structural check that needs the trace cannot know whether Aster selected the proper document. Calling the subject wrong would assert a fact that no instrument established. Calling it correct would be equally unjustified. The appropriate engineering response is to preserve the captured Evidence, identify the missing assessment basis and show that the Result cannot support a passing Gate.

The same principle applies to infrastructure outages. A Validator service may be unreachable while the stored Conversation remains intact. Retrying the same Oracle later against the original Evidence can resolve an unavailable outcome, subject to AQEF's Result Resolution rules. That is different from rerunning a genuinely failed check repeatedly until it happens to pass. The first resolves absence of a verdict; the second risks discarding an unfavorable observation.

Unavailability is not harmless. It can block release because a required Constraint has not been demonstrated. Nevertheless, blocking a release for missing evidence differs from reporting a product defect. Those distinctions support correct escalation: restore the instrument or evidence capture for one case, investigate subject behaviour for another. Accurate language prevents both false blame and unjustified reassurance.

## 9.6 What a Judge assesses

A Judge is a probabilistic Oracle for properties whose assessment requires meaning or contextual interpretation. Typical concerns include factual accuracy, faithfulness to retrieved passages, relevance, reasoning quality, tone and other Contract-defined Expectations. A Judge reads Conversation or Artifacts against explicit criteria; its result is not merely a free-form opinion that happens to sound plausible.

The key difference from a Validator is that a Judge's verdict is uncertain even when its input is fixed. Sampling choices, model limitations, ambiguity in the criterion and correlated weaknesses can influence the assessment. AQEF therefore requires the Judge's Result to carry Confidence separately from its verdict. A Judge can report a fail verdict with low Confidence or a pass verdict with high Confidence. Neither combination directly expresses truth.

> “A Judge's Result MUST carry a Confidence value” — AQEF 1.0-CR2, Volume VI, Judge Architecture.

For Aster, a Judge might compare the customer's refund question, retrieved policy excerpt and final explanation. Its task is to determine whether the explanation makes claims supported by the cited evidence. An unsupported assertion is potentially a semantic defect even when the answer is grammatically impeccable. Yet the Judge may misunderstand an exception or overlook a qualification. The Result must preserve both its verdict and uncertainty so that later consumers do not read a probabilistic assessment as a deterministic fact.

AQEF also requires the Judge's criteria to be explicit and inspectable. A hidden instruction that silently changes the meaning of “faithful” between releases would undermine reproducibility of interpretation. A Quality Contract should express the intended property, and the Judge configuration should make its implementation of that criterion reviewable. The aim is not to eliminate all interpretive judgment, but to expose the basis on which judgment was made.

The Contract, not the Judge, is where the standard lives. The specification’s best practices add a caution on exactly this point. A Judge that is told that what counts as a defect is its own call has been given no standard: it applies the habits of its model, and two Judges reading the same Evidence can then reach very different verdicts. Suppose Aster’s Contract asks a Judge only to flag anything problematic in a refund explanation. Two Judges may disagree sharply, each consistent with its own idea of the word. A criterion that names the property, for example that the explanation makes no claim of a completed refund which the recorded tool outcome does not support, gives both the same thing to measure.

> “A Judge told that what counts as a defect is its own call applies its model's habits, and two Judges given the same Evidence can then differ widely. The criteria belong to the Contract (Volume VII): what the property is, what fails it, and against what it is measured.” — AQEF 1.0-CR2, Appendix I §I.2, Do not leave the standard to the Judge.

Independence from the subject (§9.8) and Admission (Chapter 10) each answer a different question, and the specification says that both are needed. A Judge from a different model family may be independent without being rigorous.

## 9.7 Confidence is not an accuracy statistic

Confidence describes an Oracle's stated certainty about a single Result. It is not the same as the observed correctness of that Oracle across a labeled reference set, and it is not a statistical confidence interval for an aggregate pass rate. This distinction may seem pedantic until a report presents a large number beside a green badge. Readers often interpret a high numeric value as proof that the answer is correct. AQEF deliberately prevents that interpretation.

A Judge might be confidently wrong about Aster's refund policy. It might also be correctly uncertain about a genuinely ambiguous exception. The second response may be a healthier assessment than the first, even if its numerical Confidence is lower. Evaluating a Judge's reliability therefore requires external evidence about agreement with trustworthy references, not faith in its own self-description.

A Validator has no numeric Confidence value. That does not mean the field can simply disappear. Its Result must explicitly declare that Confidence is inapplicable. A Human Reviewer's Result may have Confidence where it is captured; otherwise it also declares inapplicability. These are distinct cases. “Not measured,” “not applicable,” and “very low” should not be merged into one empty cell in reporting.

> “Every Result MUST be explicit about whether Confidence applies to it” — AQEF 1.0-CR2, Volume I, Chapter 3, Everything has Confidence.

There is an analogous requirement for a Judge score that combines multiple assertions. If a policy-faithfulness score averages several separately checkable statements, that reduction must be disclosed. One highly consequential unsupported claim should not vanish inside an apparently impressive mean. The reader needs to know both the unit of assessment and the basis of any combination.

## 9.8 Independence and the possibility of correlated failure

A Judge drawn from the same model family and prompted in nearly the same way as Aster may share its blind spots. If Aster repeatedly misinterprets a rare policy exception, a similarly constructed Judge could approve the same misinterpretation. Agreement between subject and assessor is then not independent evidence. AQEF's Independent Oracles principle prohibits using the same system, weights or decision process as the subject for its Oracle and strongly discourages avoidable shared failure modes.

Independence is not guaranteed merely by changing a model name. Different prompts can lead to different assessments without eliminating shared assumptions; different providers can still use similar evidence or reasoning patterns. The engineering question is what sources of correlated failure are plausible and what reference process could detect them. Independence must be defended with architectural and procedural reasons, not treated as a sticker applied to a component.

For Aster, an independent reviewer might use the authoritative policy passage directly rather than a summary previously generated by the subject. The Judge would receive the original Conversation and captured retrieval Artifacts, not an explanation written by the assistant about why its answer was correct. That arrangement does not eliminate the Judge's fallibility, but it reduces the risk that the only available source of truth is the subject's own self-report.

Multiple Judges are a scoped capability addressed in detail in Chapter 12. Their presence alone does not make an assessment independent: repeated samples from one Judge can improve stability without addressing common blind spots. For now, the essential lesson is that Oracle architecture determines evidentiary value. A plausible assessment from a correlated instrument may deserve less weight than a carefully reviewed disagreement.

## 9.9 Human Review is an Oracle, not a ceremonial approval

A Human Reviewer is a defined Oracle role rather than an informal instruction to have someone look at the result. Human Review can be required by the Quality Contract, triggered by a low-Confidence judgment, or used when Judges disagree. It may also provide reference labels for evaluation of Judge reliability. The capability has its own applicable requirements when claimed; it is not equivalent to routine management sign-off.

Human judgment has particular value where an outcome depends on policy context, value conflicts or incomplete semantic certainty. An experienced reviewer can inspect Aster's retrieved policy passages, customer intent and tool trace together. But that judgment still needs defined criteria and a preserved record. A review that merely says “looks good” without showing which clause was assessed is difficult to trace to a Release Decision.

The Human Reviewer's Result and the original Judge Result should remain distinguishable. A later reviewer outcome does not erase the historical fact that an automated assessment was uncertain or wrong. AQEF's result model supports effective resolution while preserving recorded history. This is essential both for decision accountability and for investigating whether the Judge has begun to drift over time.

A human reviewer should not be assumed infallible. Reviewers can disagree, interpret a policy differently, or misread evidence. The responsible design uses governance, traceability and appropriately selected reference cases to manage these limitations. Human Review is valuable because it supplies another accountable assessment channel, not because people automatically confer certainty on every disputed result.

## 9.10 The three assessment outcomes that cannot be collapsed

![](figures/fig-23.png){490}

*Figure 9.2 — A verdict is not instrument status*

In ordinary conversation, a tester may say a case “did not pass” for several reasons. AQEF needs a finer vocabulary. A real fail verdict means that an Oracle completed its check and judged the relevant clause unsatisfied. *oracle_unavailable* means the Oracle could not complete its assessment. An *inconclusive* assessment means the applicable probabilistic judgment did not establish a sufficiently clear verdict. A case awaiting Human Review is not yet a human pass or fail.

These differences matter to downstream Quality Gates. A release may be blocked because a hard Constraint failed, because an assessment basis is missing, or because review has not completed. Treating all three as product failures distorts defect statistics and sends engineers to the wrong problem. Treating them all as passes is worse: it hides the absence of credible evidence.

The same distinction changes what should happen next. A product defect invites diagnosis and correction of the subject. An unavailable Oracle may require restoring an assessment service or collecting the missing Artifact where the rules permit. Inconclusiveness can require additional or independent evaluation; a pending review requires an authorised person to examine and record a judgment. An honest reporting system preserves the original reason for the blocked conclusion.

For Aster, a refund answer may be unsafe because it actually authorises an ineligible return. Or the missing boundary trace may leave the relevant Oracle unable to assess the claim, depending on the Contract and Evidence it requires; the mere absence of a trace does not by itself dictate a Result disposition. Or the relevant policy exception may be disputed and referred to a person. The release decision can be cautious in all three situations without pretending they are the same event.

## 9.11 Result resolution and append-only history

![](figures/fig-24.png){490}

*Figure 9.3 — Preservation through resolution*

Result Resolution answers a difficult question: how can a later, more authoritative assessment affect the decision without changing what was previously recorded? AQEF distinguishes the recorded Result from the effective Result used by later decision mechanisms. A Human Reviewer may resolve a Judge outcome; an unavailable Oracle may later evaluate preserved Evidence after service has been restored. The new record can change which assessment is actionable while the earlier record remains available for audit.

The special `awaiting_review` lifecycle needs care: completion of a pending Human Review may be recorded in place under the specification’s explicit exception. That does not create permission to overwrite other recorded Results. Subsequent resolution of an already recorded assessment otherwise preserves the earlier record and makes a later Result effective through the defined resolution relationship.

The distinction preserves the chronology of knowledge. Suppose a Judge assessed Aster's explanation as passing with low Confidence. A Human Reviewer later finds a policy exception that the Judge overlooked. If the system simply overwrote the Judge's original verdict, investigators would lose the evidence that the automated instrument had made a mistake. With an append-only chain, the release-level decision can use the effective later assessment while retaining the history needed for Oracle quality analysis.

Resolution must not become a synonym for shopping for favorable opinions. AQEF constrains when re-assessment of the same Evidence can legitimately resolve an earlier Result. In particular, repeatedly asking a functioning Oracle until it returns a desired value is not a valid way to erase a failure. The difference is between addressing a known basis for resolution and changing a recorded judgment merely because it was inconvenient.

Traceability requires that the chain from the current effective Result back to its earlier assessments be reconstructable. A reviewer should be able to tell whether a change resulted from new human judgment, requalification after a Seeded Control or completion of a previously unavailable check. Decisions should be tied to what was known at their own recorded time, not silently retrofitted with later information.

## 9.12 Admission, control evidence and the next chapters

A Judge's presence in an assessment pipeline is not sufficient evidence that it should be trusted in a consequential Gate. AQEF's Admission mechanism compares its performance with human-labeled reference material under the documented criteria. That process is covered in depth in Chapter 10, alongside calibration and Judge Drift. The important point here is conceptual: claimed certainty and observed reliability are different evidence sources.

Seeded Controls, the scoped capability addressed in Chapter 11, provide another form of evidence about the instrument. A defect control tests whether an Oracle recognises a planted failure of a known class; a clean control tests whether it produces false alarms on evidence known to be clean. A missed control can invalidate otherwise plausible results for the affected class. That does not mean the subject failed; it means the assessment instrument has not demonstrated qualification for that scope.

The same reason explains why Multi Judge, discussed in Chapter 12, requires careful attention to purpose. Several independent Judges can reveal disagreement; several repeated samples of the same Judge can quantify its instability. Neither arrangement eliminates the need to preserve the basis of the final assessment or to route unresolved cases to a Human Reviewer where the Contract requires it.

A further practical difficulty arises when one Conversation triggers multiple clauses assessed by different Oracles. A reader of the final release report may see one subject interaction represented by several Results. That is not redundant measurement: one Result may address structural validity, another policy faithfulness, and another whether the system made a prohibited claim. Engineers should resist summarising these heterogeneous findings as though they were repeated votes on one identical question. The Quality Contract defines the distinct properties, and the decision layer must retain the connection between each verdict and its originating clause. This prevents an easily counted structural pass from dominating an analytically difficult semantic failure solely because more simple checks happened to be configured. It also clarifies the purpose of additional Human Review. The reviewer should answer a specific unresolved question against the recorded Evidence, not issue a general thumbs-up that obscures which property was actually disputed. Aster could be structurally correct, semantically unfaithful and operationally within latency limits in the same Execution. Such a combination is not inconsistent; it is the reason AQEF has separate quality dimensions and explicit Oracle roles. The release decision must reflect how the Project designated the importance of each clause and Gate, rather than making the most convenient single verdict stand for the entire interaction.

The architecture introduced in this chapter is therefore not a competition between deterministic automation, AI judging and people. Each method has a defined role, characteristic failure modes and rules for representing the strength of its evidence. The practical goal is to allow the release decision to distinguish demonstrated failure, assessment uncertainty and an unavailable instrument—without concealing any of them behind a single green or red symbol.

## 9.13 Choosing an Oracle by the failure one needs to see

Oracle selection should begin with the failure mode rather than the available technology. A Project may possess a powerful language model that can assign scores to almost any conversation, but technical flexibility does not establish suitability. The right first question is what evidence would discriminate acceptable from unacceptable behaviour under the Contract. If a breach can be expressed as an invariant over the recorded data, the deterministic Validator is normally the clearer instrument. If the property concerns meaning relative to a source, a Judge or Human Reviewer may be appropriate. The distinction makes the resulting claim easier to audit.

Aster's agent provides an instructive boundary. An action request may name an approved tool and supply structurally valid arguments. Those mechanical properties are naturally Validator concerns. Whether the tool should have been called for this customer's situation depends on policy interpretation, context and the actual authority of the customer. A complete test design may therefore require a Constraint and an Expectation examining different sides of one action. A single coarse pass flag would hide that distinction.

Some failures are especially easy to misclassify. A model may produce grammatically well-formed policy language that contradicts the retrieved document. A schema Validator will correctly pass the response's format, but that result has no bearing on faithfulness. Conversely, a semantic Judge might approve a helpful explanation in a response object whose schema is invalid. The Judge has not necessarily performed its own task badly; the pipeline must simply preserve the earlier structural failure rather than treating the semantic success as compensation.

The engineer should document how each clause maps to its Oracle and which Artifacts are necessary. Where a Judge requires a passage that was never captured, asking it to improvise a judgment based on the final answer changes the property being tested. Where a Validator cannot inspect a path because the Evidence lacks the target, claiming that an absence of a prohibited string is a pass may turn missing data into false reassurance. The proper choice is to make the limitation explicit and preserve a defensible assessment boundary.

In a design review, teams can use a simple sequence of questions without turning it into a new AQEF checklist: Is the criterion mechanically decidable from fixed Evidence? What portion of that Evidence was captured? Does the Oracle's configuration remain stable? Can a reviewer inspect the decision rule? What happens when the instrument cannot finish? These questions do not create new normative obligations; they help find gaps before a polished report obscures them.

## 9.14 Separating three kinds of uncertainty

Uncertainty about the subject, uncertainty about the assessment instrument and uncertainty about the evidence base are not one problem. The subject may vary across Executions under identical inputs. The Judge may disagree with a reference about one completed Execution. The evidence base may be too narrow to support a release claim about the product's broader behaviour. A good report allows a reader to identify which uncertainty is present and whether the proposed next action addresses it.

Subject variability belongs to the phenomenon being tested. Repeated Executions can provide information about Reliability, but they do not automatically extend Scenario breadth. If Aster passes one refund Scenario on nine executions and fails it on the tenth, the observed inconsistency should be preserved rather than explained away as inconvenient randomness. The same distribution cannot establish behaviour on an untested policy exception elsewhere in the product.

Oracle uncertainty belongs to the measurement process. A Judge's Confidence qualifies the assessment it produced; independent references, Admission and relevant controls help examine whether that assessment deserves trust. A low Confidence Result may be an honest indication that a policy phrase admits competing interpretations. Asking the Judge for the same assessment repeatedly until one high Confidence pass appears does not resolve the ambiguity responsibly.

Evidence-basis uncertainty concerns what was sampled and retained. An aggregate derived from many Results can still rest on one repeated Scenario. A missing retrieval Artifact may prevent a conclusion about groundedness even when the final response sounds accurate. This is why AQEF's Aggregate Basis reports actionable and non-actionable Results together with distinct Scenarios and Executions. The basis answers a question separate from the single Result's Confidence.

The corresponding remediation must also be specific. To investigate subject variability, run appropriately designed repeated cases while preserving each genuine Execution. To strengthen instrument trust, use qualification evidence and review disagreement. To improve the basis, broaden risk-relevant Scenarios or repair Evidence capture. Sending more prompts to a Judge is not a substitute for adding an unrepresented risk. Adding test data does not repair an Oracle that confidently misreads a policy. The accuracy of the diagnostic category determines whether the engineering response can help.

## 9.15 Human Review as a governed transfer of responsibility

When a Human Reviewer becomes the Oracle, the question is not merely who presses an approval button. The workflow must preserve what is being reviewed, which Quality Contract criterion applies, what the earlier automated assessment claimed, and what the human determined. Without those elements the project may possess a managerial sign-off, but it lacks a traceable assessment that explains how a specific Result became effective for a Gate.

In Aster's return-eligibility dispute, a reviewer should be able to inspect the original customer request, the retrieved policy excerpt, the agent's final answer and relevant action trace. The reviewer is then asked about the defined clause rather than invited to give a general impression of the interaction. If the policy is ambiguous, the reviewer may need a business-policy owner to clarify its meaning; that escalation is not the same as declaring the AI product correct or incorrect from intuition.

AQEF separates Human Review as an Oracle from governance approvals for Baselines, Gate overrides and Release Decisions. The roles can involve people, but they answer different questions. A person who reviews a semantic claim has not automatically authorised release. A person who approves a release does not automatically supply reference truth for every disputed Judge Result. Both decisions should preserve their own evidence and authorisation chain.

The time dimension is especially important. Suppose an automated Result blocked a Gate while review was pending. The reviewer later records a verdict that resolves the question. A report generated before the review should remain a faithful record of its earlier state. A report generated afterward may legitimately reflect the effective updated Result. Overwriting the historical Gate or Result would make it impossible to reconstruct what was known at the moment of each decision.

Human Review itself can introduce disagreement. Two competent reviewers may interpret an ambiguous policy differently, revealing a defect in the project's specification of acceptable behaviour rather than a defect in Aster. The right response may be clarification of the Quality Contract or policy source under governance, not forcing an artificial majority vote. A sound assessment model exposes this possibility, instead of promising that a human reviewer ends all uncertainty.

## 9.16 When measurement failure becomes a governance concern

A quality team is often tempted to treat infrastructure and Oracle problems as local technical incidents, separate from release governance. In practice they can materially change the evidence on which a release decision rests. If a Judge is unavailable for a critical policy dimension, a Gate lacks the assessment intended to support it. If a Validator checks the wrong target because of a configuration mistake, its apparently deterministic pass can be irrelevant to the intended Constraint. Both defects concern the measurement process, but both can weaken a release decision.

The appropriate governance response depends on the record, not on the team's desire for a green dashboard. An unavailable Oracle calls for an honest non-actionable outcome and restoration or reassessment where permitted. An incorrectly specified Contract requires an authorised change and an explanation of its effect on previous assessments. A deliberate Gate override is a distinct action and cannot be disguised as correcting a faulty Judge. These distinctions protect the credibility of historical evidence.

Consider an Aster release for which the only Judge assessing refund-policy faithfulness has failed a Seeded Control for the relevant defect class, invalidating its affected Results, or has not been admitted where the blocking Gate requires admitted Judges. Passing structural Validators do not fill that hole. If the Project's blocking Gate requires semantic evidence, the release cannot properly claim that the requirement has been demonstrated simply because a different dimension still reports green. The engineering question is which required clause lacks a qualified assessment and what corrective evidence could legitimately restore it.

The converse matters too. Aster might genuinely fail a high-impact policy criterion while an engineer blames the Judge. Challenging an assessment is legitimate when there is counterevidence, but unsupported suspicion does not erase the recorded result. The team should examine the relevant source passage, Judge criteria, available human references and specific failure mode. The outcome may be a subject fix, a Judge fix, or clarification of an ambiguous Contract. The investigation should make its conclusion traceable.

This chapter has therefore examined Oracles as engineering instruments rather than magical authorities. The division between deterministic and probabilistic assessment gives each type a proper domain. Availability states prevent missing assessment from masquerading as product failure. Confidence, independence and Human Review make the strength of semantic evidence explicit. Governance ensures that later corrections can affect decisions without rewriting what earlier instruments actually said.

## Engineering Reflection

Aster completes a refund-related Conversation, but the Judge service is unavailable. Which evidence remains usable, and which additional evidence is required before a release-level interpretation can be made? Explain why merely marking the Scenario as failed would be misleading.

A Human Reviewer reverses a low-Confidence automated pass. What should remain visible about the original assessment, and what should the downstream Gate consume?

## Common Misconceptions

**1. A deterministic Validator proves that the complete answer is correct.** It proves only the deterministic property it actually checked.

**2. A Judge's high Confidence proves correctness.** Confidence is the Judge's uncertainty statement, not independent evidence of its observed accuracy.

**3. If an Oracle crashes, the AI system failed.** An unavailable Oracle reached no product verdict and must be represented as such.

**4. Human Review may replace the original automated result in history.** The effective assessment may change, but the earlier record remains traceable.

**5. Running several Judges always ensures independence.** Repeated samples of the same instrument may improve stability without reducing correlated blind spots.

## Chapter Summary

An Oracle evaluates recorded Evidence under a Quality Contract; a completed Conversation alone is not a verdict.

Validators are deterministic, pure checks, and their Results explicitly mark Confidence as inapplicable.

Validators run before Judges; a failed or unavailable Validation can prevent later Evaluation for different reasons.

Judges make probabilistic assessments and carry Confidence separately from verdicts.

Independent Oracles reduce the risk of correlated failure, but independence and reliability require evidence.

Human Review is an accountable Oracle mechanism, not an informal approval ritual.

Unavailable, inconclusive and awaiting-review states are not synonyms for a product defect.

Result Resolution can change what is actionable while preserving recorded history.

## Review Questions

1. Aster's response satisfies a schema check but invents a refund exception. Why are those findings compatible, and which Oracle is relevant to each?

2. Why is a recorded latency Artifact preferable to a Validator measuring wall-clock time during its own assessment?

3. Distinguish Validator-stage ordering from cheapest-first ordering within the Validator Engine. Which has MUST force and which has SHOULD force?

4. When does oracle_unavailable give less information about Aster than a failing Validator Result, even if both stop Evaluation?

5. A Judge reports pass with Confidence 0.97. What can and cannot be inferred from that number alone?

6. How might a same-family Judge incorrectly agree with Aster, and which evidence could help expose that problem?

7. What is lost if the implementation overwrites an automated verdict after Human Review?

8. Explain why a low-Confidence judgment, an unavailable instrument and a known product failure might all block release for different reasons.

9. How can a clause with several deterministic Validators use AND, OR or hard veto without becoming release-level Aggregation?

10. A team retries a Judge repeatedly after a genuine failure. Why is this different from resolving an unavailable Oracle against the same stored Evidence?

## Sources

1. AQEF 1.0-CR2, Front Matter §8 (Terminology) and §10 (Conformance).

2. AQEF 1.0-CR2, Volume I Chapters 3 and 6 (Fundamental Principles; Results and Resolution).

3. AQEF 1.0-CR2, Volume II (Domain Model).

4. AQEF 1.0-CR2, Volume V (Validator Engine: Architecture, Pipeline and SDK).

5. AQEF 1.0-CR2, Volume VI (Judge Engine, Human Review, Confidence and Admission).

6. AQEF 1.0-CR2, Volume VII (Quality Contract clauses and Policies).

7. AQEF 1.0-CR2, Appendix C §C.7 (Result states and recorded dispositions).

8. AQEF Measurement Guide 1.6, Part 7 — Judge prompt examples; §2.8–§2.9 — when to give a Judge a reference, and when a script does better.
