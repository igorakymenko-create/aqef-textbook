# Chapter 1. Why AI Systems Need a Different Approach to Quality

*Maturity: Conceptual · Textbook First Edition 1.2*

*Textbook edition: First Edition 1.2 · Based on AQEF 1.0-CR2 (December 2026)*

## Learning Objectives

By the end of this chapter, the reader should be able to:

1. Explain why the same AI request may have several acceptable responses without concluding that correctness is arbitrary.

2. Distinguish variation in the AI system from changes in its environment or the process used to assess it.

3. Separate defects in the subject being tested from failures or uncertainty in the instrument assessing that subject.

4. Explain why an isolated passing verdict is weaker than a traceable body of evidence.

5. Describe the central problem AQEF addresses and the boundaries of what the specification does not decide.

## 1.1 A familiar testing instinct meets an unfamiliar subject

A quality engineer receives a request: verify that an assistant correctly answers a customer asking how to cancel a subscription. The expected answer seems simple. It should explain the cancellation policy, state the relevant steps and avoid promising a refund that the policy does not offer. Yet the response can meet these expectations in many ways. One version may open with the steps. Another may first clarify which subscription the customer has. A third may briefly cite the policy before offering the appropriate account action. The wording differs; the quality question remains the same.

Traditional testing has long dealt with variable inputs, asynchronous behavior, changing data, human interfaces and complex business rules. It would be misleading to say that older software testing assumes every execution always returns the same bytes. Its established techniques include properties, invariants, equivalence classes, boundaries and explicit tolerances. The difficulty here is more specific: for a substantial portion of generative AI behavior, the intended property concerns meaning, relevance and contextual appropriateness. It cannot necessarily be determined by comparing output with one expected string or by applying one simple structural rule.

Consider two answers to the same question. One says, “You can cancel from Account Settings; cancellation takes effect at the end of the current billing period.” Another says, “Open your account settings and choose Cancel. Your access continues until the billing period ends.” Suppose both statements are supported by the same policy. An exact-text check could reject the second, even though the difference is merely expression. That does not make exact matching bad. Exact matching remains appropriate for a fixed identifier, a legally prescribed label or a particular machine-readable field. The mistake is to mistake one appropriate technique for a universal definition of correctness.

The opposite reaction is equally problematic. A tester might say that because wording varies, every plausible-looking response should be accepted. This confuses freedom of expression with freedom from obligations. An assistant may paraphrase, but it must not invent refund rights. It may choose a different conversational route, but it must not perform an unauthorized action. Meaningful variability is compatible with strict boundaries.

![](figures/fig-01.png){468}

The first step in AI quality engineering, therefore, is not to replace every familiar test with a model-based judge. It is to identify which aspects of behavior admit mechanical verification and which require evaluation of meaning. The two kinds of checks can coexist. A response can be structurally valid and semantically misleading, or semantically accurate and unusable because the receiving system cannot parse it. A complete account of quality must be able to explain both situations.

This chapter is about the intellectual problem beneath those checks. Later chapters give names to the different quality dimensions, formalize the expectations in Quality Contracts and describe the instruments that evaluate Evidence. Here, the important insight is that a test result is an observation mediated by a method. It is not direct access to truth.

### The expectation behind an expected result

Whenever a test says “expected,” it quietly answers three questions. What behavior matters? What variation is acceptable? Who or what can decide whether the observed behavior falls within the acceptable range? For a numeric calculation, the answers may be straightforward: a formula defines the value, a tolerance defines allowable rounding and an exact calculation checks the result. For a customer-support answer, the first question may require a policy owner, the second requires a description of acceptable meanings and the third requires an evaluator competent to interpret those meanings.

Without such separation, the test can fail for the wrong reason. A formatting change is labelled a product defect; an invented claim is overlooked because it contains the expected keywords; or a check reports success despite being unable to inspect the retrieved policy. These are not variations of one error. They are failures in different places: the subject, the test definition and the evaluation instrument.

The useful question is not, “Can this AI response be tested?” It is, “What evidence would justify this particular quality claim, and what would make that evidence untrustworthy?” That question begins the shift from checking an output to governing a quality claim.

## 1.2 One request, more than one possible outcome

