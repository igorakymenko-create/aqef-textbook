# Chapter 10 — Judge Reliability: Reference Set, Admission, and Calibration

*Maturity: Core (Admission and Judge Result requirements); Conceptual (Calibration and ongoing reliability interpretation); Implemented capability context: human_review and seeded_controls · Textbook First Edition 1.2*

## Learning Objectives

By the end of this chapter, readers should be able to:

1. Explain why Judge verdicts and self-reported Confidence cannot establish the Judge's own correctness.

2. Assess the purpose, provenance and limits of a human-labelled Reference Set.

3. Interpret raw agreement, chance-corrected agreement, Admission records and the effect of a later non-admitted record.

4. Distinguish Admission from Calibration, Judge Drift and Seeded Controls.

5. Explain the implications of Judge configuration changes and the Project's require_admitted_judges Gate option for release evidence.

## 10.1 Reliability is a property of the assessor, not its tone

The last chapter showed that an Oracle's verdict is not identical to the AI subject's correctness. A Judge may produce a careful explanation and a persuasive Confidence value while nevertheless misclassifying an answer. When a Judge is placed between evidence and a consequential release decision, the Project needs an independent basis for trusting that instrument. Reliability must be demonstrated through comparison with appropriate references rather than inferred from fluent reasoning, apparent sophistication or internal consistency.

In Aster Support AI, the assistant sometimes misinterprets refund eligibility. An automated Judge is asked whether the explanation faithfully follows the policy passage retrieved for that customer. A Judge that always approves polished prose may appear agreeable and stable while failing the very purpose for which it was selected. Conversely, a Judge that flags every answer may appear cautious but generate false alarms. A stream of verdicts does not reveal which pattern is occurring until reference cases establish what the correct answers were.

AQEF addresses this problem by distinguishing Admission, Calibration and Seeded Controls. Admission compares a Judge's verdicts with an independently labelled Reference Set before the Project relies on them as admitted evidence. Calibration asks whether its Confidence corresponds to observed correctness over many historical cases. Seeded Controls test selected abilities in the context of a particular run. These are not alternative names for one reliability score. They look at different moments, different populations and different modes of failure.

The distinction also prevents a mistaken goal: obtaining the most confident Judge. Strong confidence without evidence of correctness can increase the danger of false reassurance. A useful Judge is one whose behaviour is sufficiently well understood, whose applicable status can be established, and whose limitations are visible to downstream consumers. Admission is a controlled claim about agreement on a defined reference population, not an assertion of universal truth.

## 10.2 What a Reference Set actually represents

![](figures/fig-25.png){479}

*Figure 10.1 — From Reference Set to Admission*

A Reference Set is a collection of examples with correct verdicts established by Human Reviewers. It is evidence about an Oracle, not a random sample of product outputs that happens to have labels attached. Its purpose is to make the Judge's assessments comparable with an external determination. The same item presented to the Judge and to the reference process should express the same assessment task and the same relevant Contract criterion. Otherwise a disagreement may reflect mismatched questions rather than Judge quality.

A useful Aster Reference Set might include straightforward policy matches, plausible unsupported exceptions, answers grounded in an irrelevant policy passage, ambiguous policy wording and cases where the assistant gives the correct conclusion for the wrong reason. Those examples should not be chosen merely to make the Judge succeed. Their mix should correspond to the properties and failure classes the Project plans to rely on the Judge to detect. A Reference Set heavily populated with easy positive cases may make overall agreement high while offering weak evidence about high-consequence failures.

AQEF recommends that reference verdicts be established by Human Reviewers independent of the people tuning the Judge. Reviewers should label without seeing each other's answers, with disagreements resolved through recorded arbitration. Examples used to align reviewers should be excluded from the actual score. The Set should draw from more than one source and should be versioned. These SHOULD-level recommendations are meaningful safeguards, yet they should not be rewritten in a textbook as unrelated, invented MUST-level schema requirements.

Why protect the reference? If a person has repeatedly inspected the same examples while modifying a Judge prompt, a later success on those examples is weaker evidence of generalisation. If the labels are changed to match the Judge's mistakes, the reference stops being independent. A Reference Set's integrity concerns both its content and the process by which that content became authoritative. The Project should explain whose judgment established the correct verdicts, which ambiguities were settled and what population the evidence can reasonably represent.

## 10.3 Human labels, disagreement and arbitration

Human labels are necessary to Admission, but the word human should not be read as infallible. Policy language may be ambiguous, source documents may conflict and reviewers may understand a customer's situation differently. A decision made by one person without a recorded basis can contain error just as an AI Judge can. AQEF's recommended independent review and arbitration process therefore improves the quality of the reference before the automated instrument is measured against it.

