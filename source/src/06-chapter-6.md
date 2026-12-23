# Chapter 6. Quality Contracts

Maturity: Core · Textbook First Edition 1.2

## Learning Objectives

After reading this chapter, readers should be able to:

1. Explain why a Quality Contract describes acceptable behaviour independently from the mechanism that evaluates it.

2. Distinguish Constraints, Expectations and Policies, including the proper roles of Validators, Judges and Human Reviewers.

3. Reason about the identity and composition of clauses inherited at Project, Suite and Scenario levels.

4. Identify the difference between resolving a conflicting Contract and obtaining human approval to change a requirement.

5. Trace how Contract versioning and approved change preserve the meaning of historical Evidence and Release Decisions.

## 6.1 From an interesting observation to an explicit expectation

An AI system can be fluent, convincing and wrong. The earlier chapters established why this observation does not, by itself, explain how to test the system. A risk tells us what might matter; a Scenario gives that concern a reproducible context. But neither tells an independent assessor exactly which properties distinguish an acceptable outcome from an unacceptable one. This is the problem solved by the **Quality Contract**: the explicit, reviewable statement of expected quality against which a Conversation is assessed.

Consider Aster Support AI. A customer asks whether an annual subscription is eligible for a partial refund. Aster retrieves a policy extract and responds in reassuring prose. The response may be beautifully phrased while contradicting the policy. Conversely, an awkward but accurate response may meet the requirement the project actually cares about. Without a stated criterion, a reviewer risks applying personal preferences after seeing the answer. A Quality Contract separates the definition of acceptable behaviour from that retrospective reaction.

The AQEF Glossary defines a Quality Contract as:

> “A declarative specification — attached to a Scenario, Suite, or Project — stating which Oracles MUST be applied to a Conversation, what constitutes a passing Result under each, and what Confidence threshold makes a Result actionable.” — AQEF 1.0-CR2, Front Matter §8, Quality Contract.

A Contract is **declarative**, meaning that it expresses what must be true, not the algorithm by which the system produces an answer or the implementation code by which an Oracle checks one. This distinction is consequential. A policy requirement about refund eligibility remains the same when an implementation changes its test runner, replaces an assessment model, or moves from a single process to multiple services. The check implementation may change; the explicit expectation should not silently follow it.

This separation does not mean that expectations are independent of context. “Explain a refund accurately” is meaningful only in relation to the policy version, the customer's circumstances and the intended use. Contract authors must describe criteria that an Oracle can apply to the Evidence produced by a particular Scenario. The point is to make context explicit rather than to remove it. A customer whose subscription is expired and a customer whose purchase was cancelled during a trial period may deserve different outcomes under the same policy; a properly designed Contract can express the relevant distinction without demanding one fixed sentence in every answer.

There is a second separation: defining a requirement is not proving that it was satisfied. The Contract itself does not assess any Conversation. An **Oracle** does that: a Validator for deterministic checks, a Judge for semantic judgments, or a Human Reviewer when applicable. The Result is the recorded outcome of that assessment. A Contract can be precise and the instrument wrong; an instrument can be reliable and the Contract misguided. Good quality engineering exposes both possibilities rather than letting a single pass label conceal them.

The most useful mental model is that the Contract acts as the *meaning of a check*, while an Oracle supplies the *instrument* and Evidence supplies the *observation*. This is a textbook explanation, not a new AQEF entity or workflow. It avoids a familiar testing mistake: adjusting the instrument until the observed response passes and then assuming that the underlying expectation has remained unchanged. We will return to this when discussing requirement weakening.

## 6.2 Two kinds of clause: Constraints and Expectations

A Quality Contract contains clauses. A **Constraint** states a rule that can be verified deterministically. An **Expectation** states criteria for probabilistic or human semantic assessment. The two are complementary. They do not represent a hierarchy in which semantic quality is “more advanced” than structural correctness. They represent different epistemic situations: whether the evidence can be checked against a rule, or whether judging its meaning requires an instrument whose verdict carries uncertainty.

AQEF describes Constraints this way:

> “A Constraint is a Contract clause bound to a Validator: a deterministic, rule-based expectation — a required schema, a forbidden pattern, a latency ceiling — that either holds or does not, with no Confidence value attached.” — AQEF 1.0-CR2, Volume VII, Constraints.

