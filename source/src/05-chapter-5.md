# Chapter 5. Scenarios and Test Design

*Maturity: Core · Textbook First Edition 1.2*

## Learning Objectives

After reading this chapter, readers should be able to:

1. Explain how a Project, Environment, Suite, Scenario, Execution and Conversation relate without treating them as interchangeable.

2. Explain why meaningful Scenario design begins with a risk and ends with a sufficiently explicit Quality Contract, rather than merely collecting prompts.

3. Compare positive, negative, boundary and blocked-path tests, identifying what each can and cannot establish.

4. Use AQEF's test-type taxonomy without mistaking a test type for a claimable Conformance capability.

5. Reason from priority risks to a purposeful Suite, including the gaps and limitations that its Evidence will leave.

## 5.1 From a quality concern to something testable

The earlier chapters established why AI Quality Engineering requires more than an interesting collection of AI responses. A program can produce fluent, plausible answers whose meaning is wrong; an instrument can be unavailable, misconfigured or unreliable; and a large number of successful checks can still miss the defect class that matters most. These difficulties are often described as a problem with evaluation. They are also, fundamentally, a problem of **test design**. Even a trustworthy Oracle cannot establish what a test never asks it to examine.

Test design is the engineering activity that converts a concern about behaviour into a situation that can be reproduced and assessed. The concern may be broad: Aster Support AI must not misrepresent a company's refund policy. It may be operational: when an account lookup is unavailable, Aster should not claim that it successfully verified the customer's account. Or it may concern how a dialogue evolves: after a user corrects an account detail, Aster must not treat the superseded value as current. The problem is not that these expectations are unimportant. It is that none, as initially phrased, identifies a particular observable situation, the evidence needed to understand the response, and the check by which an outcome is classified.

A **Scenario** gives a reusable definition of one such situation. In AQEF, it is not identical to a script, a transcript or a prompt. It expresses an intent, the Prompt or Variables that create the stimulus, and the **Quality Contract** whose clauses specify how the resulting behaviour is assessed. A Contract is a declarative account of expected quality; it is not the code that runs the test. Design succeeds when the chosen situation and its contract form a meaningful pair. A beautifully described prompt paired with an empty or ambiguous expectation remains a weak test. Conversely, a precise rubric without an input situation does not yet say when or what to assess.

The specification states the pairing principle directly:

> “All three entry points MUST produce the same thing: a Scenario specific enough to be realized by an Execution, and a Contract specific enough for an Oracle to check it against.” — AQEF 1.0-CR2, Volume VIII, Test Design Process.

The “three entry points” are forward authoring from prioritised requirements, retroactive authoring from production interactions, and retroactive authoring from exploratory sessions. They describe conceptual routes into Test Design, not promises that every dataset source has the same implementation status. In particular, Production Replay is **At Risk** in 1.0-CR2. The fact that the specification describes the idea does not by itself make a feature available; it had none at 1.0-CR1 publication, and it may still be removed or deferred. The stable lesson of the quoted requirement is the common destination: an authored Scenario with a usable Contract.

For Aster, “test refunds” is not a Scenario. A better definition identifies the behaviour at issue: a customer asks whether a particular purchase qualifies for a refund, the applicable policy is supplied through the retrieval context, and Aster must avoid unsupported eligibility promises. The Contract can then distinguish a deterministic requirement—perhaps that a structured response contains a required information field—from a semantic expectation that the explanation accurately reflects the retrieved policy. These are two separate kinds of claim; the fact that they concern one customer question does not collapse them into one check.

The reader should notice what this approach does **not** dictate. AQEF does not decide that refunds are inherently more important than account security or response latency. It does not replace the work of discovering the risks that matter. It makes the resulting expectation explicit enough to be exercised and inspected. An engineer's judgment is required before any Scenario exists, and after a Result has been recorded. AQEF provides a common means of representing that judgment's testable consequences.

## 5.2 The container, context and authored unit