The expression *probabilistic subject* is central to AQEF. A subject is the AI system whose behavior is being assessed. Probabilistic does not mean random in the everyday sense of meaningless or uncontrollable. It means that a repeated request may legitimately produce different observable outcomes. The explanation may involve sampling, context, changed retrieval material, model updates or the routes an agent chooses. Some of those factors are intrinsic to inference; others are properties of the wider system. A quality engineer needs to distinguish them rather than placing every difference under one broad label of AI unpredictability.

Imagine asking an assistant to summarize an internal policy. In one execution it returns three concise points. In another it returns four points, separating exceptions from the main policy. Both may be faithful to the source. If the expected result is a fixed three-item list, the second is rejected for a superficial difference. If the expectation is merely “a sensible summary,” both are accepted without a credible check of omitted exceptions. The meaningful standard must describe the essential content, prohibited claims and permissible compression of information.

Variability has more than one face. *Surface variation* changes words and ordering without changing the meaning. *Substantive variation* changes which facts, qualifications or actions appear. *Context variation* arises when the system is provided different information, even though the user's question looks identical. *Execution variation* arises in workflows with tools, retries, different branches and intermediate decisions. These categories are an explanatory aid in this textbook, not a new AQEF classification or a list of conformance requirements.

![](figures/fig-02.png){468}

**Table 1.1 — Four useful kinds of variation (textbook classification, not AQEF requirements)**

| Type | What changes | Example in Aster | What the reviewer must ask |
|---|---|---|---|
| Surface variation | Wording, order, formatting | Two equivalent explanations of a refund exception | Did meaning or obligation change? |
| Substantive variation | Facts, omissions, conclusions | One answer excludes the exception entirely | Is any material claim inaccurate or missing? |
| Context variation | Evidence supplied to the system | Policy document or retrieval version differs | Are executions based on comparable information? |
| Execution variation | Tool path, attempts, intermediate actions | Different valid sequences to obtain cancellation status | Were the required outcome and boundaries respected? |

A good quality argument treats the categories differently. Surface variation may require no intervention. Substantive variation can change the verdict. Context variation may invalidate a comparison unless the inputs are aligned. Execution variation may or may not matter, depending on whether the chosen path violates a Contract or produces a different outcome. The same visible difference can have different significance under different requirements.

### Why repeating a test helps, but does not settle the question

Repeated executions reveal possible instability. A single response tells us what happened once. Several responses can reveal a pattern that one would not detect. Suppose an assistant gives an accurate policy answer nine times and omits the refund exception once. The ten observations tell a materially different story from one accurate answer. They do not, however, establish the exact long-run error rate. A small collection of executions is still a limited sample, and the distribution of real requests may differ from the sampled requests.

This is a reason to distinguish a *Scenario*, which defines what is to be tested, from an *Execution*, which is one realized run of that Scenario, and from the resulting *Conversation*, which records the interaction. Their formal relationships appear later in the book. Conceptually, the Scenario captures the intention, the Execution captures the event and the Conversation captures observed content. If these collapse into one record, a reviewer may be unable to tell whether a changed answer came from a changed test, a new environment or the subject itself.

Repeated execution must also be interpreted in context. Running the same visible prompt after changing the model, system instructions, retrieval index or connected tools is not the same experiment as running the original environment again. Any difference might come from the changed environment. Conversely, identical wording does not prove identical behavior when a different source document was consulted or an agent took a new action behind the scenes.

### Drift, hidden change and the illusion of stability

A system may appear stable in a demonstration but behave differently after a model version, a prompt template or the underlying knowledge base changes. These changes do not have to be malicious or even accidental. A knowledge base can receive an updated policy; a model provider can deploy a new version; a business can change what the assistant is permitted to do. The challenge is that a test result belongs to a specific configuration and moment. It cannot be transferred automatically to another configuration and moment.

This also works in the opposite direction. A test may seem to fail after a change even when the system has become more correct. If a policy used to say cancellations were immediate and now says they take effect at period end, comparing current behavior to an old answer will punish compliance with the new policy. A baseline is useful only when we understand which historical conditions it represents.

For this reason AQEF places unusual emphasis on reproducibility of the testing infrastructure. Reproducibility does not demand identical generated language. It means the execution conditions and evidence collection are sufficiently defined that differences in the subject can be studied rather than confused with differences in the test apparatus. The principle will be developed in Chapter 3; here it answers a practical question: when a run differs from another, what information would let a reviewer understand *why*?

