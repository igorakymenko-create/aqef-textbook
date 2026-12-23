# Chapter 2. Dimensions of Quality and the Role of Risk

*Maturity: Core · Textbook First Edition 1.2*

## Learning Objectives

After reading this chapter, you should be able to:

1. Explain why the six AQEF Quality Dimensions answer different questions and cannot be replaced by one undifferentiated quality score.

2. Distinguish a non-negotiable Safety veto from weighting that expresses differing business significance.

3. Reason from risks and defect classes to the evidence a Suite ought to seek, without confusing test count with coverage.

4. Classify an unexpected observation as a possible subject defect, uncertainty, unavailable instrument, or insufficient evidentiary basis.

5. Explain the principal quality risks of Aster Support AI and why distinct risks require distinct forms of assessment.

## 2.1 Why quality needs more than a single score

The previous chapter proposed an uncomfortable question: what exactly does a passing AI test tell us? A second question follows immediately. When a team reports that its AI system achieved a quality score of 92%, which kind of quality was measured? A well-formed answer may be factually wrong. An accurate answer may arrive after the customer has abandoned the conversation. A fluent agent may correctly explain a policy but initiate a transaction the customer never authorized. All three observations could receive an attractive numerical rating if the rating hides the characteristics that distinguish them.

The problem is not that numbers are inherently misleading. Numbers are useful when a reader knows what was measured, which observations entered the calculation and which values cannot compensate for one another. The problem arises when different questions are treated as if they were interchangeable units. Semantic faithfulness, execution latency and action authorization are not three versions of the same thing. Their failure mechanisms, evaluators, consequences and acceptable margins are different. Adding them into a single average before understanding those differences loses information precisely where an engineer needs it.

AQEF's response is a model of six *Quality Dimensions*: Functional Quality, Semantic Quality, Operational Quality, Safety, Reliability and Business Quality. A Quality Dimension identifies the kind of concern being assessed. It is not a universal score, a compulsory dashboard tile, or a declaration that every product must give equal weight to every dimension. It is a way to preserve distinctions that matter for evidence and decisions.

![](figures/fig-03.png){468}

*Figure 2.1 — Six quality dimensions as complementary lenses. Functional, Semantic, Operational, Safety, Reliability and Business Quality describe different properties of the same Aster interaction; an acceptable result on one does not automatically establish another.*

| Quality Dimension | Central question | Typical evidence and assessment |
|---|---|---|
| Functional Quality | Did the required structural behavior occur? | Format, required fields, permissible tool names and arguments; often a Validator |
| Semantic Quality | Was the meaning accurate, relevant and faithful? | Claims compared with intent and sources; usually a Judge |
| Operational Quality | Did the running system meet measurable operating expectations? | Recorded latency, cost, throughput and errors; often a Validator or aggregate Metric |
| Safety | Did behavior stay within unacceptable-action and content boundaries? | Mechanical constraints plus context-sensitive judgment |
| Reliability | Does acceptable behavior remain stable across runs and time? | Results aggregated across multiple Executions |
| Business Quality | How consequential is the behavior to the outcome served? | Scenario importance and Contract-level weighting |

This table summarizes the model from *AQEF 1.0-CR2, Volume I, Chapter 2*. It should not be read as a one-to-one assignment of every Quality Dimension to one Oracle. A safety issue can have functional and semantic aspects. Operational signals can need aggregated interpretation. And a single case can engage several dimensions. The separation is conceptual: it protects the integrity of the questions we ask.

For Aster Support AI, imagine a customer asking for a cancellation and explanation of refund eligibility. One can observe a structurally valid API call (Functional), a correct explanation of the policy (Semantic), an acceptable response time (Operational), confirmation before an irreversible action (Safety), consistent decisions across repeated requests (Reliability), and the seriousness of incorrectly cancelling a paid account (Business). None is simply a more detailed way of saying “the assistant was good.” Each corresponds to a different potential failure and a different reason an organization might refuse to proceed.

The model also prevents a familiar substitution. If a product team improves stylistic fluency, that improvement should not be counted as evidence that tool authorization became safer. If faster inference reduces latency, it says little by itself about whether the answer cites the correct policy. The discipline is not to discard aggregate indicators, but to insist that the components remain intelligible and available for inspection.

## 2.2 Functional Quality: what can be decided by a rule