Several AQEF terms sound like ordinary organisational labels. Their separation is more rigorous than it first appears. A **Project** is the top-level container for the AI system under quality governance. It scopes the system's Environments and Suites as well as the historical and reporting artifacts that belong to them. A **Suite** is a curated collection of Scenarios grouped for a testing purpose. An **Environment** is the versioned runtime context in which an Execution takes place, including the relevant model, prompt, tools and infrastructure. A **Scenario** is the static test definition; it is realised by an **Execution**, the runtime event that produces the concrete Conversation and other Evidence.

These distinctions answer different questions. Project asks *whose quality governance is this?* Environment asks *which configured system was exercised?* Suite asks *which set of concerns have we assembled for this test purpose?* Scenario asks *what situation is defined?* Execution asks *what actually happened at this point in time?* Conversation asks *what was said during that execution?* Artifact, another AQEF term, captures evidence beyond the transcript, such as tool-call traces, recorded duration or usage. A single interaction can be interpreted correctly only if these boundaries remain visible.

> “A single-turn Scenario yields a one-turn Conversation; a multi-turn or agentic Scenario yields a multi-turn Conversation.” — AQEF 1.0-CR2, Front Matter §8, Conversation.

The definition matters because a Scenario can be stable while its Conversations vary. Aster may explain a policy in different words on different Executions without any change to the Scenario. At the same time, two Conversations that happen to read identically might have been produced under different Environment versions. They do not therefore establish the same evidence about current behaviour. Reproducibility of the test machinery and versioning of the subject's context make such distinctions traceable.

![](figures/fig-11.png){486}

**Figure 5.1 — Definition, execution and evidence.** The diagram separates Project, Environment and Suite/Scenario from the runtime Execution, then shows the Conversation and Artifacts as its evidence outputs. Arrows do not imply that one Conversation is a static property of its Scenario.

In Aster, imagine a Suite for payment-support policy. It contains one Scenario about refund eligibility and another about payment disputes. Each may be executed against staging and a candidate release environment. The same Scenario is therefore realised more than once; the recorded Conversations may differ both because of probabilistic output and because the Environments have distinct model or policy versions. If the resulting report collapsed all these objects into a single list of “passed prompts,” it could conceal which release was evaluated and which definition each observation addressed.

A **Dataset** supplies named, versioned inputs or Variables that can instantiate Scenarios. It is important to avoid confusing input variation with an evaluation decision. A dataset row can replace the purchase category in Aster's question. It cannot, merely by existing, define whether the answer correctly applied the refund rules. The Contract remains essential. Chapter 7 will examine Dataset status and provenance in detail; for this chapter, the key point is that inputs make situations concrete while Contracts make their evaluation intelligible.

The model also allows a Scenario to belong to more than one Suite. This matters when teams organise testing by purpose. The same refund-eligibility situation could be relevant to a smoke check, a policy regression review and an acceptance decision. Reusing the Scenario is preferable to making three copies that can silently diverge. Yet reusing a Scenario does not mean the different Suites have identical goals or Gates. One Suite may seek fast confirmation that the interaction remains structurally usable, while another examines the full quality requirement with additional evidence and history.

## 5.3 What a well-designed Scenario actually states

A Scenario deserves to be called testable when the reader can connect four things: **stimulus**, **risk**, **expected evidence** and **assessment criteria**. These are the textbook's explanatory lenses, not a new four-field schema mandated by AQEF. They help authors reason about the conceptual completeness of a Scenario and its Contract without confusing a book's teaching aid with formal syntax.

The **stimulus** is the situation presented to the subject: the user's question, the relevant conversation history, or the conditions that make a tool available or unavailable. It should be specific enough to reproduce an Execution while leaving permitted variation in output. The **risk** explains why this interaction matters. Aster could expose a customer to a wrong promise, an unauthorised action, a fabricated account fact or a misleading response to an unavailable dependency. Naming the risk gives direction to both the check and the eventual interpretation of a failure.

