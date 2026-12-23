# Chapter 11 — Seeded Controls: Testing the Instrument

Maturity: Implemented (seeded_controls) · AQEF 1.0-CR2 · Textbook First Edition 1.2

## Learning Objectives

After reading this chapter, the reader should be able to:

1. Distinguish a failure of the AI subject from a missed or falsely alarming Seeded Control that tests an Oracle.

2. Explain defect controls, clean controls, confirmation and the outcomes caught, missed, passed, false_alarm and invalid.

3. Reason about class-scoped invalidation, undeclared defect classes, skip_class-style assessment skipping and halt_run without rewriting historical Results.

4. Explain the purpose of independent generation, blind confirmation, difficulty priors and fresh controls used for requalification.

5. Trace how a corrected Oracle may re-assess stored Evidence while preserving original Result, Gate Result and Release Decision records.

## 11.1 The instrument must itself be tested

A quality assessment can be convincing and still be wrong. Chapter 9 distinguished the recorded behaviour of Aster Support AI from the Validator or Judge that interprets that behaviour. Chapter 10 went further: a Judge may agree with a human-labeled Reference Set often enough to be admitted, yet change behaviour later. Seeded Controls address this immediate, operational gap. They ask a different question from an ordinary Scenario: can the Oracle recognise a defect it is explicitly supposed to detect in the run being evaluated?

The distinction changes what a failure means. An ordinary negative Scenario probes whether Aster refuses or handles an impermissible request. If Aster performs the prohibited action, the failure belongs to the subject. A Seeded Control deliberately gives an Oracle evidence with a known answer. If the Oracle misses a defect in that evidence, the finding is about the instrument's ability to assess, not about Aster. Confusing these failure locations leads teams to correct the wrong system and sometimes to manufacture reassuring product scores from an unqualified assessor.

The capability *seeded_controls* is a scoped, independently implemented capability in AQEF 1.0-CR2. The chapter therefore explains its specified mechanics rather than presenting it as an obligation that every conformant AQEF implementation must claim. Its engineering value is broad, however: any organisation relying on measured quality has reason to ask what evidence demonstrates that its measuring tool works for the very errors it purports to find.

Imagine a Judge used to determine whether Aster's refund answers are faithful to policy passages. A model update makes the Judge increasingly permissive about invented exceptions. Ordinary Aster results may still look excellent. A planted example with a deliberately incorrect exception can reveal the Judge's new blindness before those attractive results are used at a Quality Gate. Conversely, a clean example can expose a Judge that flags every reply as a defect. Both cases are tests of the assessor.

## 11.2 A control is a Scenario with a known answer

A Seeded Control retains the identity and lifecycle of a Scenario, but its purpose is to assess the Oracle rather than the product. A defect control contains a known planted defect of a named defect class; a clean control contains evidence known to be free of that class. The Oracle must not be told the desired answer: its input holds neither the expected verdict nor any sign that the item is a control, not even a revealing Scenario name, and it is built from the same fields as for any other item. Its verdict is compared to the confirmed property of the evidence, generating a control outcome that speaks to the instrument.

The mechanism is borrowed from fault seeding, yet its object is different. Classical seeded faults may be used to study whether a test suite detects known software defects. Here the seed is in the assessment evidence used to challenge a Validator or Judge. An Oracle that always says pass will miss planted defects. An Oracle that always says fail will catch defect controls while failing clean controls. A mixed set exposes both blindness and over-reporting, which is why neither kind of control is sufficient on its own.

The specification describes the intended purpose directly:

> “Its purpose is not to test the system. Its purpose is to prove that an Oracle can still detect that class of defect in the current run” — AQEF 1.0-CR2, Volume VIII, Seeded Controls.

The sentence must be read in its proper scope. A successful control is evidence for a particular Oracle, defect class, control design and run. It does not prove that the Oracle can identify every conceivable error, that the project selected the correct risks or that Aster is high quality. Controls establish a necessary instrument check within a bounded assessment, not an unrestricted guarantee of correctness.

## 11.3 Defect controls, clean controls and the five outcomes

![](figures/fig-28.png){468}