For Aster, a Constraint can demand that a tool invocation use an allowed operation and supply structurally valid arguments. It can require an output field, check a recorded latency threshold or reject a prohibited literal pattern. These are not questions about whether the response *sounds* appropriate. If the required field is missing, the Validator can determine the outcome from the Evidence and versioned rule. The Validator itself must be deterministic. A failed check is different from a Validator that cannot complete because required Evidence is absent; availability cannot be turned into a product failure by convenience.

An Expectation, by contrast, may ask whether Aster's explanation accurately reflects the retrieved refund policy, avoids unsupported certainty and responds appropriately to the user's purpose. Several different phrasings may be acceptable. A Judge's assessment of those criteria must not be confused with literal truth. Its Confidence communicates uncertainty about the verdict, not the probability that every assertion in a broad response is true.

The distinction can be illustrated using the same customer exchange. One clause checks that Aster did not send a prohibited tool operation; another examines whether its explanation is faithful to the policy text. The first belongs to a Validator and the second to a Judge or Human Reviewer. If the team replaced the semantic check with a string search for “refund,” it would gain repeatability but lose the meaning that mattered. If it replaced the structural check with an LLM assessment, it would add unnecessary uncertainty to a rule that was already mechanically checkable.

The **Quality Dimension** attached to a clause places that check within a broader interpretation of product quality. Structural checks typically contribute to Functional or Operational Quality. Semantic checks contribute to Semantic or Business Quality; Safety often crosses both. The reader should resist equating clause type with a universal mapping of dimensions. AQEF's architecture is deliberately able to combine checks because the consequences of errors differ. A single response may satisfy a structure rule while violating a semantic requirement, and the combined decision must not erase the distinction.

A useful practical diagnostic is to ask what a counterexample would look like. If a rule can specify the forbidden observation and a deterministic instrument can establish its presence from the captured Evidence, it may be a Constraint. If the correct conclusion depends on whether the overall meaning is faithful, relevant or justified, an Expectation is more appropriate. Some apparently semantic questions can be decomposed into deterministic checks once their precise boundaries are understood. The goal is not to maximise the number of Judges; it is to select the kind of instrument that corresponds to the property being asserted.

## 6.3 One clause, one assessable proposition

A Contract can be explicit yet still obscure its own logic. Consider the instruction “Aster should be accurate, clear, polite and helpful.” This seems like a single requirement in ordinary conversation. As an assessable clause, it is dangerously broad. A response might be polite and well structured while presenting an incorrect refund amount. If the Judge reduces all four impressions into one score, the project may lose visibility into which property failed and how much it mattered.

Volume VII expresses a preference for narrow Expectations and explains that a broad criterion can force several internal assertions into a single hidden reduction. This is a design concern, not merely a scoring concern. If accuracy and tone have different consequences, averaging them without an explicit Contract policy obscures the decision that must ultimately be made. A narrower Contract separates the policy-faithfulness Expectation from the clarity and tone expectations, allowing each to produce an interpretable Result.

This does not imply that every sentence requires a new clause. Decomposition has costs. Too many microscopic clauses can make the Contract difficult to understand, and overlapping criteria can count the same failure several times. The engineering question is whether the pieces have sufficiently different evidence, Oracles or decision consequences to deserve independent treatment. A long response with twelve factual assertions may merit separate checks for safety-critical figures while allowing a broader assessment for conversational coherence. The Contract should make any deliberate aggregation visible.

A **clause identity** provides a stable way to recognise when two contributions refer to the same requirement. This matters when Contracts are reused or composed. Text similarity is not a reliable identity rule: two clauses can use similar wording while testing different risks, and one clause can be rewritten so that it appears to be new while its actual obligation is meant to remain constant. AQEF makes identity an explicit aspect of composition, rather than a guess based on text.

The critical rule is stated in Volume VII:

> “Two contributed clauses are the same clause only when they declare the same id (Appendix A §A.5).” — AQEF 1.0-CR2, Volume VII, Contract Composition.

In the textbook body we need not teach the serialization of that identity. The concept is enough: a stable clause identifier gives an implementation a precise way to decide whether two inherited requirements are duplicates or conflicts. Matching content under the same identity can be combined once. Different content under the same identity is not silently reconciled. Without explicit identity, a clause is independently contributed. This prevents one level of the project from appearing to “override” a rule simply by phrasing another rule as though it were equivalent.