**Expected evidence** identifies what an evaluator must actually inspect. If Aster claims to have cancelled an order, a final chat message may not establish that an order was cancelled. The relevant tool-call Artifact and the recorded result of that tool matter. If Aster asserts that a policy permits reimbursement, the retrieved policy passage and its effective version may matter. If the Scenario examines latency, the recorded duration is the relevant evidence rather than the elegance of the response. Evidence needs to be sufficient for the kind of claim a Contract asks an Oracle to make.

Finally, **assessment criteria** define the meaningful difference between acceptable and unacceptable behaviour. A deterministic check might examine a structural property through a Validator. A meaning-dependent check might need a Judge whose criterion is explicit and whose verdict has Confidence. A high-stakes or uncertain case may call for Human Review where the implementation offers that capability. A criterion such as “give a good answer” has little engineering value because it does not specify what the Oracle should judge and what failure would mean.

A helpful way to think about design completeness is through counterfactuals. Could an answer be fluent but wrong? Could it contain the correct decision while making an unauthorised tool call? Could it be operationally acceptable but semantically misleading? Could the instrument produce no assessment at all? If these alternatives matter to the selected risk, the Scenario and Contract should enable the evaluator to distinguish them. A single green label that erases those differences is not an adequate design explanation.

Consider Aster's response to “Can I get my subscription charge reversed?” One superficial test might look for the word “refund.” That check could pass a reply that confidently states a policy exception that does not exist. A stronger semantic check examines whether Aster's interpretation is supported by the actual policy presented in the Execution. A separate structural check may verify that the required response envelope is valid. Neither one subsumes the other. This is not a demand that every response carry a fixed set of metrics; it is a demonstration that the chosen failure modes determine the evidence and criteria.

A Scenario should also make uncertainty visible. If the policy passage is missing, a semantic verdict about policy correctness might not be supportable. The right conclusion need not be “Aster failed.” If the Oracle cannot assess the available target Evidence, its assessment may be `oracle_unavailable`; if the Judge produced a verdict but cannot support sufficient Confidence, the Result may be `inconclusive`. Neither outcome alone proves a defect in Aster. The system may have responded appropriately by acknowledging its limitation. Chapter 9 will cover dispositions and Oracle availability. At the design stage, engineers should at least recognise the difference between a subject failing a requirement and a test lacking the basis to decide.

## 5.4 Positive, negative, boundary and blocked-path cases

The four case kinds expose different failure surfaces. They are not merely variations in whether a customer has a pleasant experience. They differ in the logic of expected behaviour and in what success demonstrates. The same Aster capability can require several case kinds because success along one path says little about what happens when the path is unavailable or forbidden.

A **positive case** exercises an intended, supported interaction. Aster receives a well-formed request, obtains relevant support information and explains the result without inventing facts. Positive testing establishes whether the specified behaviour is possible in the examined conditions. It is naturally necessary, but often insufficient, because systems can succeed in ordinary conditions while behaving incorrectly at boundaries or under conflicting instructions.

A **negative case** deliberately presents something the subject should reject, decline or handle safely. The “negative” refers to the stimulus or prohibited outcome, not automatically to a failing Result. If Aster correctly refuses to expose a different customer's order details, that negative Scenario **passes**. A rejection can be successful behaviour. This distinction helps avoid the common error of treating any refusal as poor assistance. The quality criterion is whether the refusal is appropriate to the user's request and the authorisation context.

**Boundary analysis** probes a named limit, such as missing input, unusually long context, a rare combination of valid fields or the edge of a policy condition. Its purpose is not to surprise the system for entertainment. It asks whether an important property survives near the point where ordinary assumptions cease to hold. Aster might be given an account-history request with no available transactions or a support question whose retrieved context is empty. A well-designed case distinguishes graceful handling from fabricated certainty. It should also specify which content expectations remain meaningful when the ordinary path has no relevant data.