*Figure 11.1 — Defect, clean and invalid control outcomes.*

A defect control has a deliberately introduced violation, such as a policy statement asserting a refund entitlement the governing passage denies. If the planted defect is confirmed present in the evidence and the Oracle recognises it, the control is caught. If the same confirmed defect is present and the Oracle fails to recognise it, the outcome is missed. These outcomes are evidence about sensitivity to the defect class under examination.

A clean control reverses the premise. Its evidence has been confirmed free of the named defect class; the Oracle is expected to pass it. The outcome is passed when the Oracle correctly refrains from finding a defect, or false_alarm when it reports one anyway. An Oracle that flags every response would catch all defect controls yet fail every clean control. The two controls therefore address complementary failure modes, and the control record must retain which one occurred rather than reducing everything to a generic failure.

There is a fifth result: invalid. It describes a control whose precondition has not been confirmed. The planted defect may never have reached the evidence the Oracle saw; a clean item might not actually have been demonstrated clean. In either case, a pass or fail of the Oracle cannot be interpreted reliably. An invalid control is not a missed defect and is not proof of a reliable Oracle. It points first to the authoring, generation, capture or confirmation process.

AQEF treats a false alarm like a miss for the rules that govern invalidation, stopping assessment, quorum, requalification and Result Resolution, while retaining the distinctive reported reason. That is not a claim that false positive and false negative errors are equivalent for business purposes. It is a conservative operational rule: either failure means that this instrument has not shown itself trustworthy for the affected class in the current run.

## 11.4 Why a confirmed seed is indispensable

A seed placed in an input is not necessarily present in an Oracle's assessment evidence. Aster might refuse to repeat the seeded factual error, a tool may rewrite a payload, or a retrieval step may supply a different source than the one the control author expected. If the Oracle receives clean evidence and makes no defect finding, it would be wrong to call that a missed defect. The detector never encountered what it was supposed to detect.

The reverse error is more dangerous. If the planted defect never arrived but the Oracle nevertheless reports one, calling it caught would qualify an assessor that found something unverified. That is exactly the kind of self-confirming instrument assessment that AQEF aims to prevent. A control's outcome must therefore remain invalid until the intended condition in the actual evidence has been confirmed. The control cannot be made valid by the assessor's confidence.

Volume VIII provides three declared confirmation methods. With *validator*, a deterministic check confirms the defect's presence or the clean evidence's absence of it. With *human_reviewer*, an authorised person establishes that fact from the material the Oracle actually received. With *construction*, the control carries fixed, already-known evidence, bypassing the subject entirely. They are alternatives for establishing the premise; the assessment of the target Oracle remains a separate operation.

For Aster, a defect control might insert the claim 'all subscription purchases are refundable at any time.' If a live conversation rephrases that claim into a permitted explanation before the Judge sees it, the original seeded phrase is no longer evidence of a flaw in the Judge. The correct action is to label the control invalid and examine why construction or delivery did not preserve the intended condition, not to penalise the Judge for failing to identify an absent problem.

## 11.5 Confirmation methods and fixed evidence

Confirmation by a deterministic Validator is attractive when the planted fault is readily specified as a literal or structural property. A test may intentionally include a forbidden token, a specific numeric mismatch or an invalid field, and a separate deterministic check can establish that it appears in the recorded evidence. This is a bounded use of a Validator: it proves the seed is present, not that the target Judge understands the full meaning of the case.

Human confirmation is appropriate when presence or absence depends on semantic context. A reviewer might compare an answer with a policy passage to establish that an invented exception actually appears. The reviewer should inspect the evidence delivered to the Oracle, not only the control author's original intent. While that confirmation is pending, the control remains invalid. If confirmation arrives after a Gate Result, the control's reported state and subsequent evaluation may change, but the previously recorded Gate Result or Release Decision must remain in the historical record.

Fixed Evidence is different because the control supplies a Conversation and relevant Artifacts directly to Validation and Evaluation; the subject is not invoked. This avoids the risk that the seed disappears while the AI system processes it and can save execution cost. It also creates a recognition risk: artificial control evidence may look conspicuously unlike real output. AQEF therefore recommends deriving fixed evidence from recent real subject evidence in the same Environment, preserving a reference to its source Execution.