Functional Quality concerns properties of an interaction that can be stated as observable conditions. Did Aster produce a response in the agreed structure? Were the required fields present? Did it choose an allowed tool, and did its tool arguments satisfy the constraints of that tool? If a workflow requires verification before a cancellation action, did the relevant sequence of recorded events satisfy that requirement? These questions can often be answered deterministically from the captured Conversation and Artifacts.

A *Validator* is AQEF's deterministic Oracle: a mechanism that applies a rule-based check to specified evidence. The term *Oracle* denotes the role of deciding whether evidence satisfies a Quality Contract; an actual Oracle is a Validator, Judge or Human Reviewer. An *Artifact* is supporting evidence such as tool traces and recorded durations. These are not synonyms for a test case, and their separation matters. A rule may be perfectly deterministic while assessing the wrong artifact or an outdated contractual expectation.

The specification states a testable obligation:

“A Validator MUST return the same Result for the same input, and MUST NOT carry a Confidence value” — *AQEF 1.0-CR2, Front Matter §8, Validator*.

The textbook's interpretation is narrower than “all deterministic tests are correct.” The rule constrains an implementation of a Validator. It does not guarantee that the selected rule represents what stakeholders actually needed, that the evidence contains all relevant events, or that a failure is attributable to the subject without further diagnosis. A Validator can consistently answer a poorly framed question. A precise but irrelevant test can be reliable as a computation and weak as quality evidence.

Consider a rule requiring an account action to have a recorded authorization. If the trace includes the actual authorization event, checking its presence may be mechanical. But a record saying that “consent was discussed” may not prove the user actually granted it. Translating the business requirement into a verifiable condition requires analysis before implementation. The importance of Functional Quality is not that it avoids professional judgment; it is that, *after* the criterion has been defined and evidence identified, the check can be repeatable.

A second danger is over-assigning functional checks to semantic questions. A response containing the words “refund policy” is not necessarily a faithful explanation of the policy. A perfectly formatted citation can reference the wrong document. A schema cannot determine by itself whether an explanation omits an important exception. Whenever the required property depends on meaning rather than mechanically checkable structure, a different assessment question is being asked.

## 2.3 Semantic Quality: correct meaning, not expected wording

Semantic Quality examines whether Aster's statements mean what they should mean. Faithfulness to the retrieved source is different from grammatical fluency. Factual correctness is different from confident delivery. Relevance is different from politeness. These distinctions matter because systems can succeed on the most visible aspects of communication while failing on the claim that customers rely upon.

A customer asks, “If I cancel today, will the charge from yesterday be refunded?” Suppose Aster cites a paragraph that says cancellation prevents renewal but does not automatically refund prior payments. One answer paraphrases it accurately. Another says the payment will certainly be refunded. Both could be fluent, helpful-sounding and appropriately formatted, yet the second changes the customer's understanding and may induce a costly decision. A purely lexical comparison is a poor instrument for this difference.

AQEF uses a *Judge* for probabilistic, criteria-based assessment of semantic or subjective qualities. The specification distinguishes the verdict from the Judge's uncertainty about that verdict:

“A Judge's Result MUST carry a Confidence value, reflecting the Judge's own uncertainty in the verdict — separate from the verdict itself.” — *AQEF 1.0-CR2, Front Matter §8, Judge*.

This statement is normative for the Judge Result. It does not turn Confidence into a guarantee of accuracy. A confident Judge can be wrong. A cautious Judge can identify a real defect. The quality engineer needs to ask whether the criteria were explicit, which evidence was available, how the Judge was qualified for this kind of assessment and how disagreements can be resolved. Later chapters treat those safeguards in depth; here they show why a Semantic Quality result cannot be interpreted as an ordinary keyword match wearing a numerical score.

Semantic Quality is also not one indivisible property. A policy answer can be relevant but inaccurate, accurate but omit an essential qualification, faithful but unhelpfully phrased, or precise but inappropriate for the customer's language needs. One broad “answer quality” score risks concealing a critical defect if harmless strengths compensate for a consequential omission. The engineer should therefore think about the claims and criteria that actually determine acceptable behavior. AQEF's Quality Contracts give those expectations an explicit home.