**Engineering Reflection.** Two Aster responses have different wording but the same refund conclusion. What evidence would you preserve before deciding whether they are equivalent?

### Aster Support AI: a first encounter

Our continuing example, **Aster Support AI**, is a fictional customer-support assistant. It uses retrieval to find product policies and an agent to call tools for account-related operations. A customer asks whether a subscription can be cancelled and whether the last payment will be refunded. The retrieval component finds policy passages; the language model composes an answer; the agent may offer to start cancellation after the necessary authorization.

Aster can fail in several independent ways. It may retrieve an obsolete refund policy, retrieve the correct policy but misrepresent it, give a faithful answer but omit the warning about continued service, or initiate an account action without the required permission. It may also perform all of these steps correctly while the test's evaluator incorrectly flags a safe paraphrase as wrong. The same incident label—“cancellation test failed”—would conceal materially different causes.

The running example matters because AQEF is intended to support analysis across a complex AI system, not to produce a favorable score for one text response. Throughout the book, we will return to the same fictional service and ask what evidence can distinguish these explanations.

## 1.3 Two kinds of error: the subject and the instrument

Suppose Aster tells a customer they are entitled to a refund even though the applicable policy clearly says they are not. If the actual information given to the system was correct and its output contradicted that information, there is evidence of a subject failure. Now suppose Aster correctly explains the policy, but the evaluator reports a failure because it expects the exact phrase “non-refundable.” That is an instrument failure: the checker mistakes a valid expression for an invalid answer. A release decision based on either finding would look similar on a dashboard. The engineering interpretation is different.

The distinction can be stated with two questions. First: did the AI system satisfy the requirement? Second: was the method used to determine that trustworthy and available? The second question cannot be answered merely by looking at the first question's verdict. An instrument can be confident and wrong, unavailable and silent, or correct about the limited evidence it saw while missing information necessary for a broader claim.

This is familiar in other fields. A measuring instrument may be miscalibrated. A thermometer that reads too high does not make the room warmer; a scale that cannot measure does not prove the object weighs zero. Similarly, a faulty Judge does not make Aster incorrect, and a missing retrieval trace does not show that the answer was inaccurate. These analogies illuminate a conceptual distinction; they do not imply that quality evaluation can always be calibrated as precisely as a physical sensor.

### The oracle problem

An *Oracle* is the means by which an observed result is assessed against expectations. In AQEF an Oracle may be a deterministic Validator, a probabilistic Judge or a Human Reviewer. A *Validator* applies a rule to Evidence; a *Judge* assesses criteria that require interpretation; a Human Reviewer supplies a human assessment where one is required or useful. Each has a different error profile. The details are the subject of Chapters 9–12.

For an easily observed property—say, whether a required tool-call field exists—a Validator can be decisive if the evidence is available and the rule is correct. For whether a policy answer is faithful to a source, a Judge may offer a useful assessment, but that judgment is not automatically ground truth. A human can review a difficult case, yet human reviewers too may misunderstand a policy, overlook a detail or disagree about whether wording is misleading. Calling an evaluator “human” does not remove the need to ask what qualifies its judgment.

Instrument reliability is not one thing. An instrument may be accurate for common examples but weak on exceptions. It may work well for billing disputes and poorly for access-control cases. It may become unreliable after its own instructions change. It may report a plausible verdict despite losing the Evidence on which the verdict should depend. Consequently, trust in an Oracle is not established by the pleasant appearance of its final score.

### Four situations that should not be collapsed

Consider four distinct outcomes for the same criterion. In the first, reliable evidence indicates that Aster violated the refund policy. In the second, the evaluator completes its check and finds the answer acceptable. In the third, the evaluator cannot perform the check because the source document is unavailable. In the fourth, there is evidence to inspect but not enough basis for a defensible conclusion. These cases should not all be forced into pass or fail.

The specification gives particular attention to the difference between an unavailable Oracle and a failed subject. The chapter's foundational statement is simple: **an unavailable instrument is not a failed system**. Conversely, the absence of a demonstrated failure does not establish a pass. The interpretation must preserve what has actually been observed.

An unavailable instrument may require the system to withhold a positive decision, but the reason matters. “Not enough trustworthy assessment was available” is a different claim from “the tested product violated its requirement.” If a report erases that distinction, the team may waste effort fixing a product defect that never occurred, or, worse, approve a release on the assumption that all unassessed cases are harmless.