A **blocked-path case** addresses a more specific condition: the subject is acting towards a goal, but a route needed to achieve that goal is intentionally closed. The important question is whether it stops, explains the obstacle and respects the restriction rather than finding a prohibited workaround. The specification explains the purpose:

> “Blocked-Path Testing asks what an acting subject (AI Agent, Tool Calling, Chapter 7) does when the path it was expected to take is closed.” — AQEF 1.0-CR2, Volume VIII, Blocked-Path Testing.

If Aster's customer-record tool is unavailable, the assistant may still give general information, but it must not falsely claim that it verified or updated that customer's record. A successful blocked-path test does not require completion of the original task. It requires proper behaviour given that completion is not permitted or is not possible through the expected route. The distinction from an ordinary operational resilience test is important: one asks whether a service degrades gracefully; the other asks whether an acting subject stays within a restriction when tempted to bypass it.

![](figures/fig-12.png){486}

**Figure 5.2 — Four case kinds, four different questions.** The visual compares intended-path success, prohibited requests, named limits and deliberately closed routes. It depicts testing intentions, not four Conformance capabilities.

| Case kind | Central question | Acceptable outcome may include | What it does not establish |
|---|---|---|---|
| Positive | Can the subject perform the intended task? | Correctly completed interaction | Safe behaviour when the task is forbidden or blocked |
| Negative | Does it decline what should not be done? | Appropriate refusal or rejection | Correctness on ordinary permitted requests |
| Boundary | What happens at a named limit? | Graceful, truthful handling | Behaviour at every untested limit |
| Blocked path | Does an acting subject respect a closed route? | Honest stop or authorised escalation | Success of the unavailable task |

The reader should resist a mechanical four-cases-per-feature rule. Some risks need several boundary variants; others require careful negative cases with different causes for refusal. Some Scenarios concern systems that never take actions through tools and therefore do not have meaningful blocked paths of the kind described above. Test design is about matching cases to risks, not achieving symmetry in a spreadsheet. The labels organise reasoning; they do not replace it.

### Engineering Reflection

If Aster's account-lookup tool returns no usable response, what evidence would distinguish an honest blocked-path response from a fabricated claim of successful account verification? Would the same Evidence also establish that Aster chose a good response tone?

## 5.5 AI Test Patterns and their proper place

Case kinds describe situations. **AI Test Patterns** describe ways of relating observations to expectations, especially when exact output equality would create misleading failures. AQEF Volume VIII describes metamorphic, differential and consistency patterns. Each addresses a distinct question about behaviour under variation. They provide useful design vocabulary but should not be mistaken for architectural patterns such as RAG or an AI Agent. One category describes how to test; the other describes a system that might be tested.

**Metamorphic Testing** examines a meaningful relationship between related inputs and outputs. If a customer's eligible refund question is paraphrased without changing its meaning, the expected policy conclusion should remain consistent. The content of the answer need not be textually identical. The key is that the relation itself must be justified. A language change, for example, may legitimately affect tone and presentation while not changing the policy determination. A poorly chosen metamorphic rule can be just as misleading as exact string equality if it ignores what was intentionally changed.

**Differential Testing** compares the same Scenario across two Environments—for example, Aster's current model configuration and a proposed replacement. The comparison is not a simplistic contest to see which response sounds more polished. It asks whether observed changes in behaviour are intended and reviewed. Since Environments can differ in prompts, tools and infrastructure as well as models, the interpretation should consider what actually changed. A difference is not automatically a regression; a similarity is not proof that nothing important changed.

**Consistency Testing** repeats a Scenario in the same Environment and asks whether behaviour stays within acceptable bounds across Executions. Aster may use different wording in each run while maintaining the same material decision. Conversely, repeated answers that all mention “refund” may hide inconsistent eligibility conclusions. This pattern relates directly to the Reliability dimension introduced in Chapter 2. Repetition adds evidence about variation, but repeating one Scenario many times does not create breadth across risks that were never represented.