Consider a refund answer that refers to a policy exception valid only in one region. One reviewer calls the response correct because the exception appears in a policy document. Another calls it incorrect because the Scenario's region falls outside the exception's scope. The dispute cannot be resolved by asking which answer sounds more confident. The resolution requires the Scenario facts, applicable policy source, intended criterion and a recorded explanation. If the Reference Set simply averages the two labels, it has not established a determinate target for Admission.

Arbitration is not a mechanism for making all future disagreements disappear. It provides a traceable outcome for the particular reference item and can reveal that a Contract clause is too broad or that the test Evidence is insufficient. Sometimes the correct engineering response is to refine the reference item's scope or exclude it from an Admission population until its criterion is meaningful. The process should not retroactively declare an AI Judge correct simply because its answer matches the view of a powerful reviewer.

A Reference Set also benefits from separating reviewer alignment cases from scoring cases. Alignment exercises identify disagreements in interpretation and improve the consistency of the rubric. Scoring cases examine how a Judge performs after the relevant criteria have been fixed. Mixing these purposes allows training on the measurement itself: the Judge or its authors can learn the answers that later appear to confirm its competence.

## 10.4 Raw agreement and the illusion of an easy success

Raw agreement reports the share of reference items on which the Judge's verdict matches the established label. It is understandable and useful, but incomplete. A Judge may appear reliable simply because the Reference Set contains many examples of one class. If ninety of one hundred cases are labelled pass, a Judge that calls everything pass will agree with ninety labels while detecting none of the failures. That is precisely why Admission must record the reference-label distribution and an agreement measure corrected for chance.

The words corrected for chance do not mean that AQEF forces one statistical technique on every Project. The Project decides which measure is appropriate and what threshold is sufficient; the Admission record must identify the measure by name and give its value. Different label schemes, class distributions and purposes can justify different statistical choices. It would be an invented requirement to claim that all conformant implementations must use a particular coefficient or identical threshold across industries.

When the selected chance-corrected agreement cannot be computed for the observed label distribution, the Admission outcome is non-admission rather than an assumed pass. This is not interchangeable with low agreement: the statistic lacks a computable value for that basis, so an admissible numerical conclusion has not been established.

For Aster, the distinction is especially important if a false pass has higher cost than a false alarm. A Reference Set might contain many accurate answers because that matches historical traffic, but the Project still needs evidence that the Judge detects unsupported refund eligibility claims. Raw agreement alone cannot tell whether apparent success came from genuine discrimination or from reproducing the dominant label. Looking at class-specific mistakes and the distribution of labels is a helpful explanatory practice, though AQEF does not prescribe a universal diagnostic dashboard.

Agreement is also different from the Judge's own Confidence. A Judge may emit Confidence 0.98 on each verdict, but raw agreement is computed against external labels across a set of cases. The two figures have different denominators and different meanings. Calling them interchangeable would turn a self-reported property of an instrument into apparently independent evidence about its accuracy. The textbook must consistently maintain that boundary.

## 10.5 Admission as an explicit decision about one configuration

Admission is defined for a Judge configuration, not merely for a commercial model name or a general category of Oracle. The configuration includes relevant elements such as model, prompt and criteria; changing one of these can create a different Judge for Admission purposes. This is essential because even a small prompt modification can change which errors the Judge notices. In AQEF a changed configuration requires its own Admission rather than inheriting the previous version's status automatically.

The most recent accepted Admission record determines whether the configuration is admitted. It identifies the Reference Set and version, number of scored items, distribution of correct verdicts, raw agreement, chosen chance-corrected measure, threshold and outcome. An agreement meeting the declared threshold qualifies the configuration under that record. If a subsequent accepted record does not meet the threshold, it records non-admission and withdraws the earlier admission. Historical records are not silently overwritten.

This is a lifecycle rather than a permanent award. A Judge that passed Admission last month has not earned an unchangeable credential. Reference data, policy content, Judge configuration and the Project's risk priorities can evolve. New evidence can show that the current configuration no longer meets the Project's threshold. The rule requiring the latest accepted record to govern prevents a Project from selecting an old favourable Admission merely because it prefers that result.

Imagine Aster's Judge J1 passed with the original policy criteria, and the team adds a requirement to identify unsupported action claims. The revised Judge J2 may be better, but it must be admitted separately. If J1 is reassessed against an appropriate new Reference Set and fails, J1's previous admitted state is withdrawn by the new accepted record. The team should not invoke the original score to defend a continued gate claim after its governing Admission status changed.

## 10.6 Why an Admission record has to be interpretable

![](figures/fig-26.png){479}

*Figure 10.2 — An accepted non-admission supersedes prior status*

An Admission number without its basis is difficult to evaluate. How many examples were scored? Were almost all cases passes? Which reference version contained them? What measure corrected for chance, and what threshold was used? The record must carry these facts because two identical-looking agreement percentages may support substantially different levels of confidence in the Judge's usefulness. Their context changes the interpretation without altering the number itself.