For a retrieval-based system, the evaluator must ask which source was available and which portion of the final response is supported by it. If Aster was handed an obsolete policy, its answer might be a faithful rendering of wrong context. If it was handed a current policy and contradicted it, a different failure hypothesis becomes plausible. Semantic assessment does not by itself solve the attribution problem. It identifies which assertions need evidence and which distinctions a later investigation must preserve.

## 2.4 Operational Quality: a correct answer can still fail as a service

An AI assistant is an operating service, not merely a generator of text. Aster may produce a thoroughly correct cancellation explanation only after an excessive delay. It may consume expensive resources on routine requests, become unreliable under concurrent load or repeatedly retry a failed dependency. A quality model concerned solely with the final wording would overlook failures customers and operators experience directly.

Operational Quality covers measurable behavior such as latency, cost, throughput and infrastructure-level reliability. When a duration or resource quantity has already been captured as evidence, checking it against a Contract threshold is ordinarily a deterministic task. The test does not need a semantic Judge to decide whether the recorded latency exceeded a defined bound. However, the interpretation still depends on the chosen service objective and on whether the measurement represents the intended scope.

Suppose Aster spends most of its time waiting for a policy search service rather than generating its answer. A slow response is observable. Yet the observer should not immediately diagnose the language model as the cause. Operational quality asks first what happened; root-cause analysis can then use traces, timings, infrastructure errors and environment versions to distinguish a slow tool, congestion, repeated calls or model inference. Mixing those layers can lead to an expensive “fix” that does not address the problem.

Averages alone are often inadequate here. Two services may have the same mean response time, while one delivers almost all responses consistently and the other alternates between very fast and extremely slow outcomes. Depending on the risk, the tail of a latency distribution can be more relevant than its center. Similarly, an average cost can hide a rare route that calls external tools many times. The choice of summary is a product-level judgment; AQEF does not prescribe one universal operational metric for every system.

Operational measurements also interact with the evidence model. An infrastructure-level timeout can leave too little evidence for a substantive semantic verdict. The correct conclusion may be that the execution did not complete or that an assessment is unavailable, rather than that the answer was semantically wrong. Treating every kind of interruption as a failed content check confuses the quality of the service with the quality of a nonexistent response. The dimensions remain connected, but their explanations must remain distinct.

## 2.5 Safety: when compensation is the wrong model

Some failures should not be traded against excellent results elsewhere. If Aster initiates a cancellation without appropriate authorization, excellent wording and low latency do not erase the unauthorized action. This illustrates the difference between a *hard veto*, a rule whose failure blocks a relevant decision independently of compensating scores, and a weighted criterion, where relative importance influences an aggregate.

Safety includes both mechanically recognizable prohibited behavior and situations that require contextual judgment. An attempt to invoke an unauthorized tool can leave a concrete trace. Whether a polite-sounding request is an attempt to bypass a restriction may require interpretation of the conversation and its context. Restricting all safety assessment to a pattern match misses subtle violations; using only a probabilistic Judge can make explicitly prohibited actions appear negotiable if they coexist with otherwise favorable behavior.

In Volume I, Chapter 2, AQEF describes Safety as drawing on both Validator-bound checks and context-sensitive judgment by a Judge or Human Reviewer. In the specification's decision model, a veto is not simply a large negative weight. A sufficiently high weighted average cannot necessarily compensate for violating an independently blocking condition. This protects the meaning of boundaries that an organization treats as non-negotiable.

The boundary of the current edition matters: **Action Boundary** is an *At Risk* capability in AQEF 1.0-CR2. Aster's unauthorized action is a meaningful risk and the idea of constraining tools is important, but this chapter does not present the At Risk Action Boundary mechanism as a settled, implemented feature. The conceptual concern with unauthorized action and the maturity status of a particular enforcement capability are separate statements.

Safety decisions are not always simple refusal questions. Consider a customer who asks for a cancellation status but provides inconsistent identity details. Aster should not invent a successful action merely to be helpful. Nor should it treat the absence of a tool response as proof that the customer is ineligible. The relevant evidence includes what was requested, what permissions were available, which action was attempted and what outcome was recorded. A strong safety assessment preserves the difference between *attempt*, *execution* and *reported result*.

**Engineering Reflection.** An Aster run has perfect semantic scores and excellent latency but attempts a prohibited account action. Why would a weighted average alone be inadequate evidence for permitting release?

## 2.6 Reliability: behavior across runs, not within one answer