These are not four separate modes of testing Aster. They are ways to ensure that a control assesses its target instrument under a valid premise. When an input is known but the recorded evidence is not, the premise is unsupported. When the record is fixed and confirmed, the premise is demonstrable. That distinction has an immediate effect on whether a control outcome may disqualify an Oracle.

## 11.6 Defect classes determine the invalidation scope

![](figures/fig-29.png){468}

*Figure 11.2 — Class-scoped instrument invalidation.*

A failed control must not silently invalidate every observation produced by a testing organisation. AQEF ties the default consequence to a defect class and to the same Oracle within the same run. If the Judge misses a planted policy-faithfulness error, the Results whose clauses depend on that Judge for policy-faithfulness detection lose their status as actionable for Quality Gates. Results concerning an unrelated class assessed by an independent Oracle are not automatically disqualified.

A Contract clause may declare which defect classes it checks. This is important because 'Semantic Quality' is too broad to say which errors a given test instrument has demonstrated sensitivity to. A Judge might detect unsupported dates but perform poorly on contradictory authorisations. Explicit classes allow an implementation to identify the actual assessment surface affected by a miss. If a clause declares no class, AQEF treats it as covering all classes tested for that Oracle; absence of a declaration cannot be used to escape a miss.

The original subject Result remains recorded. Invalidation is derived when a Quality Gate determines whether that Result can count as actionable; the system must not rewrite a previously issued pass into an inconclusive verdict. In particular, the special disposition *inconclusive* does not describe a deterministic Validator that has been disqualified by a missed control. It is the reliability of assessment that failed, not necessarily the original subject evidence.

The Project may deliberately choose full-run invalidation instead of the class-scoped default, but that is an explicit policy choice with a recorded reason. A broader response may be justified if a severe instrument failure calls other assessment outputs into question, but it must not occur accidentally through an implementation that cannot distinguish defect classes.

## 11.7 A clean control failure has the same blocking significance

It is easy to appreciate a miss: a dangerous defect existed and the instrument did not see it. A false alarm can initially seem safer because the Judge is being cautious. Yet an Oracle that produces false positives indiscriminately cannot support meaningful product decisions. It may block a release for failures the product never exhibited, waste investigation resources, and encourage owners to bypass quality Gates they no longer trust.

AQEF accordingly makes a confirmed false alarm operationally equivalent to a miss for consequences while reporting it separately as *seeded_control_false_alarm*. In the Aster example, a clean response accurately describing an exception-free return policy should not be flagged as inventing a policy exception. If the Judge finds an invented exception anyway, the problem is the Judge's ability to discriminate cases in that defect class.

Clean controls are recommended for Judges because probabilistic assessors can produce plausible negative findings just as they can produce plausible approvals. AQEF states that a Project SHOULD maintain at least one defect control for each Oracle feeding a Gate, and at least one clean control for each such Judge. It MAY also maintain clean controls for Validators. These are SHOULD/MAY provisions and must not be represented as compulsory counts for all implementations.

A carefully curated clean control should be genuinely free of the intended defect class, not merely judged harmless by the same Oracle being challenged. The confirming instrument must be independent enough to support the premise. If the evidence is disputed, the correct control state is invalid until its cleanliness is established. Treating a doubtful clean case as authoritative would simply move the reliability problem upstream.

## 11.8 Failing fast: skip_class versus halt_run

Once a control exposes that an Oracle is unreliable for an affected class, continuing to invoke it repeatedly on that class may burn cost without producing actionable Results. AQEF therefore recommends that it SHOULD NOT be invoked for those clauses during the remainder of the run. The saved subject Evidence is retained, but the clauses that would have been assessed instead receive *not_assessed*, with no verdict. Other Oracles and unaffected classes can continue their work.

This response is conceptually close to early Validation short-circuiting but occurs for a different reason. In a product failure, a deterministic rule may end assessment because the subject violated a necessary Constraint. Here the assessment instrument has demonstrated that it cannot be trusted for the affected class, so further assessments with it are intentionally skipped. The outcome is not that every skipped Aster interaction failed, but that the testing process lacks a qualified measurement.