Consider two hypothetical Aster Judging studies. One uses dozens of routine answers drawn from one frequently tested refund policy; another samples difficult scenarios across several policies and error classes. The same raw agreement does not mean the studies established equivalent ability. AQEF requires explicit basis information; it leaves statistical adequacy and appropriate threshold selection to the Project. A report should therefore distinguish factual compliance with record requirements from the substantive adequacy of the Project's chosen reference population.

An Admission record is append-only in meaning: subsequent records do not erase the earlier one. This supports questions that may arise after a release, such as which Judge configuration had been admitted at decision time and whether a later failure was already known. Version identity and temporal ordering prevent the evaluation history from being rewritten into the most flattering possible story. Where the API resolves the current status from accepted records, an implementation should follow that rule instead of inventing a separate revocation operation.

The technical details of the Admission API belong to the specification, not this coding-free textbook. What matters pedagogically is that a new record does not describe a vague relationship between a model and truth; it records a specific configuration's observed agreement against a specific labelled Reference Set. The claim remains bounded by that Set, its scoring rules and the Project's threshold.

## 10.7 Admission is an eligibility control, not a universal obligation to gate

AQEF permits a Project to require admitted Judges before their Results can be used in certain Quality Gates. When a Gate declares require_admitted_judges, a Result from a Judge configuration that is not admitted blocks the Gate and the corresponding reason is recorded. This is a conditional rule. The existence of Admission does not mean that every Gate in every Project must declare the condition regardless of context.

A Report nevertheless shows Judges in scope that are not admitted. Visibility and enforcement are separate concepts: the implementation makes status available for interpretation, and the Project declares whether a particular Gate requires it. The resulting decision should not be phrased as proof that an unadmitted Judge was correct or incorrect on a specific Aster case. Admission describes evidence about the instrument's general agreement on a reference population, not a substitute verdict for the case being assessed.

The specification permits uses of an unadmitted Judge that do not pretend its verdict is an authoritative release determination. It may help sort cases for a Human Reviewer who then makes the judgment. This can improve review efficiency while preserving the distinction between automated triage and decision evidence. A project should be careful not to turn those provisional rankings into metrics that appear to have passed a declared admission requirement.

This separation is useful for leadership. A manager can decide that financial-action policy decisions require admitted Judges, while exploratory classification may tolerate an unadmitted instrument as an aid to review. The choices should be expressed as policy and risk decisions; they do not change the identity of the Judge or retrospectively validate its historical Results.

## 10.8 Tuning a Judge Is Not Admitting It

A Judge can improve its agreement with people during development without becoming more trustworthy for a release decision. Teams often tune a rubric, assessment prompt or few-shot examples on a working set of labelled answers. That activity is useful: reviewers reveal ambiguous criteria, a calculation exposes disagreements, and an engineer can compare candidate versions. But the same cases that helped select the winner cannot independently establish how well the winner will perform on unfamiliar cases. Tuning is common engineering preparation, not a separate normative AQEF capability.

Four activities answer four different questions. Tuning asks which criteria or prompt to change to improve agreement on development cases. Admission asks whether one frozen Judge configuration meets the Project’s declared agreement threshold against a versioned Reference Set. Calibration asks whether the Judge’s reported Confidence matches its observed correctness over time. Seeded Controls ask whether an Oracle detects a known planted defect and avoids a false alarm on a known clean example in the current run. None substitutes for another.

Terminology note — In everyday engineering conversation, “calibrating a judge” sometimes means revising prompts until they match labelled examples. In AQEF, Calibration has a narrower meaning: comparing reported Confidence with observed correctness over time. Prompt or rubric tuning is preparatory work, not the normative Admission decision. An Admission record concerns a specific frozen Judge configuration, not the family of prompts from which it was selected.

### Aster faithfulness: a better tuning score, but no Admission

The following figures are illustrative, not performance findings about any deployed product. Aster Support AI uses a faithfulness Judge, to assess whether a refund answer is supported by the applicable policy evidence. Reviewers label 25 working cases, compare three rubric variants, and inspect disagreement. The original variant agrees on 19 of 25 items (76%); after revisions, the selected variant agrees on 22 of 25 (88%). That is meaningful evidence about the working cases and an understandable reason to freeze that version for independent evaluation. It is not an Admission result.

The team freezes the selected model, prompt and criteria and evaluates the configuration on a fresh, versioned Reference Set of 60 human-labelled cases that the tuner has not seen. In this illustrative matrix, among 30 reference-pass cases, the Judge predicts pass for 24 and fail for 6; among 30 reference-fail cases, it predicts pass for 5 and fail for 25. The Judge therefore predicts 29 passes and 31 fails and agrees with the reference on 49 cases. Observed agreement is 49/60 = 81.67%, lower than the 88% on the exposed tuning set.