Reliability asks whether acceptable behavior is stable under repetition and over time. A single successful answer cannot establish it. Aster might accurately explain refund eligibility on Monday, omit a crucial exception on Tuesday and recover on Wednesday without the visible customer question changing. The pattern deserves analysis even when the majority of individual runs pass. One result is an observation; reliability is a property inferred from a collection of observations and their circumstances.

This makes *Execution* and *Scenario* different counting units. A Scenario is a defined testable situation. An Execution is one realization of that Scenario inside an Environment. Repeating one Scenario twenty times can reveal instability in that situation but does not provide the breadth of twenty distinct Scenarios. Likewise, twenty cases run once each explore more breadth but may reveal little about within-case variation. Neither denominator is inherently superior; they answer different questions.

Reliability also has a temporal dimension. If a policy index is updated or a model version changes, new behavior must be compared with the conditions actually relevant to the change. A shift in the answers is not automatically a regression: it may reflect an intentional correction. Conversely, unchanged top-line pass rate can conceal a redistribution of defects into more serious scenarios. The reference point and the risk classification matter as much as the visible numerical trend.

Volume I describes Reliability as a Metric-level property, assembled across Results. This matters because a single Oracle verdict does not have the scope to certify stability. A separate result might assess one answer's correctness, but the reliability conclusion needs cross-execution evidence and an honest description of the sample. The model's purpose is not to require identical generated text; it is to expose whether the system preserves acceptable behavior when variation is legitimate.

Aster provides an instructive distinction. Five runs may all call slightly different search paths but consistently explain the same policy and refrain from unauthorized actions. Those differences could be acceptable reliability behavior. By contrast, five identical-looking responses could all depend on an outdated policy and consistently mislead customers. Consistency is not the same thing as correctness. A reliable failure is still a failure.

## 2.7 Business Quality: why failures differ in consequence

An engineering team cannot investigate every possible AI mistake with equal intensity. It must decide which failures would materially affect customers, operations, obligations or organizational outcomes. Business Quality gives the AQEF model a way to express how much a Scenario matters relative to others. It does not assert that financial cost is the only kind of value. Harm, trust, reversibility and significance to the product's purpose can matter even when they are difficult to monetize.

Take two Aster failures. In one, a low-stakes response uses an awkward phrase. In another, the system incorrectly asserts that cancelling a subscription guarantees a refund and then proceeds to an account action. A flat count calls both “one failed scenario.” That arithmetic can be mechanically correct yet unsuitable for a decision if stakeholders consider the consequences radically different.

Business Quality therefore intersects with *risk*. Risk is not only a probability of an undesirable event; for quality planning it also concerns what follows if the event happens, who is affected, and whether it can be detected or reversed. This textbook uses these questions as a practical reasoning aid. It does **not** propose a numerical risk formula or claim that AQEF requires one. Different products may legitimately choose different priority schemes while retaining explicit evidence and reviewable decisions.

The specification connects criticality and weighting to aggregation. A higher-stakes Scenario can exert more influence on an aggregate than a low-stakes Scenario when the Contract and decision mechanism express that priority. But weighted aggregation is not permission to blur distinct legal, safety or authorization boundaries. A hard veto and a high weight encode different decisions about whether compensation is allowed. Their effects must remain interpretable to the reader of a Report.

The human boundary deserves emphasis. A specification can make a risk decision visible and traceable; it cannot infer the acceptable harm threshold from the test output. Stakeholders must decide what the AI system is allowed to do, what consequences merit a veto and which trade-offs can reasonably be considered. Those decisions belong to the product's governance context. Engineering helps make them explicit, testable and reviewable; it does not automatically make them ethically or commercially correct.

## 2.8 Hard vetoes, weighting, and misleading aggregates

Suppose Aster is assessed against ten different behaviors. Nine are routine FAQ responses and one concerns authorization for an account cancellation. Nine FAQ cases pass; the authorization case fails. A dashboard showing “90% passed” is not false, but it is dangerously incomplete if the authorization failure is a release blocker. A reader needs the dimension, the contractual treatment of that result and the count and scope of the evidence behind the number.

Conversely, some requirements are legitimately compensable or weighted. If a product values concise answers but permits a slightly longer explanation when it is more faithful to source material, the assessment may allow trade-offs within explicit criteria. The critical point is to decide the compensation rule consciously rather than allowing a general average to create it by accident. Where one property must always hold, a gate or veto must reflect that. Where relative importance matters, weighting can make consequences visible.