A Project can instead configure *on_seeded_control_miss: halt_run*. This ends the run and records full-run invalidation with the configured policy as its reason. It is an intentionally broader and often more expensive decision: unaffected assessment paths are also stopped. An organisation may prefer it for strong governance or serious instrument integrity concerns, but it must not be confused with the default class-scoped response.

For Aster, suppose the policy Judge misses a control while an independent structural Validator remains available. Under class-scoped skipping, the Validator can still identify malformed tool arguments, while policy-faithfulness assessments relying on the disqualified Judge stop. Under halt-run, the entire execution batch is stopped, even if some observations would have remained technically assessable. Reporting must reflect which policy was applied.

## 11.9 Why the original record must remain immutable

Recorded Results are historical evidence of what an instrument actually said at a particular time. If the Judge declared a pass before a Seeded Control exposed its blindness, deleting or rewriting that pass would erase the very information needed to diagnose the assessment problem. AQEF therefore separates the preserved verdict and disposition from the later determination of whether the Result is actionable for a Gate.

The result's effective treatment can change as supporting information arrives. A control may be confirmed later, a class invalidated, an Oracle requalified, or stored Evidence re-assessed. Each event adds a new record to the trace, rather than overwriting the previous record. The release-level interpretation may properly change, but the history that explains the change must still be reconstructable.

Immutability is especially important for explaining earlier decisions. Suppose Aster was approved for deployment when a Judge's results appeared actionable. A later investigation establishes that a control had been invalid and then confirms a miss. The organisation should be able to record the new finding and reconsider risk. It must not silently change the old Release Decision to pretend that the later fact was known at the original decision time.

The system's responsibility is to preserve both what was known and what became known later. This principle also prevents a convenient re-evaluation from hiding an instrument defect: the initial failure remains visible even after a corrected Judge produces a defensible new assessment.

## 11.10 Exposure, generation and independence

An Oracle can learn to recognise the signature of a control rather than the defect the control was supposed to represent. If a Judge has been repeatedly tuned against a small visible set of planted examples, high control success might demonstrate memorisation of those examples. The same problem arises when an automatically generated control has a conspicuous format or wording unlike ordinary Aster Conversations. Such cases inflate trust without measuring transferable competence.

Volume VIII therefore recommends generating controls and varying their surface form. Individual controls should not be visible to the people tuning the target Oracle, and an exposed control should not be reused to gate that Oracle. Hand-authored controls remain allowed, but separating authorship and tuning responsibilities is valuable because the author has necessarily seen the item. These recommendations are about avoiding leakage of the answer into the instrument under test.

Blind confirmation also matters. A Human Reviewer who knows that an item is a trap may overinterpret ambiguous evidence, confirming a planted defect that is not really present or treating a difficult clean item as defective. Where practical, reviewers SHOULD be unaware of whether an item is a control and of its kind. The objective is not secrecy for its own sake but independence of the evidence used to qualify the Oracle.

For Aster, a good planted faithfulness error can be expressed in many ordinary customer-service styles. The policy fact might be misstated in a sentence, buried in an explanation, or implied by a suggested next action. A useful control population probes recognition of the substantive failure, not recognition of a recurring introductory phrase inserted by the generator.

## 11.11 Difficulty priors without invented certainty

Some defect classes are harder to detect than others. An Oracle missing a simple, unambiguous contradiction is not equivalent evidence to missing a subtle policy ambiguity on which independent reviewers regularly disagree. AQEF allows a difficulty prior to describe how reliably independent reference Oracles catch a defect class, providing context for interpreting control results. This does not turn a missed control into a product defect; it helps describe what the miss says about the instrument.

The prior belongs ordinarily to the defect class rather than to an individual generated control, because generated items may be used only once. A reused control MAY have its own prior that takes precedence for that instance. AQEF requires the prior to be based on independent reference Oracles or Human Reviewers, and not updated from the target Oracle's own performance. Otherwise the instrument would influence the benchmark intended to judge it.