Raw agreement is not sufficient for Admission. Using the displayed reference and prediction totals, expected agreement by chance is [(30 × 29) + (30 × 31)] / 60² = 1800/3600 = 0.50. Cohen’s κ is (49/60 − 0.50)/(1 − 0.50) = 0.63333. In this illustration, the Project declared a minimum κ of 0.70 before the independent evaluation. Because 0.63333 is below 0.70, the frozen configuration is NOT ADMITTED. A Quality Gate enforces admitted-Judge status only when explicitly configured to require it. AQEF does not prescribe 0.70 as a universal threshold.

One disagreement illustrates why the outcome matters. The Judge marks the phrase “about $50” as incorrect although the applicable reference states $49.99. Depending on the requirement and context, that difference may or may not be materially unfaithful. The reviewers should inspect the policy and written assessment criteria, not simply change the human label to match the Judge. If the criterion needs repair, the team returns to tuning using other working cases; it does not treat these now-exposed 60 admission cases as a fresh, independent test of the revised configuration.

### Seven limits of a tuning result

First, exposed cases are not independent evidence. If the same 25 answers guided a prompt revision and were reused to score that prompt, the final percentage benefits from selection on those answers. The evaluation should distinguish development cases from a separately protected Reference Set. AQEF recommends independent review and avoiding exposed reference items; those are SHOULD-strength protections, not an invented unconditional MUST to use a particular splitting procedure.

Second, small differences can be noise. On a 20-item set, one changed verdict moves raw agreement by five percentage points. For illustration, 17 correct of 20 is 85%; a Wilson two-sided 95% interval is approximately 63.96%–94.76%. That wide interval does not mean the Judge’s true quality is known to be inside those limits without assumptions; it shows how uncertain a small-sample proportion can be. A comparison of 17 and 18 successes on the same cases needs more care than choosing the apparently larger number.

Wilson calculation note — With x = 17, n = 20, p̂ = 0.85 and z = 1.96, CI = [p̂ + z²/(2n) ± z × sqrt(p̂(1 − p̂)/n + z²/(4n²))] / [1 + z²/n]. Evaluating the lower and upper signs gives approximately 0.6396 and 0.9476. This is an explanatory statistical example, not an AQEF-required estimator or Admission threshold.

Third, a candidate that wins a working-set comparison may still fail the Project’s independently stated threshold. Selecting the best among imperfect variants answers a relative question; Admission answers an absolute, governed question about a specific configuration. The result may be recorded as not admitted even when tuning improved the working-set score.

Fourth, the base rate can disguise a weak detector. A Judge that always predicts pass on a set that is 80% reference-pass obtains 80% raw agreement without showing discrimination between correct and incorrect answers. That is why the Admission record includes the verdict distribution and a named chance-corrected agreement measure, rather than treating raw agreement as sufficient.

Fifth, missed defects and false alarms are different risks. Sensitivity to planted or naturally occurring violations and specificity on known-clean examples cannot usually be inferred confidently from only 10–30 mixed cases. AQEF Seeded Controls separately exercise defect controls and clean controls in a run; those controls protect current-run instrument evidence, but they are not a replacement for Reference Set agreement or an Admission record.

Sixth, human reference labels must have their own accountable reasoning. Human Reviewers may find an earlier label ambiguous or wrong, and reasoned arbitration can legitimately correct it. Changing a label merely because the Judge disagreed corrupts the independence of the reference. A newly discussed or relabelled case has become exposed for future tuning/admission separation and should not be silently recycled as fresh Admission evidence.

Seventh, Admission belongs to the exact configuration assessed. Revising the rubric, prompt, model or criteria after the result makes a different configuration for this purpose. The team must not carry the original configuration’s admitted status over by analogy, however small the change seems.

A practical engineering sequence is therefore: tune on working cases; freeze the selected configuration; evaluate it against an independent, versioned, human-labelled Reference Set; report raw and chance-corrected agreement against a threshold declared beforehand; record Admission; use appropriate Seeded Controls for current-run detection; and monitor Confidence Calibration over time. If Admission fails, return to tuning with other working cases and later use another unexposed Admission set. This workflow is advice for preserving reliable evidence, not an extra chain of AQEF MUST-level steps.

## 10.9 Calibration asks a different question from Admission

![](figures/fig-27.png){479}

*Figure 10.3 — Three different reliability questions*

Calibration is the relationship between the Confidence a Judge reports and how frequently its verdicts are correct at that Confidence level. A Judge that reports 90 percent Confidence on a group of comparable decisions should, in a well-calibrated idealisation, be correct on roughly nine of ten of them. That is a population-level interpretation, not a guarantee that any particular answer with Confidence 0.90 is correct.

A Judge can have strong agreement with reference labels and still be badly calibrated. It might classify most Aster cases correctly but issue Confidence near certainty even on ambiguous responses. Conversely, it might be cautious in its Confidence while maintaining acceptable classification accuracy. Admission asks whether verdicts agree enough for permitted use; Calibration studies whether the extra numerical statement about uncertainty is warranted.