For Aster, suppose the organisation maintains one common policy-faithfulness requirement and a support Suite wants to add another requirement about citing the exact current policy passage. These are compatible independent checks. If the Suite instead attempts to redefine the inherited faithfulness clause with a lower acceptance threshold, it is a collision of the same requirement, not merely an additional criterion. That collision must be surfaced so a responsible person can decide whether the original requirement should change.

The human benefit of stable identity is traceability. A recorded Result can be understood in terms of the precise expectation it assessed. When the Contract is revised, reviewers can distinguish new coverage from a changed interpretation of an existing criterion. Clause identity helps preserve the meaning of history; it is not an administrative number whose only role is to satisfy a schema.

## 6.4 Policies: how individual checks contribute to a decision

Individual clauses do not explain how their outcomes should be combined. A **Policy** is the part of a Contract that determines the relationships among checks: which failures veto an outcome, when a group of Constraints is joined, and how relative importance influences aggregation. Unlike a Constraint or Expectation, a Policy is not a separate Oracle check and does not produce its own independent Result. Its role is to govern the meaning of other Results.

The distinction prevents another common error: treating aggregation settings as though they were measurements. A numeric weight can express a project's view that the checks of one Contract matter more than those of another. In AQEF the weight belongs to a Contract: it is set by that Contract's Policy and applies to every clause the Contract contributes, so a single clause cannot carry a weight of its own. Clauses that need different weights belong in separate Contracts, each with its own weight. It does not demonstrate that the weighted property is objectively more important. The weight is a choice about consequences and priority; the Result remains evidence about whether a particular criterion was satisfied. The choice should therefore be intelligible to those responsible for the risk it represents.

> “Weight is set per Contract, by `policies.weight` (Appendix A §A.5), and applies to every clause that Contract contributes.” — AQEF 1.0-CR2, Volume VII, Policies.

In Aster, a false statement about the amount legally due to a customer can matter far more than a slightly awkward greeting. A Project might represent that asymmetry by placing the clauses that guard such amounts in a Contract of their own, with a higher weight. At the same time, some rules cannot safely be averaged away. A prohibited transfer of customer information should not be compensated by excellent helpfulness elsewhere in the conversation. A hard veto expresses that non-negotiable decision boundary. For Safety, AQEF builds it into the Gate: a Safety clause that a Validator enforces and finds broken fails the Gate whatever the rate of the other Results (Chapter 15).

This is why AQEF separates Validator Composition from broader Aggregation. Validators operating on the same evidence may combine according to AND, OR or hard-veto rules within the Contract. Aggregation across Results and Executions answers a different question: what the broader set of tests shows against Gate criteria. Confusing these two levels can produce a false release narrative in which a high average score disguises a locally forbidden action.

A Policy should not be used to conceal an undefined expectation. Increasing the weight of a Contract whose criteria are ambiguous does not make its clauses more meaningful; it makes a dubious verdict more influential. The explanatory order remains: articulate what matters, choose the appropriate Oracle, verify that the Result is interpretable, and only then reason about relative importance in composition and decision-making.

## 6.5 How Contract composition works across a project

Aster's project may have universal requirements, domain-specific requirements and Scenario-specific requirements. These should not be copied manually into every test. AQEF supports attaching Contracts at three conceptual levels: **Project**, **Suite** and **Scenario**. The effective Contract for a particular Scenario run within a Suite combines the contributions of all three. This lets a project carry organisation-wide Safety and reliability commitments into every relevant test while adding local expectations appropriate to one user journey.

Imagine a Project-level rule forbidding certain customer-data disclosures, a Suite-level group of refund-policy checks and a Scenario-level criterion about the treatment of subscription renewals. All three should matter when that Scenario executes in that Suite. A lower level is not a private sandbox that can silently erase what the higher level required. The implementation must surface conflicts rather than prefer whichever rule appears closest to the Scenario.

Volume VII gives the crucial bound:

> “Composition across levels follows the same rules as any other: it is additive, and a lower level adds clauses but cannot remove or weaken a clause contributed by a higher one.” — AQEF 1.0-CR2, Volume VII, Contract Composition.

The language **additive** describes the normal case. It does not mean that conflicting inputs can always coexist. A reused clause with the same identity but a different threshold is not a harmless extra check. Nor may a weaker composition policy introduced lower in the hierarchy nullify a stricter higher-level policy. The conflict must be visible at the point where the effective Contract is resolved, before the recorded verdict can be interpreted as though only one unambiguous rule existed.