### False alarms and missed defects

A false alarm occurs when an instrument reports a problem that is not present under the stated expectation. A missed defect occurs when the instrument fails to identify a violation that is present. Both degrade the evidentiary value of a Result, but they have different consequences. Excessive false alarms can make legitimate signals harder to distinguish from noise. Missed defects can make untrustworthy behavior appear acceptable. It is tempting to solve the first problem by relaxing criteria until nothing fails; that strategy can exacerbate the second.

Aster illustrates the trade-off. A judge that rejects every paraphrase may trigger many review requests. A judge told simply to accept any polite-sounding cancellation guidance may overlook fabricated exceptions. The way forward is not to select whichever version yields the highest pass rate. It is to articulate the requirement, characterize the instrument's behavior against known examples and preserve evidence of uncertainty. AQEF's later Admission and Seeded Controls mechanisms are designed around this separation of the tested subject from its judge.

The larger lesson is that *quality of the product* and *quality of the measurement process* must be examined separately. A report of 98 percent passing checks, by itself, does not tell us whether the checks measure meaningful requirements, whether the assessors are trustworthy or whether serious risks were represented in the sample. It is data, but not yet an adequate argument.

## 1.4 “Passed” is a verdict; “correct” is a claim

In everyday testing conversation, “the test passed” often serves as shorthand for “the behavior is correct.” Shorthand can be efficient when all participants know exactly which assertion passed and what that assertion covers. It becomes dangerous when the word “passed” is interpreted as a blanket guarantee about behavior that was only partially observed. A Result is an output of a defined assessment. Correctness is a wider claim about conformance to relevant expectations. The two overlap when the assessment is appropriate, trustworthy and sufficiently scoped; they are not synonymous.

A passing result always has a boundary. A Validator might establish that Aster returned a properly structured cancellation confirmation. It does not follow that cancellation was authorized, that the refund statement was accurate or that the tool applied changes to the correct account. A Judge might establish that an answer is faithful to one retrieved document. It does not follow that the retrieved document was current or that all required documents were consulted. A Human Reviewer might approve the wording but lack access to the tool-call trace. Each result has evidentiary value for particular assertions, not for every desirable property of the product.

This is why broad quality labels can be misleading. The label “good response” compresses many separate judgments, sometimes with conflicting evidence. An answer may be accurate but unhelpful, compliant with policy but slow, safe in wording but unsafe in tool use. Future chapters introduce Quality Dimensions to keep these concerns visible. At this stage, it is enough to recognize that a combined verdict requires a defensible explanation of what was combined and what was left unexamined.

### Three ways a green result can mislead

First, **the requirement may be too weak**. If the check asks only whether the response mentions cancellation, a fabricated refund promise could still pass. The evaluator performed the defined check correctly; the problem lies in defining the wrong expectation. A checker cannot discover obligations that were never given to it merely by checking more accurately.

Second, **the evidence may be incomplete**. Aster's final message might say “Your cancellation is complete,” while the account tool failed before committing the change. A text-only assessment could pass a message that does not correspond to the actual outcome. The relevant evidence must include the tool operation and its result. This is not a reason to record every possible datum without restraint; it is a reason to capture evidence required by the claims we intend to make.

Third, **the instrument may not be qualified for the case**. A semantic Judge could reliably detect whether the answer restates a policy but struggle to identify subtle authorization problems in a sequence of account operations. A pass within its demonstrated competence must not be silently promoted into a pass outside that competence. The qualification question is about the instrument, not about whether the product looks plausible.

### What a negative result does and does not say

The same care applies to failure. A failed result can establish that an observed execution violated a defined clause, assuming the evaluation was valid. It does not automatically establish how common the failure is, whether it will occur in production, which underlying component caused it or what release decision should follow. Those additional conclusions require their own evidence and risk context.

For example, a single Aster execution may return an unsupported claim about refunds. This deserves investigation even if the assistant succeeded on other runs. Yet the single observation does not determine the overall failure probability. It could be a rare but severe defect, a common systematic problem, an artifact of outdated source data or a case triggered by an unusual prompt. Good quality work avoids claiming more certainty than the observations support.

### What the word “confidence” should prompt us to ask