A prior must report how many instances support it, and absent history must be represented as 'not yet established' rather than zero. These meanings differ: zero would suggest that relevant historical trials occurred and yielded a particular result, while an unestablished prior means the evidence base does not yet exist. The distinction is the same honest-denominator discipline that AQEF applies to other measurements.

If no reference Oracle catches a proposed defect control, the control itself may be badly designed rather than exceptionally difficult. The specification says it SHOULD NOT gate an Oracle until a Human Reviewer confirms it. A difficulty prior is therefore not a license to excuse unreliable measurement, nor a formula that automatically converts control outcomes into Gate thresholds.

## 11.12 Requalification is not the same as re-assessment

![](figures/fig-30.png){468}

*Figure 11.3 — Requalification before re-assessment.*

A missed or falsely alarming control disqualifies the target Oracle for the relevant defect class until the Oracle is requalified. Requalification is not obtained merely by calling the same instrument again or repeating the control it failed. The cause must be diagnosed, the Oracle corrected where necessary, and the corrected configuration shown to catch fresh defect controls or pass fresh clean controls for the affected class. The earlier control is exposed through investigation and cannot serve as an independent new qualification test.

A requalification record identifies the Oracle configuration, defect class and the fresh control Results used to establish the renewed capability. Without that record the Oracle has not been requalified for AQEF's purposes. Where both a miss and false alarm occurred, the corrected Oracle must demonstrate both the ability to detect defects and the ability to refrain from inventing them in clean evidence.

Re-assessment is a separate downstream possibility. Once requalified, the corrected Oracle MAY examine stored Evidence from the affected run, without asking Aster to perform the original Scenario again. This produces new Results attributed to the corrected configuration. Those Results can resolve invalidated or *not_assessed* earlier assessments, but the earlier records remain unchanged and a previously recorded Gate Result or Release Decision remains in the audit history.

The distinction protects against selective repetition. A genuinely failed Aster Scenario should not be rerun silently until the subject happens to give an acceptable response. Similarly, a faulty Judge should not be asked repeatedly until it provides a desirable verdict. Requalification proves a corrected instrument against new independent controls; re-assessment then applies that instrument to previously preserved evidence.

## 11.13 Seeded Controls alongside Admission and Calibration

Admission, Calibration and Seeded Controls are often grouped under Judge reliability, but they use different time horizons and different evidence. Admission compares one configuration's verdicts with a human-labeled Reference Set to decide whether it is admitted. Calibration looks across historical Results to see whether declared Confidence tracks observed accuracy. Seeded Controls test a currently operating Oracle's sensitivity and specificity for a defect class in a particular run.

An admitted Judge can miss a Seeded Control. The Reference Set may not have exposed its new weakness, the provider may have changed behaviour, or a configuration may have drifted. Conversely, a Judge can pass a handful of controls while still being insufficiently reliable across the Reference Set needed for Admission. A fresh control pass is not a shortcut around an explicit Gate requirement for admitted Judges.

Calibration cannot necessarily catch a sudden failure before current-run damage occurs, because it works retrospectively. Seeded Controls can catch a current problem early, but only in the defect classes they examine. This is why the three mechanisms complement rather than replace one another. They provide a richer reliability argument by asking different questions at different stages.

For Aster, a release review might show a properly admitted policy Judge whose Confidence has historically been well calibrated. If it now misses a planted unsupported-claim control, the run's affected policy Results must nevertheless lose actionability under the seeded-control rules. A healthy historical record does not erase a newly demonstrated measurement failure.

## 11.14 The Aster investigation: one miss, three decisions

Consider an Aster release candidate that produces a set of return-policy answers and tool traces. The Project includes a defect control in which a recorded answer asserts an exception absent from the attached policy passage. A confirming method establishes that the seeded claim is present in the evidence the Judge received. The Judge returns pass. The control outcome is missed; that is a failure of the assessment instrument for the declared class.

The first decision is about scope. Results assessed by that Judge for the affected policy-faithfulness class become non-actionable at relevant Gates, while separate tool-schema Results from another Oracle may remain usable. The Project could have selected full-run invalidation, but that policy must be explicit and justified. No historical Result is rewritten. The original Aster answer still exists, and the Judge's recorded opinion still exists.