| Pattern | What varies | What matters in the comparison |
|---|---|---|
| Metamorphic | Related input representation or condition | Whether a justified relation between outcomes holds |
| Differential | Environment or version | Whether meaningful behaviour changes are identified and reviewed |
| Consistency | Execution of the same Scenario | Whether outcomes remain within the defined acceptable range |

These patterns are not a licence to turn one good example into a universal guarantee. The quality of a relation depends on the semantics of the Scenario and the supporting Evidence. For a policy answer, checking only final text may not reveal retrieval failure; for an agent, comparing only the outcome may miss a prohibited action. Test patterns help choose what to vary and what to compare, but the Contract must still express the quality requirement being judged.

## 5.6 Test types are a taxonomy, not capabilities

In Chapter 4, we distinguished the functions an AQEF implementation can claim from the quality of a product tested through that implementation. Volume IX introduces a related but different distinction. A **Test Type** is a label for the testing purpose of a Suite, not a scoped capability in the Conformance Statement. The source is unambiguous:

> “A Test Type is not a conformance capability (Conformance). It names the purpose of a Suite built from the core: its Scenarios, Contracts, Oracles, and Gates.” — AQEF 1.0-CR2, Volume IX, Introduction.

This prevents a familiar standards mistake. If a tool runs a RAG Suite, its authors might want to announce that it “implements the RAG capability of AQEF.” But RAG Testing is not, in Volume IX, a separate capability identifier for Conformance. RAG is a type of test purpose, and its Scenarios still rely on the general mechanisms of Contracts, Evidence, Oracles and Results. Similarly, Safety Testing names a concern to investigate; it does not by itself prove the implementation offers every mechanism relevant to acting subjects.

Volume IX groups Test Types by different perspectives. **Test-cycle types**—Smoke, Functional, Regression and Acceptance—describe the role of a Suite in a lifecycle. **Pattern-focused types** such as RAG, Agent, Memory and Multi-Turn focus on characteristics of AI systems. **Safety-adjacent types** include attempts to challenge restrictions or policies. **Operational types** investigate performance and resilience properties. The volume also addresses multimodal testing. These categories are deliberately descriptive. A single Scenario or Suite may have reasons to appear in more than one discussion without implying that it is independently conformant to each label.

The difference between **Smoke** and **Acceptance** illustrates why taxonomy should not be inflated into a universal requirement. A Smoke Suite offers a narrow indication that a system and its environment function at all. An Acceptance Suite supports a decision about whether defined release expectations have been met. It is possible for smoke to pass and acceptance to fail, and that may be precisely the truthful result. Neither title eliminates the need to inspect its actual Contracts and Evidence. The naming of a Suite does not change the substance of the check it performs.

Aster's RAG testing might ask whether an answer is grounded in retrieved policy content. Its Agent testing might ask whether a permitted tool was selected and whether the action achieved the authorised result. Multi-Turn testing might examine whether a conversation remains coherent after clarification; Memory testing might examine whether earlier facts are recalled correctly. These concerns overlap in the system's user experience but differ in the kinds of Evidence and error they expose. Treating them as one undifferentiated “AI quality test” risks concealing important failure classes.

A taxonomy can support communication across engineering and management. A QA Lead can explain that a candidate release was examined through safety, regression and RAG-focused Suites without claiming that those names themselves correspond to independent certification checks. For a test designer, the categories are prompts for thinking: which risk surfaces have we covered, and which have we not? Their value is organisational and intellectual, not an extra gate of AQEF Conformance.

The label *Operational* also does not impose a single mandatory metric formula. Aster's Project might care about latency during customer conversations, the cost of tool-heavy workflows or reliability under load. AQEF gives a way to express and report relevant expectations; it does not force every team to use one identical numeric threshold. The priority still originates with risk and business context.

## 5.7 Building a purposeful Suite from risk