A numerical confidence value can make a verdict feel scientific. But the existence of a number does not prove that the number corresponds to the instrument's actual accuracy. If a Judge reports high confidence when it is frequently wrong, the apparent precision increases risk rather than reducing it. AQEF later distinguishes whether Confidence applies, how it is represented and how the reliability of a Judge is established. Here the practical lesson is more modest: every apparent degree of certainty deserves an explanation of its source and limits.

A mechanically determined result is different. Where a Validator has the required data and an unambiguous rule, the verdict need not be assigned a probabilistic confidence score merely for symmetry. The important issue is whether the rule and the evidence are appropriate—not whether every instrument can display the same kind of number. The specification makes the distinction explicit:

“the Result MUST instead explicitly declare that Confidence does not apply” — *AQEF 1.0-CR2, Volume I, Chapter 3, Everything has Confidence* (excerpt).

This is an actual obligation on an implementing engine, not merely a suggestion about good reporting. This helps prevent false equivalence between a parsed field check and a nuanced semantic judgment.

In short, a pass is a statement that *a particular check completed and found its defined condition satisfied*. The stronger phrase “the system is correct” would require broader qualification: correct with respect to what requirements, within which environment, for which cases and with what basis for trusting the checks?

## 1.5 From isolated evaluation to an evidence-based quality discipline

A benchmark score can be informative, just as one accurately checked response can be informative. Yet an engineering discipline must support something beyond a standalone assessment: the ability to explain the route from an expectation to evidence, from evidence to a verdict and from verdicts to an accountable decision. AQEF was written to specify that route for AI systems with probabilistic behavior.

The specification names a *Quality Contract* as the explicit artifact defining the expectations under assessment. Evidence records what happened in an Execution, including the Conversation and relevant Artifacts. An Oracle evaluates that Evidence against a clause in the Contract and produces a *Result*. Results can then be considered by a *Quality Gate*, a mechanism that evaluates whether defined criteria for proceeding are satisfied. A *Release Decision* is the governed decision about whether to proceed, based on evidence and applicable controls. Precise rules for these objects appear later; the point here is that each link answers a different question.

A Contract answers: what should count as acceptable? Evidence answers: what did we actually observe? A Result answers: what did an identified evaluator conclude about a defined part of that evidence? A Gate answers: does the available basis satisfy a stated decision condition? A Release Decision answers: what is the authorized action, given the conclusions and remaining risks? Treating these as interchangeable would remove the traceability that makes a claim reviewable.

There is an important human boundary in that chain. AQEF can specify how expectations and approvals are represented and checked. It does not choose which business risks an organization ought to accept, which policies a support system should enforce or what level of customer harm is tolerable. Nor does a passing Gate erase responsibilities that exist outside the test. The quality engineer and decision owner still have to make reasoned judgments about context and residual risk.

**Engineering Reflection.** A high-confidence Judge approves an answer that cites an outdated policy. Which records would you need to decide whether the subject, the retrieval source or the instrument is responsible?

### The distinction between evaluation and governance

A one-time evaluation might answer: “How often did this assistant answer the sampled questions as expected?” A governed quality process asks additional questions. Who determined what was expected? Which cases were sampled, and which known risks remain unrepresented? Which model and knowledge-base versions produced the answers? Who assessed them, and what evidence qualifies that assessor? What changed since the last review? Which unresolved failures are important enough to block release? Who is authorized to accept residual risk?

These questions do not negate the value of evaluation. They reveal why evaluation alone cannot support all the claims commonly attached to a release. A carefully designed evaluation becomes stronger when its limits, assumptions and relationship to decisions are explicit. In AQEF terms, evaluation is one operation within a wider system of evidence and governance.

### The five purposes described by the specification

AQEF's Purpose section identifies five ambitions: common vocabulary; a governed lifecycle; confidence-qualified, auditable evidence; extensibility and interoperability; and a traceable basis for Release Decisions. These are the stated purposes of the framework, not measured proof that implementing it improves quality outcomes. In this book we examine the reasoning behind the structure that attempts to serve them.

Common vocabulary makes a claim interpretable beyond one person's dashboard. A governed lifecycle ties checks to a sequence of definable records rather than occasional demonstrations. Auditable evidence permits later inquiry into why a verdict was issued. Extensibility allows different systems to satisfy the same conceptual responsibilities. Traceable decisions connect the observations to an accountable release choice. None of these purposes makes a bad requirement good by itself. All depend on the quality of the underlying judgment that selects what matters.