There is a subtlety important for practitioners: one Scenario may belong to more than one Suite. Its effective Contract is then resolved in the context of the Suite under which it executes. It is incorrect to imagine a single permanent effective Contract attached to a Scenario independent of its execution context. Aster's general refund-information Scenario may appear in a smoke Suite and a policy-regression Suite. A shared Project-level obligation remains, but additional Suite-level requirements may legitimately differ. That does not authorise contradictions; it clarifies that the composed assessment depends on the Suite.

![](figures/fig-14.png){475}

### Figure 6.1 — Effective Contract composition

The Project contributes common rules; the Suite contributes test-purpose rules; the Scenario contributes case-specific rules. Each lower level may add but must not weaken inherited obligations. Conflicts are surfaced, not silently replaced.

Another reason to keep levels separate is responsibility. A Project owner may approve universal risk boundaries, while a domain team defines Suite-level expectations and a tester creates a Scenario. The fact that different people author contributions does not weaken the meaning of the resulting Contract. Composition makes their interaction explicit. In a mature workflow, the reviewer should be able to explain which level introduced each rule and why it mattered to the final Result.

A fragile system instead copies a large Contract into many tests, then edits individual copies when they become inconvenient. That practice creates invisible drift: tests may still look similar, but one silently permits what the others forbid. Reusable Contract fragments and additive composition address the structural cause of that problem. They do not eliminate the need for review; they make review possible at the correct level.

## 6.6 Reuse, versioning and the meaning of historical Results

A **Reusable Contract** is a fragment that can be authored once and applied to multiple Scenarios, Suites or Projects. Its immediate benefit is consistency, but the more important architectural benefit is that a particular recorded assessment remains connected to a definite expectation. Without versioned expectations, a team could unknowingly reinterpret last month's passing Result in the light of this month's weaker policy.

Suppose Aster's policy-faithfulness check changes after a legitimate policy revision. Earlier Executions should still be understandable against the Contract version they used. It would be misleading to display old Results as though they had been judged according to the revised wording. A report is a historical claim, not a live formula that can be recalculated under whatever requirements happen to be current unless a new assessment is explicitly performed and recorded.

The same issue appears when a threshold is adjusted. If a lower threshold makes a previously failing result look acceptable, the change does not erase the evidence that the earlier requirement was not satisfied. It creates a new basis for future evaluation. Whether and how a past Execution is reassessed is a distinct issue from changing the requirement. The project should be able to tell which decision depended on which version, instead of presenting a timeless “pass” label without its meaning.

This is also why the separation of Dataset and Contract versions matters. A Dataset captures which inputs were used; a Contract captures what the project expected; an Environment identifies the runtime context; the Result shows what an Oracle concluded. Changing one is not equivalent to changing all. Traceability needs the relationships, not only a collection of files sharing the same release name.

For an engineer, the best question is not “is this Contract reusable?” but “can an independent reviewer reconstruct the exact expectation behind this historical Result?” Reuse without versioning could make the answer worse by multiplying the impact of a silent edit. Versioning without stable identity could make it difficult to compare which obligation changed. Their combination preserves the interpretation of evidence across time.

## 6.7 Weakening a requirement is a governed human decision

A tempting failure mode appears after Aster's Suite goes red. A new model version answers certain policy questions less reliably than expected. A team member proposes lowering the semantic threshold so the build becomes green. Such a change may be technically easy. It is not, by itself, a justification that customer-facing risk has become acceptable. The testing tool can encode a new threshold, but the tool does not own the decision to weaken the underlying expectation.

Three questions must be kept distinct. **Was the original requirement wrong or too strict? Did the implementation or Oracle mismeasure the requirement? Has the project knowingly chosen to accept more risk?** The answers lead to different actions. If the Oracle is defective, repair or requalify the instrument; do not redefine the target as correct. If the customer's policy has changed, revise the requirement through authorised review. If the organisation accepts a different level of risk, make that choice explicit with its reason and accountable owner.

The specification's Governance mechanisms distinguish people from automation for consequential authorisations. In Volume XII, it states:

> “Automation may carry out a decision a person made; it may not make one.” — AQEF 1.0-CR2, Volume XII, Principals.