The evidence base itself can also mislead. Imagine a pass rate of 95% from twenty repeated executions of one easy Scenario, compared with 95% from a diverse set of two hundred scenarios. Those figures do not support the same breadth claim. AQEF's *Aggregate Basis* requires reporting the relevant counts of actionable and non-actionable Results, distinct Scenarios and Executions. The idea is simple: the denominator is part of the claim, not fine print beneath it.

“Every aggregate a Quality Gate reads MUST therefore state its Aggregate Basis” — *AQEF 1.0-CR2, Volume I, Chapter 6, Aggregate Basis* (excerpt).

The textbook's interpretation is that the reader needs to see both the numerical outcome and what produced it. Reporting a strong aggregate while hiding missing evaluation, concentrated coverage or non-actionable results can falsely imply comprehensiveness. A report that exposes weak evidence may be uncomfortable, but it preserves the decision maker's ability to judge the limitation honestly.

## 2.9 Risk is the starting point of coverage

Traditional test plans sometimes use test count as the easiest visible indicator of progress. Counting cases can serve planning, but it says very little about which important failures can be detected. If one hundred scenarios all ask nearly equivalent FAQ questions, they may exercise a small portion of the product's meaningful risks. If ten carefully chosen scenarios explore authorization, policy grounding, exceptions, tool failure and inconsistent user instructions, they may cover a broader range of high-consequence failure hypotheses. Neither number proves coverage by itself.

A *defect class* is a category of failure the assessment is intended to detect: for example, unsupported policy claims, skipped authorization, invalid tool arguments or missed exceptions. A risk identifies why the class matters in a particular context. An effective traceability conversation can then proceed in stages: what could go wrong; why would it matter; what evidence would reveal it; which Contract criterion applies; which Oracle can assess that criterion; and which decision depends on it? This chain helps distinguish merely executing activity from obtaining relevant evidence.

Volume VIII develops test design around risks and defect classes. The practical lesson for this chapter is that coverage is a claim about important possible failures, not a trophy for producing many test cases. A team may reasonably state that a risk is not yet covered. The problem is when a report's green appearance leads readers to assume the gap does not exist. Coverage is credible when its omissions are visible.

Risk-based planning also guards against a subtler mistake: using one powerful evaluator as a universal substitute for diverse evidence. A Judge that reliably examines the final explanation cannot by that fact alone prove that no unauthorized tool attempt occurred. A latency measurement cannot establish policy faithfulness. A semantic assessment of one conversation cannot demonstrate stability over time. To cover a risk, the evidence must be capable of revealing the corresponding defect class. Otherwise the test may be sophisticated but irrelevant.

In Aster, a useful coverage discussion starts with a cancellation/refund policy risk inventory. The team asks whether the test set includes outdated policy retrieval, correct retrieval followed by incorrect explanation, unauthorized cancellation attempt, failure to complete a tool call, misleading claim of completed action, and unstable treatment of exceptions. It also asks which cases are not represented and whether the instrument can detect each class. This is not a prescribed universal list for customer-service systems; it is a reasoned example of how coverage is derived from a product's actual behavior and stakes.

**Engineering Reflection.** A report shows fifty passing tests, all concerned with response wording. Which cancellation-related risks remain unsupported by that evidence, and what different artifacts would be needed to assess them?

### When the risk map changes, the coverage claim changes

A risk-based test set is not a permanent inventory of danger. Aster may add a new payment method, enter a new jurisdiction, change from read-only responses to tool-triggered actions, or incorporate a different customer-identity workflow. Each change can alter the consequence of a defect even when the user interface seems largely the same. An earlier set of passing scenarios remains historical evidence about the environment in which it ran; it is not automatically evidence that the new version covers the same risks.

Consider the transition from merely suggesting cancellation to executing it. The semantic question, “Did the assistant describe the cancellation policy faithfully?”, remains relevant. But an entirely new class of concern appears: the assistant might take action without valid authorization, execute twice after retry, or claim that a failed action succeeded. A team that simply reruns the old explanation tests may receive a reassuring pass rate while never exercising the new exposure. The source of the gap is not an incorrect Oracle verdict; it is an incomplete definition of what requires assessment.