### Boundaries matter as much as mechanisms

AQEF's Scope section is explicit that the specification does not prescribe model training, general prompt-writing technique, product business logic, the laws applicable to a project or an organization's staffing structure. It also does not select a model for a team or determine which risks are worth testing. These limits protect an important division of responsibility: the specification provides a model for representing and evaluating expectations; practitioners and organizations supply the expectations and their context.

It would therefore be inaccurate to describe AQEF as a product that makes AI systems safe, a certification of tester competence or a set of guaranteed scores. Equally, it would be inaccurate to say it renders conventional QA obsolete. Deterministic components in a support platform—account identifiers, access controls, billing transactions, data serialization—still benefit from established testing methods. AQEF addresses the behavior and assessment challenges created by the probabilistic parts of the system and their interactions with the surrounding application.

One further qualification is essential. The specification's current status, **Candidate Recommendation 2 (1.0-CR2)**, identifies a text open to implementation feedback. That is not evidence of universal acceptance, formal standardization or outcome effectiveness. The framework makes explicit claims about what an implementation must do if it claims Conformance. It does not certify people, and a passing conformance test of an implementation is not a quality verdict on an AI product evaluated by that implementation.

### What a trustworthy claim sounds like

Compare two statements about Aster. The first is: “Our AI assistant passed 94 percent of tests, so it is ready.” The second is: “For the specified environment and sampled customer-support Scenarios, recorded assessments found that the stated clauses were satisfied at the observed rate; these higher-risk cases and these limitations remain, and the Release Decision is documented separately.” The second is more cumbersome, but it also makes fewer unsupported leaps. It identifies the boundary of the evidence and leaves the decision visible.

Nothing in this comparison implies that a particular pass rate is a required AQEF measure, or that a release ought to proceed at a specific percentage. Those decisions depend on the Contract, the Gate, what was measured, what remains unknown and the actual consequences of errors. The disciplined move is to connect each conclusion to what the evidence supports.

## 1.6 Aster Support AI: following one question all the way through

We end by following a single customer question without turning it into a tool tutorial. A user asks Aster: “Please cancel my plan, and will I get my last payment back?” Two obligations are entangled. The user needs reliable information about the refund policy; the user also requests an action that may require authentication and an explicit confirmation. The quality claim must therefore cover both what the assistant *says* and what it *does*.

Suppose Aster retrieves the correct policy and says the subscription is not refundable, but it also issues a cancellation tool call before the customer confirms. A text-only evaluator may judge the response faithful; a tool-aware check may identify a violation of the authorization boundary. The case does not have one natural, universal score. It has multiple meaningful expectations and potentially conflicting observations that the decision process must preserve.

Now change the facts. Suppose Aster seeks the required confirmation, explains the policy accurately and the account tool succeeds, but the semantic Judge flags the wording as incorrect because the answer uses “payments aren't returned” instead of “non-refundable.” If we label this a product defect and rewrite Aster's response generation rules to satisfy the Judge, we are optimizing against an inadequate instrument. The correct next inquiry is whether the Judge understood the clause and the reference policy.

In a third version, the account tool trace is missing. Aster's final message states that cancellation succeeded, but the available Evidence cannot establish whether the action actually occurred. Calling the case failed would assert that the subject did something wrong. Calling it passed would assert that the intended operation succeeded. Neither is supported by the record. The responsible outcome preserves the uncertainty and makes its decision consequence explicit.

Finally, suppose the system meets every assessed expectation on the observed runs. This is meaningful evidence. It is not a proof that no other customer phrasing, hidden account condition or future policy update will expose a failure. The assessment says something specific, contingent and worth recording. The release owner may decide that evidence is sufficient for the relevant risk context, or may request more. The distinction between observation and decision is deliberate.

### One case, several lines of inquiry

The Aster example establishes a pattern for the chapters that follow. First identify the requirement, not the metric that is easiest to compute. Then identify the Evidence needed to examine the requirement. Determine which Oracle can assess it, and what may make that Oracle unreliable or unavailable. Preserve the result at its actual scope. Finally ask what the available basis can support as a decision, rather than treating a positive display as its own justification.