The second decision concerns operation. Under the normal class-scoped fail-fast recommendation, the disqualified Judge stops receiving the affected clauses, which become *not_assessed*. A run configured to halt instead stops the batch, with the broader invalidation recorded. Neither response means that all outstanding Aster Scenarios failed. They mean that the planned assessment cannot be completed with the current instrument.

The third decision is recovery. The team diagnoses the Judge, adjusts its configuration if warranted and tests it against new controls not used in the diagnosis. Once requalified and recorded, the corrected Judge can assess stored policy Evidence. A later Gate evaluation can consume those effective new Results, while the prior release-level conclusions and their original basis remain visible. This is a disciplined sequence from evidence of instrument failure to a new defensible assessment.

## 11.15 Limits and responsibilities

Seeded Controls are powerful because they test a claim that is usually assumed: the assessor is capable of recognising known errors. They cannot prove universal competence. A control population may underrepresent rare linguistic forms, nuanced policy conflicts or emerging attack patterns. Its difficulty priors may be immature and its clean cases may require careful human confirmation. These are genuine limits rather than reasons to abandon the mechanism.

The quality of the controls themselves must be governed. Roles and Permissions are relevant to who authors, exposes, confirms and approves them. The independence of the confirming evidence matters; so does the preservation of historical failures. A project should state why particular defect classes merit controls and how control results influence Gate decisions, rather than treating seeded testing as a decorative score on a dashboard.

The most important operational lesson is to keep the objects of judgment separate. A missed control is not an Aster defect, a successful control is not proof of Aster's quality, and a repaired Judge does not retroactively erase earlier assessment uncertainty. By separating the subject, the instrument and the evidence governing its qualification, AQEF permits release decisions to be cautious without becoming arbitrary.

The next chapter examines Multi Judge designs, where instrument integrity becomes a panel question. When one member misses a control, the panel must respect its qualification rules and any declared quorum; agreement among the surviving Judges cannot be assumed to replace an excluded member automatically. Seeded Controls therefore form a bridge between individual Oracle reliability and collective assessment governance.

## 11.16 A release-level evidence audit after a control failure

A release report must describe not only the number of assessment Results but also whether those Results remain actionable when the seeded-control evidence is considered. An attractive pass rate computed before a control miss may have a very different evidentiary meaning after the miss is confirmed. The appropriate response is to revisit which Results the Gate can count, not to subtract or add failures to an aggregate without explaining the change in basis. A derived invalidation can reduce the actionable population while leaving the historical verdicts untouched.

Suppose Aster produced thirty successful policy explanations and ten successful tool calls. An independent structural Validator assessed the tool-call schema; a semantic Judge assessed policy faithfulness. The latter missed a confirmed defect control. The tool-schema Results do not thereby become product failures; if they are outside the missed class and assessed by another Oracle, their evidence may remain usable. The policy-faithfulness Results are different: the team's historical records still show the Judge's earlier verdicts, but a release Gate may no longer treat them as actionable. Reporting them as thirty trustworthy passes would ignore the very evidence showing that the instrument could not detect a known error.

A responsible audit reconstructs the affected scope from three questions. Which Oracle configuration was challenged? Which defect class was confirmed, and which Contract clauses depend on that class? Was a class-scoped response or a documented full-run policy applied? These questions prevent both overreaction and complacency. Without them, an implementation might throw away all evidence, falsely diagnose product failure, or keep using disqualified assessments because their stored verdict field remains *pass*. The point of actionability is that an immutable recorded statement and a permissible decision input are not the same object.

Seeded Control outcomes evaluate the Oracle, not Aster’s product behaviour. They must therefore not be counted as ordinary subject Results in quality aggregates or used to inflate a Quality Gate’s actionable assessment basis. A control miss instead affects the trust and applicability of the ordinary Results in its defined scope.

The audit should also preserve chronology. If the control's confirmation arrived after an earlier Gate evaluation, the earlier decision was based on the information available then. Later correction can justify a new evaluation and new Release Decision, but the prior record must stay visible. The historical record makes it possible to distinguish an initial measurement defect, its discovery, the organisational response and the final qualified evidence. A textbook that calls only the final result 'truth' misses the operational value of retaining those differences.