AQEF describes Calibration as a historical comparison against reference truth, commonly derived from Human Reviewer Results designated for that purpose. The specification does not make it a separate conformance certification process with a universal mandatory formula or threshold. This textbook therefore presents it as a conceptual and operational quality discipline described by Volume VI, while reserving explicit normative claims for the specified obligations.

For Aster, imagine the Judge assigns near-certain Confidence to straightforward policy quotations and equally high Confidence to subtle cases containing contradictory retrieved passages. Aggregate agreement may remain respectable, but calibration analysis could reveal that its strongest Confidence category includes disproportionately many wrong verdicts. That finding should lead the team to examine its assessment criteria and trust policy, not to assume the subject itself suddenly became worse.

The order matters. The specification’s best practices say to calibrate an admitted Judge, after admission and not instead of it. Calibration compares a Judge’s reported Confidence with how often it is right about what it sees; it does not widen what the Judge sees. A Judge that never notices an unsupported claim of a completed refund can report Confidence that matches its record on everything it does notice, and still pass answers that should fail. Admission against a Reference Set that contains such defects, and a Seeded Control (Chapter 11), are what would show it.

> “Calibrate after admission, not instead of it. Calibration aligns a Judge's Confidence with how often it is right about what it sees; it cannot make the Judge see more. A Judge that misses defects can be well calibrated and still pass what it should fail.” — AQEF 1.0-CR2, Appendix I §I.2, Calibrate an admitted Judge against Human Review.

## 10.10 Reading reliability curves without mistaking them for proof

One way to explain calibration is to group historical Judge decisions by reported Confidence and compare each group's observed accuracy. A plot with reported Confidence on one axis and observed correctness frequency on the other can show overconfidence or underconfidence. The illustration is diagnostic, not a mandatory AQEF chart, and a diagonal reference line does not certify that any model conforms to an exact statistical law in small samples.

Sample size matters. Ten cases labelled as 90 percent confident offer much less stable evidence than many independent cases, especially when the labels come from different risks or reviewers. Cases are not automatically independent merely because they are distinct rows: repeated paraphrases of the same policy passage may share the same underlying weakness. Calibration reporting should preserve counts and population composition alongside any smooth-looking curve.

Time matters as well. The relationship between Confidence and observed accuracy may change when Aster's policy corpus, the Judge's model backend or the distribution of customer questions changes. A reliability plot for last quarter need not describe performance today. Calibration is retrospective; it learns from reviewed history. This is why it cannot replace a check that the instrument detects known failure classes in the current execution batch.

A calibration plot can be seductive because it seems to reduce trust to geometry. In a safety-critical use, one rare failure class may dominate the practical significance of a small deviation. Managers should read the plot together with risk distribution, labels, uncertainty and the underlying quality contract. A technically attractive average may conceal unacceptable blind spots if the population being plotted is not the one whose failures matter.

## 10.11 Judge Drift changes the meaning of historical evidence

Judge Drift is a change in the Judge's behaviour relative to a reference point over time. It is distinct from Semantic Regression in the AI system under test. Aster's answers may become less faithful while the Judge remains stable; alternatively, Aster may remain unchanged while a Judge version starts rating answers more generously. If the team monitors only aggregated product scores, those situations can look similar. Separating subject evidence from assessment-instrument evidence is therefore essential to diagnosis.

A nominally identical Judge identifier does not necessarily guarantee identical underlying behaviour when a provider updates a model behind an endpoint or when the prompt delivery environment changes. Where configuration changes are declared, AQEF treats the changed configuration as a different Judge needing its own Admission. Where a hidden change is suspected, repeated reference comparisons and control evidence help investigators test whether the instrument's behaviour shifted.

Aster could show an apparent improvement in release reports after the Judge starts approving answers that previously failed. Management may welcome the green trend, but the finding is ambiguous until old and new Judge behaviour are compared on a stable reference population. The source of the improvement could be a product fix, a changed risk mix or an Oracle defect. Evidence from the correct layer is needed before choosing a remedy.

Drift monitoring is not the same as retesting the product. The Project should distinguish which configuration, reference version and time window each observation covers. This is also why a change to the Reference Set requires care: if both the measurement instrument and its benchmark change simultaneously, the observed difference cannot be attributed to one cause without further analysis.

The specification’s best practices turn this into a planning point: prepare for a change of the Judge’s model. The first two sentences of that practice read:

> “A changed model is a different Judge and needs its own admission (Volume VI), so a change you did not plan for can block every Gate that requires admitted Judges until the new one is admitted. Name a dated model version in the Judge's configuration, not an alias whose meaning the provider can change.” — AQEF 1.0-CR2, Appendix I §I.2, Prepare for a change of the Judge’s model.

The same practice continues with three further habits. Keep Reference Set items and Seeded Controls in reserve, so that a successor can be admitted at once. Where a provider announces that a version will be retired, admit its successor while the current version is still in use, and switch only then. Count how many configurations were tried against the same Reference Set version: when many are tried, one may reach the threshold by chance, and the count tells a reviewer how much an admission rests on.