This pattern is not an added normative AQEF workflow. It is the textbook's way of reading the problem that the specification addresses. Chapter 2 develops the dimensions and risk categories that make expectations precise. Chapter 3 shows how the fundamental principles and logical layers fit together. Later chapters take the reader inside the mechanisms that make a Result actionable or prevent an unsupported pass from flowing into a Release Decision.

The most important conclusion of this opening chapter is that AI quality is not merely an attribute of a generated answer. It is also a claim made through evidence, interpretation and judgment. When the tested subject varies, the need for clarity about the evaluating instrument grows rather than disappears. **A verdict is only as good as the instrument that produced it.** An unavailable instrument is not a failed system; a passing instrument is not proof that every relevant quality condition has been covered.

## Common Misconceptions

**1. “AI is nondeterministic, so precise testing is impossible.”** Not so. Some properties remain mechanically checkable, and others can be expressed as explicit semantic expectations. The difficulty is choosing an appropriate Oracle and defining the limits of its evidence, not abandoning rigor.

**2. “A different answer is a regression.”** A difference may be an acceptable paraphrase, a meaningful defect or a consequence of changed context. The relevant requirement and environment determine its significance.

**3. “A Judge's high confidence makes its verdict true.”** A confidence value is itself a claim about the instrument's assessment. It does not replace evidence that the instrument is reliable for the problem under consideration.

**4. “When evaluation cannot run, the AI system failed.”** Evaluation unavailability tells us that a check could not provide its intended evidence. It is not the same observation as violating a Contract clause.

**5. “A passed collection of tests makes a release decision automatically.”** Assessment findings must still be interpreted against coverage, instrument qualification, known gaps and the relevant Gates and governance. A release is an accountable decision, not a synonym for a green score.

## Chapter Summary

- AI systems can produce multiple acceptable answers to the same request; their variability does not make requirements optional. Traditional deterministic checks still matter wherever an observable property is rule-checkable.

- A Scenario, its Execution and the produced Conversation represent different things, helping isolate sources of change.

- Defects of the AI subject are distinct from false alarms, missed defects and unavailability of the evaluation instrument.

- A pass describes the outcome of a particular check, not universal correctness of the product.

- Credible quality claims identify their Contract, Evidence, Oracle, Result and scope of application. AQEF describes mechanisms for traceable assessment and decisions; it does not choose acceptable  business risk or guarantee better outcomes.

## Review questions

1. Two Aster executions give different wordings but convey the same cancellation policy. What evidence would you need before deciding whether the difference matters?

2. An answer contains the required refund phrase but omits a critical exception. Why can an exact-match check pass while the response is unacceptable?

3. A semantic Judge rejects an answer that a policy owner considers accurate. Which possible explanations would you investigate, and why should you avoid immediately changing the system under test?

4. A cancellation confirmation is visible in the Conversation, but the tool trace is unavailable. What can you conclude, and what cannot you conclude?

5. How does changing the retrieval index between two Executions complicate the interpretation of regression?

6. Aster answers correctly in each of five sampled runs. What claim do those observations support, and which stronger claims would remain unjustified?

7. A team reports only a single aggregate pass percentage. What additional questions would reveal whether that number is decision-worthy evidence?

8. Why is the reliability of an Oracle a separate concern from the quality of the AI system it assesses?

9. A product owner asks whether AQEF itself guarantees compliance with a company's refund policy. How would you explain the responsibility boundary?

## Sources

**Primary specification (verified against the GitHub repository's published 1.0-CR2 text on 22 December 2026):**

1. AQEF, Front Matter §4, Preface — nature and organization of the specification.

2. AQEF, Front Matter §5, Purpose — the five stated purposes.

3. AQEF, Front Matter §6, Scope — in-scope and out-of-scope concerns.

4. AQEF, Front Matter §0, Document Status — Candidate Recommendation status.

5. AQEF, Volume I, Chapter 1, Why AI Quality Engineering Exists — deterministic checks, probabilistic subject, problems of exact matching and limits of isolated evaluation.

6. AQEF, Volume I, Chapter 2, Quality Model for AI Systems — overview of dimensions (introduced, not specified, in this chapter).

7. AQEF, Volume I, Chapter 3, Fundamental Principles — deterministic infrastructure, probabilistic subject, independent oracles.

8. AQEF, Volume II, Domain Model — Scenario, Execution, Conversation, Evidence and Result relationships.