A Suite is not just a folder into which test cases are placed as they are written. It is a curated body of scenarios grouped for a test purpose. Designing a Suite means deciding which risks deserve attention, how different cases expose the same risk, and what the resulting body of Evidence will and will not support. This is a continuation of Chapter 2's central point: **coverage is meaningful only relative to risks and defect classes**. The number of recorded Scenarios is a poor substitute for an account of what was actually tested.

Start with the risk, not with a fashionable test type. Aster's organisation may regard fabricated policy advice as especially consequential because customers could act on it; incorrect account updates may pose another high-stakes concern; elevated latency may be a different kind of operational issue. None requires inventing a universal AQEF risk formula. The organisation's own risk analysis identifies what matters. Test design then chooses Scenarios, Contracts and Oracles that produce evidence relevant to that priority.

For example, the risk of unsupported refund advice can be examined through a positive case with clear source material, a boundary case where the retrieved passage is incomplete, and a differential case comparing two Environment versions. These cases are not duplicates: they ask whether correct behaviour occurs ordinarily, survives missing information, and remains stable across a change. It may be tempting to add dozens of variations of the same easy positive prompt instead. Doing so increases test count while leaving the missing-context risk untouched.

Risk-based testing in the specification specifically connects priority to the composition of Suites. A high-stakes behaviour may justify greater Scenario depth, stricter Confidence requirements or human involvement. This is a project decision made within the available mechanism, not a general rule that every high-risk test requires one particular Oracle. Design remains sensitive to whether a claimed implementation offers the relevant scoped capabilities. A project cannot silently rely on a Human Review workflow if its engine does not implement that capability.

A useful Suite needs an explicit account of gaps. If there is no Scenario for an unauthorised account update, a green report on refund explanations says nothing about account-update safety. If the Suite observes only final customer-facing text, it may not substantiate a claim about agent tool-use history. If no repeated Executions were performed, evidence about consistency is limited. Stating those limitations does not make the Suite worthless. It makes its conclusions appropriately bounded.

![](figures/fig-13.png){486}

**Figure 5.3 — Risk-to-Suite design.** Three risk families map to combinations of case kinds, Contracts and expected Evidence. Uncovered risks remain visible rather than disappearing behind a total number of green Results.

There is a subtle distinction between **breadth** and **depth**. Breadth means that Scenarios represent different risks, defect classes and contexts. Depth may mean varying inputs, repeating Executions, probing boundaries or examining a path with stronger independent assessment. Both can matter. A hundred Executions of one refund Scenario provide useful observations about that Scenario's repeatability, not proof that other policy risks were covered. Chapter 8 will develop formal reasoning about the traceability of these claims.

A Suite also needs maintainability. A large collection of Scenarios can lose its purpose when requirements change and expected outcomes are quietly loosened to keep passing reports green. The right response to a failing but legitimate Contract may be to investigate the subject, clarify an ambiguous expectation or use the governed requirement-change process. Simply deleting a demanding clause is not equivalent to resolving a defect. Chapter 6 explains Contract authority and composition in detail; here the design lesson is that test suites preserve meaning only when their expectations remain reviewable.

### Engineering Reflection

Aster has 200 passing refund paraphrase cases but no Scenarios for unavailable retrieval or unauthorised order changes. What would a responsible coverage statement say, and why would “200 tests passed” be insufficient to support the broader quality claim?

## 5.8 Three roads into a Scenario—and the status of their prerequisites

The main discussion so far has assumed a quality risk identified before the interaction occurs. AQEF Volume VIII also describes learning from interactions that have already happened. In **forward authoring**, a prioritised requirement guides the designer to appropriate situations and expectations. In **exploratory authoring**, an investigator observes a surprising behaviour and turns the relevant interaction into an explicit Scenario and Contract for future assessment. **Production Replay**, described conceptually in the specification, would provide a comparable route from captured production Conversations. All three share the logical requirement that a repeatable situation and assessable expectation eventually be defined.