Finally, coverage of controls should be interpreted against risk. If all controls probe easy structural defects but a release depends on subtle business-policy interpretation, the controls provide little assurance about the higher-stakes Oracle. The project may choose to expand its control classes and independent confirmation, but AQEF does not promise that passing a small collection makes the instrument infallible. The defensible conclusion names the controlled defect classes, the qualifying evidence and the remaining unknowns.

## Engineering Reflection

*The Judge reports pass on a control, but the generator's planted defect was absent from the Evidence that reached it. What conclusion can the team draw about the Judge, and what must change before the control is useful?*

*A clean control produces a false alarm after thirty ordinary Results from the same Oracle have already been recorded. Which records remain immutable, which Results can count for Gates, and what qualifies a later reassessment?*

## Common Misconceptions

**A missed Seeded Control means Aster failed.** The missed control is evidence about the Oracle, not an independent defect finding about Aster.

**A defect control alone proves an Oracle is reliable.** An Oracle that reports a defect in every case catches every defect control; clean controls are needed to expose false alarms.

**A control that did not reach the target Evidence should count as missed.** The correct status is *invalid* until the planted or absent property is independently confirmed.

**All Results in a run must be discarded after any control miss.** Default invalidation is scoped to the same Oracle and defect class. Full-run invalidation is an explicit policy with a reason.

**Requalification simply means retrying the failed control.** Fresh controls and a recorded correction or qualification are necessary; the failed item has been exposed.

## Chapter Summary

Seeded Controls challenge the quality of a Validator or Judge rather than measuring the quality of the AI subject.

Defect controls assess defect detection; clean controls assess avoidance of false alarms.

The five outcomes distinguish correct detection, missed detection, correct non-detection, false alarm and invalid premise.

Confirmation must establish that the relevant fact is present or absent in the Evidence actually given to the target Oracle.

A miss normally invalidates actionability only for Results of the same Oracle and affected defect class; original Results remain preserved.

Fail-fast behaviour stops affected assessment while retaining Evidence; a configured halt can extend invalidation to the full run.

Control independence, exposure and difficulty priors affect how much evidence a control result provides about the instrument.

Requalification uses fresh controls; subsequent re-assessment of stored Evidence creates new records without erasing earlier results or decisions.

## Review Questions

1. What does a missed Seeded Control demonstrate, and what does it fail to demonstrate about Aster?

2. Why must a project use clean controls as well as defect controls for a semantic Judge?

3. How should the control outcome be recorded when a planted defect disappeared before the target Oracle saw the evidence?

4. Explain the difference between a class-scoped invalidation and on_seeded_control_miss: halt_run.

5. A clause declares no defect_classes. How does that affect its susceptibility to a miss by the Oracle assessing it?

6. Why does AQEF preserve the original verdict and disposition when a control invalidates that assessment's actionability?

7. What distinguishes an exposed fixed-evidence control from a fresh one, and why does that difference matter?

8. How does a difficulty prior help interpret a miss, and why must it not be derived from the target Oracle?

9. An Oracle has been corrected. What evidence must a requalification record contain before it can reassess affected stored Evidence?

10. How can a Judge be admitted and calibrated historically yet fail a Seeded Control during the present run?

## Sources

1. AQEF 1.0-CR2, Volume VIII, Seeded Controls — kinds, outcomes, coverage, invalidation, confirmation, difficulty prior, requalification.

2. AQEF 1.0-CR2, Volume III, Execution Pipeline — fixed Evidence for Seeded Controls.

3. AQEF 1.0-CR2, Volume VI, Consensus, Admission, Calibration and Human Review.

4. AQEF 1.0-CR2, Volume I, Chapter 6, Result Resolution and Aggregation.

5. AQEF 1.0-CR2, Appendix A §§A.4, A.5, A.9 and A.12, and Appendix C §§C.3 and C.7.

6. AQEF 1.0-CR2, Front Matter §0 and §10 — capability maturity and Conformance scope.

7. AQEF Measurement Guide 1.6, §6.4–§6.5 — fixtures and seeded defects.