## 10.12 Seeded Controls test whether the instrument works now

Seeded Controls serve a different reliability purpose. A defect control embeds a known problem of a declared class and asks whether the Judge detects it; a clean control is known to lack that problem and checks for a false alarm. The capability examines whether the Oracle is qualified for particular failure classes in a particular run. It is not an arbitrary extra set of cases added to product pass-rate statistics: these Results assess the instrument and are excluded from ordinary subject Aggregation.

In Aster, a seeded example might deliberately contain an unsupported refund exception in fixed Evidence. A Judge that misses the planted defect has not thereby proved that the live AI product failed a different Scenario. Instead the miss raises doubt about the Judge's ability to evaluate the affected class in that run. The response is to preserve the evidence of instrument failure and apply the specified qualification and result-actionability rules rather than retroactively converting every product case into fail.

Calibration, by contrast, might reveal overconfidence only after many reviewed Results accumulate. Admission might show the Judge passed a reference threshold weeks ago. Seeded Controls ask whether it still recognises known failures today under the conditions of the run. The mechanisms complement one another precisely because their time horizons differ. Strong historical evidence cannot guarantee current operational readiness, and a single current control cannot prove broad calibration.

The finer mechanics of missed controls, requalification and reassessment belong in Chapter 11. The essential message here is that reliability of the measuring instrument must be kept separate from quality of the measured product. Good engineering does not improve product metrics by hiding instrument defects, and it does not blame the product for every failure in its testing apparatus.

## 10.13 An Aster case study: the Judge that became too forgiving

Imagine an Aster release candidate that begins generating several plausible but unsupported promises about partial refunds. The product team sees mostly passing semantic Results and assumes the new prompt reduced policy errors. A Human Reviewer, checking a few contested examples, notices that the explanations are polished but unsupported. The first hypothesis is a product regression; the second is a Judge that has lost sensitivity to the relevant defect class. The recorded Evidence should allow those hypotheses to be tested separately.

The team examines the Judge configuration and its current Admission. The configuration has not been declared changed, but the last accepted Admission relied on a reference population with few unsupported-action claims. The agreement was above the Project's threshold on that population. This remains a meaningful historical fact; it simply may not provide strong coverage of the newly important failure mode. An engineer should not describe the original Admission as worthless, nor as proof that every future failure class is covered.

Next the team uses independent Human Reviewer verdicts for a targeted reference set. The Judge disagrees on several cases, and a new accepted Admission for the configuration falls below the declared threshold. Under AQEF this record makes the configuration not admitted; the earlier admitted state does not remain available as a convenient substitute. If the relevant Gate requires admitted Judges, results from that configuration are blocking for the stated admission reason. The team can still preserve the product Conversations and seek sound reassessment under the applicable resolution rules.

Finally, the team compares historical Confidence with reviewed correctness. It finds that the Judge became especially overconfident on unsupported promises. That is calibration evidence; it does not replace the Admission outcome, and it does not itself decide whether every affected Aster response failed. The investigation separates four records: what Aster said, what the Judge said, what the human reference establishes, and what the release governance now permits. The separation is the practical value of the AQEF reliability model.

## 10.14 Choosing thresholds without pretending AQEF chose them

AQEF requires explicit Admission evidence but does not choose the same threshold for every Project. That is appropriate because the consequences of errors differ. A Judge used to triage routine FAQ quality may have a different acceptable risk profile from a Judge whose verdicts influence authorisation of customer refunds. The Project must decide what it can tolerate and express that decision, rather than attributing an unsupported threshold to the framework.

The selected chance-corrected statistic must also be named and suitable for the reference scheme. A small or severely imbalanced Reference Set may not support stable interpretation of every measure. The specification requires a value and an identifiable method, while the engineering responsibility remains to choose a measure that makes sense. The existence of a computed statistic should not end the discussion about the population, adjudication and criticality of errors.

Reference quality and threshold severity cannot substitute for one another. A very strict threshold applied to unrepresentative data might still admit a Judge that misses the most dangerous failures. A moderate threshold on a carefully designed set might provide different, more relevant information. The correct comparison depends on the risk and decision purpose. A numerical gate without a defensible sampling rationale is precise in its arithmetic but weak in its claim.

A management review should therefore hear both the implementation-level answer and the project-level judgment: was the Admission record produced and interpreted according to AQEF, and is the chosen reference and threshold adequate for the intended decision? The first is a Conformance-related question; the second remains a responsibility of risk governance. Treating them as one invites false certainty.

## 10.15 History, accountability and the limits of the claim

Reliability claims should identify their object and time. “This Judge is admitted” is shorthand for a stronger, more exact statement: this identified configuration's latest accepted Admission record, against this Reference Set version and the Project's stated threshold, records admitted status. Changing a prompt or model changes the identity that has to be assessed. A later non-admitted record changes the current state without erasing the earlier one.