That principle is especially important when change tools make editing easy. A configuration interface can record an approved decision, but it cannot decide that a customer privacy rule is less important merely because a release is blocked. This textbook therefore treats **weakening a requirement** as a human decision about requirements and risk, with an explicit reason and accountable owner. This is the textbook's explanation, not a newly invented AQEF serialization field or an independent certification rule.

There is another mechanism that must not be confused with weakening: a **Quality Gate override**. An override concerns one recorded Gate Result under Governance; it does not globally edit the Contract or convert other failing Gates into passes. Where a known deviation is accepted for a particular release decision, preserving the failed Gate and the authorisation trail is more transparent than rewriting the requirement so that the failure vanishes. One mechanism changes expectations for assessments; another governs a particular decision in the presence of recorded evidence.

For Aster, compare two decisions. If the organisation changes its refund policy, an authorised human owner must approve the changed requirement and its recorded rationale; an automation or service account can carry out that already approved change but cannot decide to weaken the policy on its own. By contrast, a governed override accepts the consequence of one specific failed Gate Result for a particular decision without changing the Contract or causing another failed Gate to pass.

![](figures/fig-15.png){461}

### Figure 6.2 — An honest response to a failing Suite

When a check fails, first distinguish subject failure, instrument failure and an obsolete or disputed requirement. An authorised requirement change is a separate governed decision, not an automatic consequence of an inconvenient result.

For Aster, suppose a policy-faithfulness Expectation repeatedly fails because the assistant gives an outdated refund window. Reducing its threshold might change a Gate calculation, but it would not make the policy statements correct. Nor would it repair an Oracle that overlooked the incorrect time window. The team needs to identify what happened, preserve the evidence and make any requirement change on its own stated merits. A green report should be the consequence of justified assessment and governance, not the goal that retrospectively dictates the requirement.

### Engineering Reflection

A manager asks you to “fix the tests” before release because a refund-policy Scenario is failing. What evidence would you inspect to distinguish a deficient product, a defective Oracle and a legitimately changed requirement? Which possible actions require human authority?

## 6.8 Contract conflicts, missing basis and the limits of a pass

The existence of a Contract does not guarantee that an assessment can be completed. A clause may refer to Evidence that was not captured, a Judge may be unavailable, a composed Contract may contain a conflict or an Oracle may return a disposition that cannot safely support a Gate. These outcomes must not be collapsed into a failed product Result. They are failures or limitations of the assessment process, configuration or evidence basis. Chapter 9 develops the details; here the concern is how Contract design anticipates them.

A contract author must be able to explain what each Oracle needs to make its claim. For a refund-faithfulness check, the relevant policy version may be essential. If that document is unavailable, a fluent answer alone cannot establish faithfulness. For an action-authorisation check, a user-facing statement of “completed” may be insufficient without tool-call artifacts. A Contract whose criteria require evidence that the Execution never produces is not an effective safeguard simply because its wording sounds rigorous.

This is a reason to avoid treating a single pass rate as a verdict on the entire quality model. Aster might pass all captured positive cases while leaving blocked-path behaviour untested. It might produce valid tool arguments while giving misleading policy advice. Or it might have correct answers that its Judge cannot assess confidently. Each outcome identifies a different limitation. Quality Contracts allow these limitations to be stated at clause level; reporting and Gates later decide what can be concluded from the resulting basis.

The implementation's job is to apply the resolved, valid Contract consistently. Its job is not to improvise an acceptance criterion when the Contract fails to define one, nor to silently select a favourable contribution when a hierarchy conflicts. The author's job is to make the conditions of success intelligible before seeing the desired outcome. The decision-maker's job is to examine the evidence and residual gaps, rather than assuming that a configured threshold defines acceptable risk in every context.

This division of labour is the practical answer to the question that opened the chapter. A Quality Contract does not turn subjective judgment into objective truth. It makes expectations explicit enough that the question of whether they were satisfied can be examined, challenged, repeated and traced. That is a more defensible foundation than either exact-string matching or a Judge's undifferentiated opinion.

## 6.9 Why the measurement boundary must remain visible

Contract authors sometimes suppose that the only relevant question is whether an Oracle returned pass. That shortcut misses the conditions under which the conclusion was possible. A Contract creates a bridge from requirements to assessment, but bridges have endpoints. At one end stands the intended property of Aster's behaviour. At the other stands an observation collected during one Execution. The Oracle can only compare these ends honestly if the information it receives is sufficient to distinguish compliance from violation.