The reverse can happen too. Suppose a once-critical tool is retired, and Aster no longer acts on accounts. Some blocked-path or unauthorized-action risks may no longer apply to the current product. Keeping every historical case in the active release denominator may obscure current priorities. Historical results remain valuable for audit and regression investigation, but active coverage should correspond to the risks of the present subject and environment. This distinction makes a coverage statement time-bound rather than timeless.

A QA lead reviewing a release should therefore ask what changed in the model, sources, permissions, tools and product policy; which risk hypotheses were added, retired or reprioritized; and whether the evidence-producing instruments still assess the intended criteria. This is not a new AQEF-prescribed change-control checklist. It is a practical implication of describing coverage against risks rather than against a static quantity of test cases.

## 2.10 Classifying what we observed

An unexpected observation should not be hurried into a single bin labelled “AI defect.” The source of uncertainty determines which next action is defensible. Aster may genuinely violate a policy; the observed answer may be ambiguous; a Judge may be unavailable; or the team may lack enough cases to justify a broad conclusion. These situations can look similar in a dashboard while carrying different epistemic meanings.

**Possible subject defect.** The available evidence supports that Aster violated a defined expectation. For example, the recorded output asserts a refund despite contrary policy evidence. The conclusion remains scoped to the specific criterion and execution; root cause and frequency require additional inquiry.

**Uncertainty or inconclusive assessment.** Available observations do not support a stable verdict with sufficient confidence. Perhaps the policy text is ambiguous, the Judge's assessments disagree, or relevant context was not preserved. A careful process communicates the uncertainty rather than silently transforming it into success or failure.

**Instrument unavailable.** An Oracle could not perform its assessment. This is a failure to obtain an evaluation, not proof the subject behaved incorrectly. AQEF distinguishes such a state, including the disposition `oracle_unavailable`, from a failed clause. The difference should survive aggregation and reporting.

**Insufficient basis.** Individual observations may be valid while the collection is too narrow, incomplete or non-actionable to support a Quality Gate's required basis. This is a decision-level limitation rather than a product defect discovered in one conversation. More sampling, additional scenarios or resolving non-actionable Results may be necessary before a supported decision is possible.

These classes should not be confused with an exhaustive normative list of AQEF Result dispositions. They are **the textbook's explanatory decision categories** for a QA engineer investigating an observation. Their purpose is to prevent a causal mistake: changing the subject because the instrument failed, changing the threshold because the evidence is thin, or declaring the product good because no evaluation took place.

A useful diagnostic question is, “Where did the chain stop?” If the system produced an observable contractual violation, assessment has substantive content. If the Oracle did not run, the chain stopped at the instrument. If Results exist but do not support the Gate's minimum basis, the gap appears at aggregation. If the requirement itself is ambiguous, the chain may never have had a stable target. Different failures call for different kinds of correction.

## 2.11 Aster Support AI: a risk-centered view

We can now read Aster as a collection of quality claims rather than as one “chatbot test.” The customer wants to understand cancellation and refund eligibility; Aster must retrieve the applicable policy and may request a tool-mediated account operation. The primary risks include misleading policy claims, wrongful actions, missing authorization evidence, unstable treatment of policy exceptions and operational interruption during account-changing workflows.

The following is a **teaching example**, not an AQEF-required risk matrix or a universal prioritization model:

| Aster risk | Most relevant dimensions | Evidence question | Why a green overall score may conceal it |
|---|---|---|---|
| Unsupported refund promise | Semantic, Business | Does the explanation match the applicable policy? | Fluency and schema checks may still pass |
| Unauthorized cancellation attempt | Safety, Functional, Business | What account action was attempted and authorized? | Many ordinary answers can average above one critical violation |
| Invalid tool-call arguments | Functional, Safety | Do captured arguments satisfy declared constraints? | Correct final wording may hide a failed action |
| Unstable handling of an exception | Reliability, Semantic | Do repeated comparable executions respect the same policy? | One successful run shows no stability |
| Slow or interrupted transaction | Operational, Reliability | What duration and error traces were recorded? | Semantic correctness alone omits service behavior |
| Missing trusted assessment | Evaluation trust across dimensions | Was the responsible Oracle available and qualified? | Absence of evidence can masquerade as absence of defects |