A reference comparison can establish agreement on known labelled cases, not omniscience. A calibration analysis can reveal that Confidence behaves poorly over a population, not that every future verdict can be corrected by multiplying by a constant. A seeded control can reveal a current failure of an instrument for a particular class, not the correctness of the measured product. All three claims are valuable when their limits are preserved.

This chapter closes the conceptual transition from using an Oracle to qualifying one. The next chapter will investigate Seeded Controls as deliberate tests of the instrument, including positive and clean controls, invalidation and requalification. Chapter 12 will examine panels of Judges and why more votes are not automatically more independence. These topics extend the same principle: evaluation infrastructure must be assessed and governed rather than trusted merely because it produces formal-looking Results.

For Aster Support AI, confidence in release evidence comes from a traceable relationship between the quality criteria, the observed subject response, the instrument's demonstrated scope and the rules governing its use. The objective is not to eliminate uncertainty. It is to stop uncertainty from becoming an invisible assumption in a green dashboard.

## 10.16 When a Reference Set is changed

A reference collection is not an eternal truth source. Policies are amended, new failure modes become important and earlier labels may be discovered to rest on incomplete evidence. A responsible Project may need a different Reference Set version. However, the reasons for revising it should be explicit, because changing the measurement population can change observed agreement even when the Judge itself remains identical. Without this separation, a team may describe a tougher benchmark as regression in the instrument, or a newly easier benchmark as evidence of an improved Judge.

Consider Aster when its refund service expands into a new region. A reference collection designed around one country's policies might be accurate for its earlier purpose and insufficient for the new one. Adding regional policy conflicts changes what the Reference Set represents. A comparison based on the same Judge and the new reference is useful, but it answers a different sampling question from the earlier Admission. The investigator should preserve both versions and their contents, not revise old labels in place and call the results directly comparable.

There is also a distinction between correcting a genuinely wrong label and adapting a benchmark to the instrument. If a reviewer discovers that an item referred to an obsolete policy, correction may be justified, with an auditable reason. If the proposed change occurs merely because a Judge disagreed, it violates the spirit of reference independence. The recommendation that reference labels should not be updated based on Judge performance exists precisely to prevent assessment from becoming self-certification under a new name.

A new reference population can make Admission more representative while also changing how its statistic behaves. The raw agreement, class distribution and chance-corrected value should be read as a set. Thresholds chosen for an earlier population should not be transported uncritically to a different label scheme or risk distribution. The framework requires explicit records and leaves Project risk judgment to the decision-makers, not to the metric alone.

## 10.17 Difficult cases: ambiguous labels, non-computable values and missing evidence

Reliability analysis must sometimes acknowledge that the evidence is not capable of supporting a single clean numerical conclusion. A Reference Set may contain ambiguous policy language, a small number of rare defect cases or a label distribution that makes a chosen agreement measure difficult to interpret. Those conditions should be described rather than concealed. AQEF's Appendix C defines the fields and validation requirements of an Admission record; a textbook should not invent a convenient null score, an arbitrary substitute coefficient or an undocumented calculation when the chosen measure cannot be computed as intended.

The practical response is to investigate the cause of non-computability. Are there too few label categories represented? Have the labels been resolved into the intended scheme? Was a selected statistic appropriate for the observed distribution? Did the Reference Set version actually contain the items that the Admission report says were scored? Such questions are methodological, not programming exercises. Their purpose is to ensure that a numerical admission decision can be interpreted consistently by another reviewer.

Aster provides a clear example. Imagine a set in which all reviewers labelled every policy explanation pass. Some chance-corrected agreement measures become degenerate in such a population, regardless of whether a Judge also always predicts pass. The engineering finding is not that the Judge has demonstrated excellent ability to detect unsafe explanations; the set simply did not furnish the necessary contrast. A better reference design should deliberately include meaningful error classes and independent evidence about them rather than papering over an undefined mathematical situation.

An undefined chance-corrected measure is represented by the explicit value `not_computed`, never by null; the Admission record must indicate that the Judge configuration is not admitted. This is different from an unfinished human reference label: an unlabelled item is not a valid ground-truth verdict to score as either correct or incorrect. Aster’s team must establish the Reference Set basis before interpreting its agreement statistics.

One must also distinguish a missing reference verdict from a disagreement. If a human reviewer has not completed an item, there is no established correct label against which the Judge can be scored. Treating the unfinished item as a pass would inflate the population; treating it as a fail would confuse incomplete ground truth with demonstrated product error. A review workflow should identify and resolve that state before the item contributes to the claimed Admission basis. The lesson is the same as in Chapter 9: lack of an instrument verdict is not a verdict against the subject.