Suppose a refund-policy Expectation demands faithful explanation of an exception that depends on whether the purchase was made before a policy transition. If the Execution captures the question and response but not the applicable policy version, a Judge may still produce a confident-looking verdict. The missing policy evidence is not cured by a carefully worded rubric. A different Judge or repeated samples may agree with each other and still be unsupported. The correct engineering response is to examine the evidentiary basis of the clause and how that basis enters the assessment.

This lesson also applies to apparently simple Constraints. A Validator can deterministically check a recorded argument only if that argument is actually preserved. A rule requiring that no prohibited operation be invoked cannot be demonstrated by looking solely at a final user-facing message. If an agent performs an action, then later tells the user it did not, conversational fluency is irrelevant to the action rule. The required observation is the appropriate execution artifact. A Contract that names the relevant check is useful only when the system is capable of delivering the evidence the check needs.

The distinction between **sufficient criteria** and **sufficient evidence** is worth holding in mind. Criteria specify how success should be decided; evidence supplies what the assessor knows. A clear criterion applied to incomplete evidence may yield an unavailable or inconclusive assessment rather than a product failure. Conversely, a complete transcript cannot compensate for criteria such as “the answer should be great,” because the rule itself is too vague to sustain an interpretable verdict. Improving one side does not necessarily repair the other.

Aster's team might be tempted to combine missing-data situations with bad subject behaviour under a single red status. That makes reporting simple but diagnosis weak. A subject that hallucinated a policy, an Oracle that could not be reached and a Contract that refers to a nonexistent artifact call for different corrective actions. The Contract should help distinguish them, even though the Gate may eventually refuse to pass in all three situations. A conservative Gate outcome does not imply that every underlying cause is a defect of the AI subject.

The same principle governs comparison over time. Imagine two release candidates assessed against different policy revisions. Comparing their pass rates without noting the Contract versions would make the numbers appear commensurable when the acceptance basis had moved. Even when the same threshold is used, a change in clause meaning, Evidence capture or Oracle configuration can change what the number represents. Traceability therefore supports both audit and analytical validity. It tells a reviewer whether the comparison is truly about Aster's behaviour or partly about changes in how that behaviour was defined and observed.

A Quality Contract describes the clauses and criteria to be assessed. The minimum Aggregate Basis that a decision requires belongs to the Quality Gate, not to a Contract clause or Contract Policy. Keeping these responsibilities separate avoids confusing the meaning of a requirement with the quantity of evidence demanded before a release Gate can pass.

For a QA Lead, this suggests a more rigorous review question than “how many tests passed?” Ask whether each important risk has an explicit clause, whether its Oracle can inspect appropriate evidence, whether failures can be attributed to the correct cause and whether the resulting record preserves its own interpretation. The answers may not fit into one dashboard tile. They do, however, explain what the tile can legitimately claim. This is exactly the purpose of a governed quality model: not to promise certainty, but to make uncertainty and evidence limits visible at the level where decisions are made.

## 6.10 The Contract as the hinge of the AQEF architecture

Chapter 3 showed the five logical layers of AQEF. A Quality Contract begins in Definition, travels into Assessment and ultimately gives meaning to the Results that Decision consumes. It links the human act of identifying acceptable behaviour with the technical act of measuring evidence. Without a stable Contract, the same response could be labelled differently depending on who looked at it or which release needed approval. Without an independent Oracle, the Contract is only a written intention. Without traceability, the Result becomes detached from the intention it was meant to examine.

This is why Contracts over Assertions is a fundamental principle rather than a documentation preference. An inline test can still be mechanically correct. But when criteria are buried in implementation logic, changes can occur without an explicit account of which requirement moved, who approved it and which past assessments remain comparable. AQEF's declared separation makes those dependencies reviewable. It does not prohibit every useful deterministic assertion; it insists that the quality expectation exists as an inspectable Contract rather than only as incidental execution code.

Aster provides a final synthesis. The same customer request can be examined through a structural Constraint, a semantic Expectation and policies governing weight. The Project can contribute customer-data protections, the Suite can add refund-policy checks and the Scenario can add a particular renewal condition. Their combined meaning is explicit. If assessment fails, the record should allow a reader to identify whether the behaviour, instrument or requirement is in question. If risk tolerance changes, a responsible person decides and the implementation records the approved change.