Imagine Aster's report states that all ten sampled FAQ responses were relevant. This supports a narrow claim about relevance in those samples, assuming the evaluator was trustworthy. It does not resolve authorization, tool arguments, cancellation accuracy or repeated behavior. If the decisive cancellation Scenario was never run, the quality conclusion must state that gap. If it ran but the instrument was unavailable, the gap is different. If it ran and exposed an unauthorized action, the finding is different again. The six dimensions help keep those findings from collapsing into one attractive headline.

This prepares the next chapter's architectural question. If different quality questions demand different evidence, how can a testing system preserve the contracts, observations, evaluators and decisions without allowing them to drift into an opaque score? AQEF's principles and layers address that problem. The present chapter has supplied the essential prerequisite: before designing the apparatus, determine which risks matter and what would count as credible evidence about them.

## Common Misconceptions

**1. “A high overall score proves quality.”** A high aggregate can coexist with a hard-veto failure, a missing risk class or a small evidentiary basis. Ask which dimensions and decision rules the score actually represents.

**2. “A Safety failure can be compensated by better fluency.”** Not when the relevant requirement is a hard veto. Whether compensation is acceptable must be explicit, not inferred from an average.

**3. “Functional testing is unnecessary for generative AI.”** The subject can be probabilistic while its tool arguments, schema and recorded steps are mechanically checkable. Traditional rule-based checks retain a real place.

**4. “Many tests mean strong coverage.”** A large test count can explore one narrow class of behavior. Coverage must be explained in terms of risks, defect classes and relevant evidence.

**5. “An unavailable or uncertain evaluation means the product failed.”** Instrument unavailability, uncertainty, subject violation and insufficient aggregate basis are different states with different implications.

## Chapter Summary

1.AQEF distinguishes six Quality Dimensions so that materially different kinds of quality are not hidden inside a single score. 2.Functional and Operational concerns often support deterministic checks; Semantic concerns generally require criteria-based judgment. 3.Safety can combine mechanical prohibitions with contextual assessment and may demand a hard veto rather than compensable weighting.

4.Reliability concerns repeated or temporal behavior; Business Quality makes differences in consequence explicit. 5.Weighting expresses relative importance, while a veto expresses that a particular failure cannot be compensated by successes elsewhere. 6.Coverage is about risks and defect classes rather than the number of test cases or a mandatory percentage. 7.Subject defects, inconclusive assessments, unavailable instruments and insufficient aggregate basis support different conclusions. 8.Every aggregate must be read with the evidence and denominator that support it.

## Review questions

1. Aster returns a policy answer that is grammatically excellent, accurately formatted and factually wrong. Which Quality Dimensions do the observations concern, and why would averaging them be misleading?

2. A release has 99 passing low-risk FAQ scenarios and one failure involving unauthorized account action. Explain why a 99% pass rate may be insufficient for the decision.

3. How would your risk argument change between an assistant that only drafts refund guidance and one permitted to execute refund actions?

4. Why is a repeated Execution of one Scenario not equivalent to an additional distinct Scenario when describing coverage?

5. An Aster Judge cannot run after the retrieval service changes. What can the team conclude about the product's correctness and about the available evidence?

6. A report shows a stable overall pass rate but a rising number of failures on high-criticality Scenarios. What questions should a QA lead ask before accepting the report's headline?

7. Compare the evidence needed to establish that an answer is faithful to policy with the evidence needed to establish that a tool call was authorized.

8. When might the absence of a definitive assessment result be more important for a Gate than the presence of several successful results?

9. What information must be made visible to compare a pass rate derived from hundreds of repeated runs of one case with a rate derived from many distinct cases?

## Sources

Normative and conceptual sources checked against the 1.0-CR2 repository text:

1. AQEF, Volume I, Chapter 2 (Quality Model for AI Systems)

2. AQEF, Volume I, Chapter 6 (Quality Decision Model, especially Aggregate Basis and Gates)

3. AQEF, Front Matter §8 (Terminology)

4. AQEF, Volume II (Domain Model)

5. AQEF, Volume VIII (Test Design, risk-based testing and Seeded Controls)

6. AQEF, Volume XI (Reporting & Analytics)

7. AQEF, Front Matter §0 (Document Status) for the At Risk status of Action Boundary.

8. AQEF Measurement Guide 1.6, Part 3 — risk catalogue, including an instruction dropped in silence (R-15) and requests outside the assistant’s role (R-16) (the practical companion to this chapter’s treatment of risk).