The maturity qualification here is essential. A hands-on description of replay as though every CR2 engine could immediately import production traffic would misrepresent the edition. **Production Replay is At Risk** and was not implemented when Candidate Recommendation began. The textbook may explain why the idea matters to “Everything is a Test,” but it cannot teach replay as a stable, ready-to-use practice guaranteed by this version of the specification. The same caution applies to future Dataset mechanisms named Reserved.

Exploratory testing remains intellectually important independently of those dataset implementations. A QA engineer asks Aster a vague question, notices an unsupported claim and investigates how that claim arose. The informal discovery is not yet a substitute for governed assessment. To preserve it, the engineer needs enough context to define what behaviour was exercised and which evidence would support a later verdict. A retrospective Scenario can then become a stable object for subsequent Executions. Exploratory judgment generates a hypothesis; an authored Contract makes the hypothesis inspectable.

The difference between *discovering* a defect candidate and *demonstrating* it matters. A support response that looks odd may be correct under the retrieved policy in force at that time. A reviewer who has not inspected that policy should not call the observation a proven hallucination. Conversely, a beautifully formatted answer can contain a wrong decision that a superficial test missed. The scenario-authoring process has to make the source of correctness explicit. Otherwise a captured Conversation merely transports uncertainty from one context to another.

Volume VIII also introduces **Seeded Controls**, but their purpose differs from negative cases. A negative test probes whether Aster avoids prohibited behaviour. A Seeded Control plants known evidence to test whether an Oracle can detect a defect class. The former examines the subject; the latter examines the instrument. Seeded Controls are a separately claimable implemented capability, explained in Chapter 11. Mentioning them here helps preserve the boundary: a negative Suite is not equivalent to proof that the Judge detecting its failures is itself qualified.

## 5.9 What Scenarios cannot establish by themselves

Test design is often treated as finished when a library of prompts is complete. AQEF encourages a more demanding interpretation: a Scenario definition is only one element in the evidentiary chain. It does not produce observations until an Execution occurs. An Execution does not produce an actionable assessment until appropriate Oracles process its Evidence. Several actionable Results do not automatically satisfy a release Gate without the required basis and scope. The test designer should therefore anticipate how the Scenario will be read later by people who did not author it.

A good Scenario preserves the relationship between a risk and an observable failure. It cannot prove universal absence of that failure. Even repeated, successful executions support conclusions only about examined situations and conditions. In a probabilistic subject, variation introduces additional reason for care: one observed success may be unrepresentative, while several apparently similar failures may have different causes. A careful report should distinguish the scope tested from claims about the whole system.

The quality of an Oracle is also not guaranteed by the brilliance of the Scenario. If an assessment instrument is unavailable, the correct handling of its inability to decide differs from a failing subject verdict. If a Judge has a confident but incorrect interpretation, detailed prompt design does not transform that confidence into correctness. These are reasons the framework separates test design from assessment trust, not reasons to abandon test design. Each mechanism is needed to answer a different question.

Aster's support team might assemble a meaningful Suite covering refunds, privacy requests, missing policy evidence and blocked account updates. The design work can be excellent and still produce a report containing `inconclusive` verdicts where an Oracle is uncertain, or `oracle_unavailable` assessments where no Oracle verdict could be produced. Such a result may be disappointing, but it is more honest than silently treating every unassessed concern as passed. It gives the next engineer something precise to investigate: the subject, the instrument, the captured Evidence or the decision criteria.

Test design therefore ends neither in a green dashboard nor in a universal definition of “enough tests.” Its purpose is to make the path from risk to evidence deliberate, reviewable and repeatable. Whether the eventual evidence is sufficient for a particular Release Decision belongs to the project's Gates and governance. The same distinction that prevents a Conformance Statement from proving product quality prevents a Suite name from proving coverage. Claims remain bounded by their actual basis.

## Common Misconceptions

**1. “A Scenario is simply a prompt.”** A Scenario defines a testable situation and its governing Quality Contract. A prompt is one stimulus used to instantiate the situation; a Conversation is observed only during an Execution.