The leadership implication is that quality indicators should be explained in words alongside their values. A Review Board needs to know how broad the Reference Set is, which cases are contested, whether the agreement calculation is defined, and whether the latest accepted record actually applies to the configuration used in the release. A number stripped of these facts can be technically well formatted and substantively misleading. Reliable governance depends on knowing what the number did and did not measure.

## Engineering Reflection

A Judge has 94 percent raw agreement on an Aster Reference Set, yet nearly all its reference items are labelled pass. Which information must be inspected before concluding the Judge is reliable for unsupported-refund claims?

An Aster Judge was admitted last month but the team has since changed its assessment prompt. What evidence is required before the revised configuration contributes to a Gate that requires admitted Judges? Explain why merely copying the earlier admission is insufficient.

## Common Misconceptions

**1. High Confidence proves a correct verdict.** Confidence is the Judge's uncertainty statement; correctness needs independent comparison.

**2. Raw agreement alone proves Admission quality.** Label imbalance can inflate raw agreement, which is why AQEF requires the distribution and a named chance-corrected measure.

**3. Admission stays valid forever.** Current status follows the latest accepted record for the identified configuration, and a failed newer Admission withdraws the earlier one.

**4. Calibration is another name for Admission.** Admission compares verdicts to reference labels for eligibility; Calibration studies whether claimed Confidence tracks actual correctness over history.

**5. A missed Seeded Control proves the AI product failed.** A control tests the Oracle's ability to detect a known defect class; its miss is an instrument-quality finding.

6. “We calibrated the Judge against our labelled development cases, so it is reliable.” That activity is tuning; its exposed cases do not replace independent Admission evidence or historical Confidence Calibration.

7. “The variant that agreed on one more case is necessarily the better Judge.” One result in 20 changes raw agreement by five percentage points, and a small working set cannot establish the independently tested Admission threshold.

## Chapter Summary

An automated Judge is part of the measurement apparatus and requires evidence of its own reliability.

A Reference Set supplies human-established verdicts against which the Judge's results can be compared; independent review and recorded arbitration help protect its integrity.

Raw agreement can be misleading on imbalanced data, so Admission requires distribution information and a named chance-corrected measure.

Admission attaches to a particular Judge configuration; the latest accepted record governs admitted status without erasing history.

A Project may configure Gates to require admitted Judges, while Reports identify non-admitted Judges in scope.

Calibration evaluates the relationship between reported Confidence and observed correctness over time; AQEF does not prescribe a universal calibration formula.

Judge Drift and Seeded Controls address distinct temporal and failure-class questions and cannot substitute for Admission.

Reliable release claims depend on the exact reference, configuration, assessment history and applicable governance rule.

Tuning can improve agreement on development cases; only independent Admission determines whether the frozen configuration agrees sufficiently under the Project’s declared threshold.

## Review Questions

1. Why can two Judges with the same raw agreement provide different evidence about their ability to detect high-risk failures?

2. How does independent human arbitration improve a Reference Set, and what would be lost if labels were revised to match the Judge?

3. What is the difference between agreement corrected for chance and a Judge's own Confidence?

4. Describe why a Judge that passes Admission on a narrow reference population might remain a risky choice for Aster's financial actions.

5. What happens when a later accepted Admission record fails the threshold after an earlier one passed?

6. How should a Project treat a Judge after its model, prompt or assessment criteria change?

7. Under what circumstance does an unadmitted Judge become a recorded reason that a Quality Gate cannot pass?

8. Why does Calibration need many historical comparisons, and what kind of current failure can it miss?

9. Compare the evidence furnished by Admission, Calibration and one Seeded Control result.

10. Propose a defensible investigation when Aster's reported semantic scores improve but independent reviewers find more unsupported claims.

11. A team revises a Judge until it agrees on 18 of 20 labelled working examples. What does the 90% score show, and what evidence must be gathered before its verdict is relied on by a Gate that requires admitted Judges?

12. A fresh 60-item Reference Set has 41 human-pass cases and 19 human-fail cases. The Judge returns pass on 35 of the human-pass cases and 5 of the human-fail cases. Calculate raw agreement, chance agreement and Cohen’s κ. If the Project predeclared a κ threshold of 0.70, what is its Admission outcome?

## Sources

1. AQEF 1.0-CR2, Volume VI — Judge Engine: Confidence, Admission, Calibration, Human Review and Judge Drift.

2. AQEF 1.0-CR2, Volume II — Human Reviewer and reference designations.

3. AQEF 1.0-CR2, Volume VII — Quality Contracts and Confidence thresholds.

4. AQEF 1.0-CR2, Volume VIII — Seeded Controls and reference integrity recommendations.

5. AQEF 1.0-CR2, Appendix A §A.10 — Quality Gate option require_admitted_judges.

6. AQEF 1.0-CR2, Appendix C §C.3 — Admission records and status resolution.

7. AQEF 1.0-CR2, Volume XI — Reports and Judge admission visibility.

8. AQEF Measurement Guide 1.6, Part 6 — choosing and admitting a Judge.