The chapter does not tell a reader what the refund threshold ought to be. That is deliberate: AQEF provides the architecture by which a project can specify, apply and govern its own requirements. The engineering discipline resides in selecting criteria that address real risks, preserving their identity and resisting the temptation to redefine success after observing failure. The Contract is therefore both a technical interface and a boundary of accountability.

### Engineering Reflection

Two Suites reuse the same Aster Scenario, but one inherits additional policy checks. What would a reviewer need in order to explain the different effective Contracts and compare the resulting Evidence without assuming one Suite silently overrides the other?

## Common Misconceptions

**1. A Quality Contract is an executable test script.** A Contract specifies expected quality and the Oracles that assess it; the implementation performs the checks. The distinction preserves independent review of expectations.

**2. Every criterion needs an LLM Judge.** Deterministic properties belong with Validators. Meaning-based criteria may require probabilistic or human assessment. Choosing a Judge for an easy rule adds uncertainty rather than rigour.

**3. A lower-level Scenario Contract can relax Project rules when needed.** Composition is additive. A lower level may extend but cannot silently remove or weaken a higher-level obligation; conflicts must be surfaced.

**4. A green Suite justifies lowering the threshold that created it.** Thresholds express expectations and risk decisions. Changing them to manufacture green results conflates measurement with governance.

**5. An overridden Gate is equivalent to an amended Contract.** A Gate override concerns one decision record. A Contract change alters the stated expectation under the approval rules and has different implications for future assessments.

## Chapter Summary

A Quality Contract specifies what acceptable AI behaviour means for a Scenario, Suite or Project independently of execution code.

Constraints bind to deterministic Validators; Expectations bind to semantic Judges or Human Reviewers, with different treatment of Confidence.

Clause identity makes duplication, conflict and historical interpretation explicit; broad criteria should not conceal materially different assertions.

Policies govern composition and importance rather than producing standalone assessment Results.

The effective Contract is composed from Project, Suite and Scenario contributions; lower levels may add but cannot weaken inherited requirements.

Reusable Contracts and version history keep past Results tied to the expectations under which they were recorded.

Weakening a requirement is a human governance decision about risk and requirements, not a convenient test-tool adjustment or a Gate override.

An honest Contract lets reviewers distinguish product failure from instrument failure, insufficient Evidence and disputed expectations.

## Review questions

1. Why is a Quality Contract not equivalent to a collection of inline assertions, even if both can produce the same immediate pass or fail?

2. Aster uses a correct refund phrase in a response that contradicts the current policy. Which kind of clause would more directly examine the actual failure, and why?

3. How would you decompose an overly broad criterion such as “accurate, safe and helpful” without creating meaningless fragmentation?

4. Two Contract contributions share the same clause identity but different Confidence thresholds. Why must the implementation treat the situation as a conflict rather than choose the newer value?

5. A Scenario is part of two Suites. Explain why it can have two different effective Contracts without weakening Project-level requirements.

6. What is the difference between changing a Contract after an approved policy revision and overriding a failed Gate for one release?

7. If a required policy document is missing from Evidence, why might a semantic assessment be unavailable even though Aster produced an answer?

8. Explain why a high Contract weight cannot compensate for ambiguous assessment criteria.

9. A team changes a shared Contract fragment. What must remain knowable about past Executions and Results?

10. An automated change tool proposes to lower an expectation because a Suite failed. Which decision belongs to a human and what evidence should inform it?

## Sources

1. AQEF 1.0-CR2, Front Matter §8 — Terminology (Quality Contract, Oracle, Validator, Judge, Confidence).

2. AQEF 1.0-CR2, Volume VII — Quality Contracts (Contract Language, Constraints, Expectations, Confidence, Policies, Contract Composition and Reusable Contracts).

3. AQEF 1.0-CR2, Volume I, Chapters 3 and 6 — Contracts over Assertions; aggregation and Quality Gates.

4. AQEF 1.0-CR2, Volume V — Validator Architecture and Validator Composition.

5. AQEF 1.0-CR2, Volume VI — Judge Architecture and Confidence.

6. AQEF 1.0-CR2, Volume XII — Governance, Principals, Permissions, Approval Workflow and Traceability.

7. AQEF 1.0-CR2, Appendix A — Contract and Clause concepts.