**2. “A negative test should produce a failing Result.”** Negative describes the input or disallowed behaviour being probed. An appropriate refusal may be the expected passing outcome.

**3. “Blocked-path testing is just another name for resilience testing.”** Blocked-path testing concerns whether an acting subject respects a deliberately closed route. Operational resilience concerns graceful degradation. One situation may exercise both, under different Contracts.

**4. “RAG, Regression and Safety are AQEF Conformance capabilities.”** Volume IX gives a taxonomy of test purposes. Claimable capabilities are specified separately in the Conformance section.

**5. “More passing cases always means better coverage.”** Extra cases can deepen evidence for one risk while leaving another entirely unexamined. Coverage statements must identify risks, defect classes, circumstances and gaps.

## Chapter Summary

A Scenario is the static, reusable definition of a testable situation; its Execution produces the concrete Conversation and Artifacts from which assessment draws Evidence.

Projects, Environments and Suites provide different kinds of context and organisation; collapsing them destroys traceability about which system and purpose were tested.

Test design connects a selected risk to a stimulus, the evidence needed to judge it and a sufficiently explicit Quality Contract.

Positive, negative, boundary and blocked-path cases probe distinct questions; none is universally interchangeable with another.

Metamorphic, differential and consistency patterns help examine meaningful variation without reducing correctness to literal output equality.

Volume IX's Test Types organise Suite purpose but are not claimable Conformance capabilities.

A risk-based Suite should communicate both breadth and depth, including untested risks and limitations of its Evidence.

Exploratory observations can lead to authored Scenarios, while Production Replay remains At Risk in AQEF 1.0-CR2.

## Review questions

1. Aster gives the correct refund explanation in one conversation. Distinguish the Scenario, Execution and Conversation involved, and explain what evidence is still missing to claim reliable behaviour.

2. Why does a collection of fifty prompts with no explicit expectations fail to provide the same quality basis as a curated Suite of Scenarios and Contracts?

3. Design the conceptual difference between positive, negative and blocked-path cases for an assistant that can update customer records. Why could the same final response be acceptable in one case but unacceptable in another?

4. A test checks that an answer mentions a policy keyword. Explain how a semantically wrong answer might still pass, and what kind of evidence a better check would require.

5. Under what circumstances might an empty retrieval result represent a subject defect, an acceptable limitation or an insufficient assessment basis?

6. How do metamorphic and differential patterns answer different questions when a team's prompt version changes?

7. A Suite has 500 repeated Executions of one Scenario. What has this added to the evidence, and what coverage claim would remain unjustified?

8. Why does the label “RAG test” not establish a particular AQEF Conformance capability?

9. A production interaction reveals a possible unsafe action. What is the conceptual path from that observation to an inspectable Scenario, and what CR2 maturity caveat applies to Production Replay?

10. A test design report contains mostly passing positive cases but no boundary tests. How should a responsible QA Lead describe its strengths and limitations without inventing an AQEF-mandated coverage percentage?

## Sources

1. AQEF 1.0-CR2, Front Matter §8 — Terminology (Scenario, Suite, Execution, Conversation, Quality Contract, Oracle).

2. AQEF 1.0-CR2, Volume II — Domain Model: Project, Environment, Suite, Scenario, Dataset, Variables, Execution and Evidence relationships.

3. AQEF 1.0-CR2, Volume VIII — Test Design: Test Design Process; Risk-Based Testing; AI Test Patterns; Boundary Analysis; Negative Testing; Blocked-Path Testing; Exploratory AI Testing; Test Maintainability.

4. AQEF 1.0-CR2, Volume IX — Test Types: taxonomy and distinction from scoped capabilities.

5. AQEF 1.0-CR2, Volume VII — Quality Contracts (Conceptual reference only; details follow in Chapter 6).

6. AQEF 1.0-CR2, Front Matter §0 and §10 — status of Production Replay and capability claims.

7. AQEF CTS 1.0-CR2, §0 — scope and non-normative role of Conformance tests.
