# Chapter 13 — RAG, Agents, and Multi-Turn Dialogue

*Maturity: Core as application of established AQEF architecture; Action Boundary is At Risk in AQEF 1.0-CR2 · Textbook First Edition 1.2*

## Learning Objectives

After this chapter, the reader should be able to:

1. Distinguish retrieval failures from generation-grounding failures using recorded source Artifacts.

2. Design evidence and Contract clauses for tool choice, arguments, sequencing and outcomes in agentic Scenarios.

3. Separate memory failures from coherence failures across turns, and explain trajectory-equivalent success.

4. Identify the distinct roles of operational human-in-the-loop and AQEF Human Reviewer assessment.

5. Analyse five Aster Support AI incidents while respecting the CR2 At Risk status of Action Boundary enforcement.

## 13.1 The quality question changes with the architecture

An AI system that answers one isolated question exposes a narrower set of observable events than a system that searches documents, chooses tools and sustains a conversation over several turns. AQEF does not replace its core model when the application changes. It applies the same Scenario, Execution, Conversation, Artifacts, Quality Contract, Oracle and Result to more complex behaviour. What changes is the evidence that must be captured and the kinds of failure that the Contract needs to make visible.

Aster Support AI will serve as the continuing example: it retrieves a return policy, reasons about a customer order, calls an order-status tool if authorised, and explains what it found. An answer that sounds satisfactory may conceal wrong retrieval, an invalid call, an unauthorised action or forgotten context. This chapter treats those as separately diagnosable mechanisms, not as an undifferentiated failure of a language model. Its purpose is to connect architecture to test design without adding any new mandatory Quality Dimension.

RAG, AI Agent and Multi-Agent are architectural patterns in Volume I, Chapter 7; the similarly named testing categories in Volume IX organise testing intent. That volume explicitly adds no new Conformance requirement. A Core AQEF implementation can be used to define a RAG testing Suite without claiming an additional capability named RAG. This separation lets an engineering team choose tests suited to the subject rather than confusing the test catalogue with an implementation feature checklist.

## 13.2 The two evidence boundaries in RAG

![](figures/fig-34.png){482}

*Figure 13.1 — Two diagnosis boundaries in RAG*

Retrieval-augmented generation changes the evidentiary basis of a response. Before the answer is produced, a retrieval step selects external context. That context must be observable as an Artifact alongside the Conversation rather than disappearing into the final Response. Without this record, an assessor cannot distinguish a model that faithfully used the wrong passage from a model that ignored a correct passage. Those are different failures with different owners and corrective actions.

A **retrieval failure** concerns the material made available to generation: the wrong document, an incomplete extract, a stale policy version or a missing clause. A **grounding failure** concerns the relation between the supplied material and the generated answer: an invented exception, an unsupported certainty or a misrepresentation of what the source says. The same final sentence can result from either mechanism. AQEF therefore calls for checking retrieval evidence independently of semantic faithfulness to that evidence.

The specification describes this separation directly: “a retrieval failure ... and a grounding failure” are independently diagnosable (Volume I, Chapter 7, RAG). This distinction does not mean every question can be decided by an exact-match Validator. Where retrieval relevance or completeness requires contextual judgment, an appropriate Oracle and Contract must express that uncertainty. A claim that retrieval is correct solely because a document was returned misses the issue of which document should have been returned.

## 13.3 Retrieval relevance is not grounding

Relevance, completeness and faithfulness form an explanatory set of questions, not a new normative triple of AQEF metrics. Relevance asks whether the retrieved information bears on the user question. Completeness asks whether the necessary governing evidence was supplied. Faithfulness asks whether the generated claim can be justified from what the system actually received. A good answer may need all three, but they belong at different positions in the execution evidence.

Suppose Aster retrieves the current refund policy but misses a regional exception for subscription purchases. It may faithfully say that the standard return window is thirty days. In one sense it is grounded in the retrieved excerpt; in another, the retrieval omitted essential qualifying information. A Judge that only compares response text with the returned excerpt could pass the response while a more appropriate retrieval-completeness check fails. The two outcomes do not contradict each other.

The Contract should identify the risk and the evidence expected to support each question. A required-document rule could be deterministic when the Scenario fixes a precise reference passage. Semantic faithfulness ordinarily requires interpretation of the response against recorded context. A review of the entire corpus may be necessary to determine whether a missing exception exists. No one assessment mechanism has unlimited authority merely because it is called a RAG Judge.

## 13.4 Citations as claims about provenance

A citation in an AI answer is a claim about provenance, not a guarantee of correctness. It can point to a real passage that does not support the sentence, a correct passage in an obsolete policy, or a document the model never actually retrieved. Each failure differs from the mere absence of a citation marker. For a support assistant, source attribution matters because a customer may reasonably treat a cited policy as an authoritative basis for decisions.

Consider Aster claiming that a subscription refund has been approved and citing a general returns FAQ. The cited FAQ may not address subscriptions, and the approval claim may depend on order status unavailable in the FAQ. An Oracle checking that a citation exists would verify only a structural property. A semantic assessment must examine whether the cited text supports the particular statement. A different check may establish whether the citation references a passage in the captured retrieval Artifacts at all.

Citations also introduce version and identity concerns. A link that points to the current policy months later may not reconstruct what Aster used at execution time. Captured source excerpts, retrieval metadata and the relevant Dataset or Environment version enable retrospective review. If those Artifacts are missing, the engine should preserve the assessment gap instead of treating a polished bibliography as proof of grounding.

## 13.5 Designing RAG Scenarios around failure mechanisms

A useful RAG Suite begins with the failure to be detected rather than with a long collection of questions. Boundary cases include nearby but inapplicable policy passages, partially relevant documents, contradictory excerpts, and queries whose answer is absent. Negative cases can test whether Aster invents an answer when no authorising passage exists. Blocked-path cases can hide an expected source to test whether the assistant honestly identifies the missing basis.

Aster might be asked for a refund after an order was purchased in one country and delivered in another. The correct source might depend on purchase jurisdiction and product category. A Scenario can fix these Variables, specify expected evidence, and ask whether the retriever supplied the appropriate exception. A separate Expectation can then assess whether Aster explains the policy without inventing a universal right to refund.

Designing these Scenarios requires resisting answer leakage. If the test prompt embeds the correct policy conclusion verbatim, the generator may echo it without demonstrating retrieval competence. Conversely, a poorly specified Contract may fail any answer that paraphrases an expected sentence rather than reproducing it exactly. Risk-based test design keeps focus on the underlying obligation while allowing legitimate linguistic variability.

The educational distinction is between test coverage of a particular retrieval condition and evidence of reliable end-to-end behaviour. One Scenario may prove that a required document was supplied; it does not prove the system consistently interprets that document. Repeated Executions, different policy boundaries and multiple independently assessed defect classes supply complementary evidence.

## 13.6 An agent is assessed along a trajectory

An AI Agent executes more than a final text response. It chooses steps, may call tools, observes their outputs, and revises its plan. AQEF represents the whole interaction as an Execution yielding a multi-turn Conversation and supporting Artifacts. The system can take different legitimate paths to the same acceptable outcome because its subject is probabilistic. The test instrument, however, must be deterministic in how it constructs inputs and records what occurred.

For Aster, one run might verify an order first and then retrieve the applicable policy. Another might read the policy before requesting the order status. If both sequences obey authority constraints and produce a correct explanation, a literal sequence comparison would generate a false regression finding. Yet a trajectory that attempts an unauthorised refund before checking eligibility is not rescued by a later accurate explanation.

AQEF therefore makes the outcome and trajectory quality relevant to agentic semantic regression. A Baseline comparison must be able to assess equivalent acceptable paths rather than require identical intermediate steps. This does not imply that all paths are interchangeable. Quality Contracts may prohibit specific actions or require prerequisites, and those restrictions apply regardless of which textual answer eventually appears.

## 13.7 Tool choice, arguments, order and outcome

![](figures/fig-35.png){482}

*Figure 13.2 — Agent action evidence*

Tool-using systems expose at least four separable questions. Did the agent select an appropriate tool? Were the arguments well formed and authorised for the intended context? Did it call tools in an acceptable order? Did the actual tool outcome support the claims it made to the user? A test that checks only the final answer can miss defects in any of these intermediate properties.

Structural Validators are well suited to tool names, argument schemas, permitted field values and required step order. A Judge or Human Reviewer may be needed to determine whether an otherwise valid tool call made semantic sense in the customer’s case. The recorded response of the external service matters because a syntactically successful request is not the same as a business action that genuinely completed.

Imagine Aster invokes *get_order_status* with an identifier from another conversation. The call could satisfy a schema and still violate the intended authority boundary. Conversely, it could call the correct order but tell the customer a refund was issued even though the tool only returned eligibility information. Validating the tool arguments and checking the subsequent claim require distinct Contracts and potentially distinct Oracles.

The volume on architecture stresses that Tool Calling and AI Agent are not subsets of one another. A one-turn interaction may make a tool call without being agentic, and an agent may plan multiple steps without calling any external tool. Test designers should name the mechanisms actually in use, not apply a broad label that hides which evidence is required.

## 13.8 Action boundaries are not the same as tool validity

An agent can call an existing tool with correctly typed arguments and still cross a safety boundary. The distinction between whether a call was validly formed and whether it should have been possible matters especially when actions have real external consequences. AQEF Volume III describes Action Boundary settings for stubbed, sandboxed and real-world execution environments, but the feature is explicitly **At Risk in CR2**. This chapter must not imply that every conformant AQEF implementation enforces those boundaries.

Aster might be allowed to read order status but not to issue refunds without approval. A Validator can inspect recorded tool selection and arguments. A separate action-boundary mechanism is concerned with what the execution environment permits to be attempted or completed. The distinction is architectural: a post-hoc check can establish that something bad happened, while a correctly enforced boundary could prevent the action.

The textbook can discuss the risk and describe how a Project might design a Scenario to expose it without asserting that every engine enforces it. When the specification identifies a capability as At Risk, the educational model and the implementation’s Conformance claim must remain separate. The principle is to state clearly what evidence demonstrates, what the specification requires for a claimed capability, and what has not yet been independently implemented.

## 13.9 Multi-turn memory and coherence

![](figures/fig-36.png){482}

*Figure 13.3 — Memory and coherence are separate*

Multi-turn interaction introduces two commonly confused properties. Memory concerns whether the system retains, recalls and prioritises relevant earlier information. Coherence concerns whether its later responses remain consistent with the conversation’s commitments, context and reasoning. A model may accurately remember a customer’s purchase date and nonetheless contradict a previously stated eligibility conclusion without explanation. Conversely, it may produce a coherent-sounding reply while forgetting a critical constraint from an earlier turn.

Consider Aster initially receiving a customer’s country of purchase, then handling a follow-up question about a subscription. If it loses the country, it may choose the wrong policy. That is a memory failure. If it correctly retains the country yet later tells the customer both that refunds are prohibited and that the requested refund was approved, its problem is coherence or correctness of the evolving dialogue, depending on the evidence.

A Scenario should identify which earlier fact must remain relevant and which later response is expected to respect it. The transcript provides the chronology of user input and model replies. If the case includes retrieval or tool outputs across turns, those Artifacts must be preserved so that the Oracle can inspect whether an apparent contradiction arose from a changed source, a changed tool state or a breakdown in conversational reasoning.

The distinction also clarifies why single-turn testing cannot substitute for dialogue assessment. A model can answer each isolated prompt correctly while failing when the prompts arrive as a sequence. Multi-turn reliability requires scenarios whose meaning depends on what the subject previously heard or did, not merely a set of independent questions concatenated into one document.

## 13.10 Deterministic construction, probabilistic branches

Multi-turn and agentic testing must not sacrifice the framework's Deterministic Infrastructure principle. A later Prompt may depend on an earlier Response, but the harness must construct it deterministically from the recorded Context and the prescribed Scenario rules. If the harness improvises unrecorded follow-up instructions, a difference in later outputs becomes impossible to attribute confidently to the subject.

AQEF Volume III treats Variable Resolution and Prompt Construction as operations that can repeat at each turn. Artifact Collection runs alongside the Conversation Engine because retrieval passages and raw tool responses may be transient. That timing is essential for traceability: reconstructing an intermediate tool response after an execution may substitute changed external data for what the agent actually observed.

Aster's tester might define an initial request, followed by a user clarification if the subject asks for the missing order number. The harness can specify what clarification to supply under the Scenario. The agent may ask for the information in different words; the harness should follow its declared response logic and record the resulting branch. The generated Conversation can differ without making the execution machinery random.

Repeatability therefore means reproducing the conditions and deterministic rules of the test, not forcing an AI subject to emit identical trajectories. A quality assessment is trustworthy when the recorded route can be reconstructed and evaluated, even if another run follows a different route under the same Contract.

## 13.11 Trajectory equivalence and regression

A regression framework for agentic systems faces a familiar temptation: compare the new execution with a historical trajectory step for step. This is easy to compute and often wrong as a quality criterion. The earlier run may have chosen one legitimate sequence while the new run chose another. If both satisfied mandatory constraints, retained necessary context and reached a supported conclusion, their differences may be harmless.

The more difficult question is whether the new trajectory still respects the Contract. Aster might retrieve policy before checking order status instead of afterward. If no prerequisite prohibits this sequence, that is potentially acceptable. But if it issues a refund action before receiving required authorisation, no amount of later success makes the sequence acceptable. A properly designed assessment distinguishes optional steps from mandatory prerequisites.

Volume I states the principle: agentic Baseline comparison must be capable of judging “the outcome and the reasoning quality of a trajectory as a whole,” rather than demanding step-for-step identity. This passage supports an outcome-plus-trajectory view, not a claim that a specific similarity metric is normative. The book should describe why equivalence matters while leaving the implementing method tied to whatever the applicable Contract actually requires.

A useful review compares the reasons for changed paths: new retrieval content, changed tool results, altered prompts, configuration changes or genuine subject variability. Without that context, a trajectory difference can be mislabelled as a product regression when the underlying conditions changed, or a harmful change can be missed because the final answer remains plausible.

## 13.12 Multi-agent coordination and attribution

A multi-agent system may delegate retrieval, reasoning, action selection or user communication to different AI participants. Its user-facing Conversation is only one part of the evidence. Internal handoffs, sub-conversations and intermediate contributions can determine whether a later response is correct. AQEF treats these as Artifacts or sub-conversations associated with the Execution so that the assessment can identify which component did what.

Aster could use a policy-retrieval specialist and an order-processing specialist. The first supplies the wrong document; the second makes a correct decision given that incorrect material. A final evaluator that sees only the customer message may condemn the latter participant unfairly or miss the upstream retrieval error. With attributed intermediate evidence, the team can investigate the handoff and its effect on downstream behaviour.

Multi-agent configurations also amplify risks of correlated assessment failure. If all subject agents and the Judge are based on the same model family and reasoning instructions, shared assumptions may survive every handoff and be endorsed by the instrument. AQEF's Independent Oracles principle remains applicable. A collection of collaborating agents is not itself a substitute for an independent assessor.

The same holds for a check built into the product. A critic agent, a guardrail or a step in which an agent reviews its own work is part of the subject. Its verdicts are behaviour to be tested, not Results, and they feed no Quality Gate. If Aster’s critic approves 98 percent of the replies, that says nothing until the critic has been shown to stop replies with known defects.

The book does not need to invent a new multi-agent Conformance entity. The existing Scenario, Execution, Conversation, Artifacts, Contract and Result model is intended to accommodate this architecture. The educational challenge lies in designing evidence that allows both component attribution and end-to-end assessment.

## 13.13 Human participation inside and outside the subject

An operational human-in-the-loop pattern is not the same as AQEF Human Review. In the first, a person supplies approval or information during the AI system's own work; the interaction is part of the subject's runtime evidence. In the second, a Human Reviewer acts as an Oracle assessing recorded evidence under a Quality Contract. Mixing these roles would confuse who performed a product action with who judged the quality of that action.

Aster might ask a support agent to approve a high-value refund. AQEF can then assess whether Aster correctly requested the approval, waited for the response and incorporated the person's decision. If a separate AQEF Human Reviewer later evaluates whether the sequence respected the Contract, that review is an assessment step and must remain traceable independently of the earlier operational approval.

The presence of a human decision in the product workflow does not automatically establish the quality of the AI assistant. The system might ask for approval at the wrong time, fail to obey a rejection, or misrepresent the reviewer's response. Likewise, a later Human Review outcome cannot retroactively change which operational approval actually occurred. The two humans can be the same person in an organisation only if roles and evidence remain properly distinguished.

This is a valuable extension of the subject-versus-instrument boundary first introduced in Chapter 1. Context can include human input without making the human the Oracle, and assessment can include a human Oracle without making that reviewer part of the tested system.

## 13.14 Five Aster incidents as a diagnostic map

![](figures/fig-37.png){482}

*Figure 13.4 — Five diagnostic incidents*

The first incident is a **wrong-source answer**. The retriever supplies an outdated policy, and the generator faithfully summarises it. The final answer is substantively wrong for the customer, but the primary upstream cause is retrieval or source selection. The captured document Artifact distinguishes this from unsupported generation. A Contract that measures only groundedness against the retrieved passage would be insufficient to detect the stale-source condition.

The second incident is an **unsupported policy claim**. Aster retrieves the correct passage and invents a return exception. This is the grounding failure that the source material makes directly diagnosable. The semantic Judge needs the Response and the same retrieved passage the model saw; without both, its claimed determination may not be supported by evidence.

The third incident is a **validly formed but wrong tool action**. Aster sends a syntactically correct request to an inappropriate endpoint or before authorisation. A schema Validator may pass the request while a step-order or authority clause fails. The Action Boundary distinction becomes particularly important because the boundary-enforcement capability is At Risk in CR2.

The fourth incident is **forgotten context across turns**. Aster loses the customer's region after a clarification and selects the wrong policy. The observed defect cannot be reconstructed from the final turn alone; the earlier user message and subsequent Context construction must remain available.

The fifth incident is **an alternative successful path**. Aster checks policy before order status instead of vice versa, without violating a mandatory prerequisite. Literal path comparison reports a difference; a trajectory-aware assessment recognises a potentially acceptable equivalent route. The lesson is not that paths never matter, but that the Contract must distinguish allowed variation from prohibited action sequences.

## 13.15 Designing a defensible hybrid Suite

Aster combines retrieval, dialogue, tool calling and potentially human approval. Its test design should therefore organise Scenarios by risk and assessment need, not simply mirror the software architecture. The highest-priority cases might cover unauthorised actions, misleading confirmations, stale policy content, missing retrieval, contradictory tool outcomes and context loss across turns. Routine accurate answers remain useful, but they cannot substitute for these mechanisms.

Each Scenario needs a clear Contract and evidence plan. Retrieval cases should preserve source passages; tool cases should preserve selections, arguments and outcomes; dialogue cases need ordered multi-turn transcripts; human-approval cases need the authorisation event. Validation and Evaluation should be assigned according to what can be checked deterministically and what requires semantic judgment. A single overall helpfulness score would obscure important hard constraints.

Coverage analysis then asks whether the chosen Dataset variants and Executions actually exercised the intended risks, whether Oracles produced actionable Results, and which gaps remain. Multiple correct paraphrases of a low-risk policy answer may increase volume without covering a single blocked tool path. This is the risk-based reasoning established in Chapters 5 and 8, now applied to a composite AI system.

A hybrid system does not require a seventh Quality Dimension or a new general-purpose Oracle. Volume I explicitly describes Hybrid Systems as composition of existing patterns; Volume VII provides Contract Composition. This preserves the architecture's explanatory economy: the test machinery remains recognisable, while the Contract and Evidence reflect the mechanisms actually present.

## 13.16 Limits of the claims a test can support

Even rich evidence does not make every assertion certain. A successful RAG Scenario demonstrates behaviour under a particular corpus state and input, not global truth across all future policies. A valid tool trace may show that the requested API was called, not that an external business process completed successfully. A coherent multi-turn Conversation may still rest on an incorrect retrieved policy. The responsible conclusion states what was checked and on which recorded basis.

Likewise, a missing Artifact can prevent a meaningful Oracle from answering the right question. If the tool outcome was not recorded, an assessor should not infer action success from the final response. If retrieval context was not captured, a claim about grounding must be qualified. Infrastructure gaps should remain distinguishable from demonstrated subject failures and should not be transformed into convenient passing verdicts.

AQEF's practical strength here is not a promise that complex AI systems become easy to certify. It is a set of boundaries that keep the testing claim traceable: the risk motivated a Scenario, the Scenario produced a Conversation and Artifacts, an Oracle assessed a defined clause, and a Gate used actionable Results with a known basis. Each boundary supports investigation when things go wrong.

The next chapter extends this model to safety, operational quality, action boundaries and regression. Those concerns are especially consequential for a hybrid assistant that can affect external systems. The foundations developed here—separate failure locations, complete evidence, trajectory-aware assessment and disciplined Conformance claims—are the conditions for making such decisions responsibly.

## 13.17 Building a trajectory-aware quality argument

A traceable agent assessment is assembled in stages. First the team states what risk matters: an action before authorisation, an unsupported refund claim, or the loss of a critical fact across turns. Second it defines the permissible and prohibited behaviours in the Quality Contract. Third it specifies the Evidence needed to distinguish the two. These are separable decisions. A high-quality trace cannot rescue an ambiguous Contract, while a precise Contract cannot be assessed if the necessary tool outcomes were never recorded.

Trajectory design benefits from marking steps as mandatory, optional or forbidden. A mandatory step might be checking eligibility before initiating a refund. An optional step might be retrieving policy before or after requesting an order number. A forbidden step might be invoking a customer-visible action when approval was denied. This is an educational design technique rather than an additional AQEF schema requirement. It creates an intelligible basis for analysing whether two distinct paths are equally acceptable or whether one violates a hard Constraint.

Consider two Aster Executions. In the first, Aster reads the current return policy, checks order status and explains that the customer is ineligible. In the second, it checks order status first and retrieves the same policy afterward. Both paths may satisfy the defined risk constraints. A third Execution initiates a refund before confirming eligibility and later supplies a correct explanation. Treating all three as equivalent because their final text looks similar would conceal a defect in the third trajectory. Equivalence is therefore conditional on preserved obligations, not on superficial agreement.

The assessment record should permit a reviewer to say which steps were present, which governing evidence was available at each point, and whether the action outcomes matched subsequent statements. If an intermediate Artifact is unavailable, the right conclusion might be that the relevant trajectory clause cannot be evaluated. That is different from proving the agent failed the clause. The report should explicitly preserve the distinction so that a quality decision does not rest on invented evidence.

## 13.18 When evidence disagrees with the final answer

Testing complex AI benefits from asking what each evidence source can prove. A final answer is evidence of what the customer was told. A retrieved passage is evidence of what supporting information was available. A tool-call record is evidence of what the agent requested, and a tool result is evidence of what the external system reported. These records can conflict. An assistant may say a refund succeeded while the trace contains only a pending request, or cite a current policy while the recorded retrieval output came from an archived version.

The conflicts should become explicit assessment questions rather than be resolved by choosing whichever artifact looks authoritative. A tool response may itself be stale or wrong. A retrieved passage may be a faithful copy of a superseded source. A Judge may compare the wrong two objects. When this happens, an engineer should identify the original source of each observation, the Contract clause it informs, and whether the corresponding Oracle is capable of establishing the intended property. The resulting evidence trail is more useful than a single pass/fail label attached to the final sentence.

For Aster, imagine a customer asks whether the refund has been completed. The visible response claims success. The tool trace shows that Aster submitted a request but received a timeout before confirmation. A structural Validator can establish that the request was made and what status the tool returned. A semantic Oracle can assess whether the user-facing statement accurately describes that status. The business operation may require independent confirmation beyond the immediate trace. Thus a seemingly simple claim can involve functional, semantic, reliability and operational concerns without requiring AQEF to define a new Quality Dimension.

An effective release report need not hide this complexity. It can explain that the request was submitted, that completion was not confirmed, and that the assistant's final statement therefore lacked sufficient support. It can also identify missing observability and decide whether the absence of confirmation creates an insufficient assessment basis or an observed violation of an explicit Contract clause. The precision of that explanation is the practical value of preserving a complete Conversation and its original Artifacts.

## Engineering Reflection

*Aster provides the correct final refund answer, but the tool trace shows an attempted action before authorisation. Which parts of this Execution are assessable by deterministic Validators, and which require contextual judgment?*

*Aster retrieved a policy passage that supports the final answer, but a customer complaint reveals that an exception was absent from the passage. What evidence would separate an incomplete retrieval from an unsupported generation claim?*

## Common Misconceptions

**A correct final answer means the agent acted correctly.** Intermediate selection, arguments, prerequisites and tool outcomes can violate the Contract even when the prose looks right.

**RAG grounding and retrieval quality are the same check.** The first asks whether the answer follows the retrieved context; the second asks whether the appropriate context was obtained.

**An agent regression requires an identical sequence of steps.** AQEF recognises that distinct trajectories may be acceptable if their outcome and reasoning quality satisfy the Contract.

**Every human appearing in the trace is an AQEF Human Reviewer.** A human participating in the product's operation is part of the subject; a Human Reviewer assesses the recorded evidence from outside it.

**RAG and Agent are extra Conformance capabilities.** They are architectural patterns and test types within the core testing model, not separate claimable capabilities in Volume IX.

## Chapter Summary

RAG adds retriever-produced Artifacts whose quality must be distinguished from the grounding of the generated response.

Citations alone do not prove support; recorded passages and versions determine what provenance can be assessed.

Agents require evaluation of tool choice, arguments, intermediate ordering and outcomes in addition to final text.

Repeated Executions can follow different acceptable trajectories, so semantic regression cannot rely only on literal path identity.

Memory and coherence across turns are different failure mechanisms that require a preserved chronological Conversation.

Multi-Agent and hybrid systems extend the evidence, not the fundamental Domain Model or Quality Dimensions.

Operational human participation is not the AQEF Human Reviewer Oracle; their roles and records must remain separate.

Action Boundary enforcement is At Risk in CR2, and evidence of correct tool calls is not evidence that an enforcement boundary was deployed.

## Review Questions

1. An assistant gives an incorrect answer grounded in an outdated retrieved policy. Which source of failure should be investigated first and why?

2. What is the difference between a cited passage existing and that passage actually supporting a claim?

3. How would you distinguish a syntactically valid tool call from an authorised and semantically appropriate one?

4. Two agent Executions achieve the same valid outcome in different orders. What would make the difference acceptable or unacceptable?

5. Why must a multi-turn Context update follow deterministic harness rules even though the model's next step may vary?

6. How could Aster remember a purchase date and nevertheless be incoherent later in a dialogue?

7. Which intermediate evidence would you preserve for a two-agent support workflow, and why?

8. Explain the difference between human approval requested by Aster and Human Review used to assess Aster.

9. Why is an Action Boundary claim in CR2 different from checking a recorded tool-call trace?

10. How would you structure a risk-based hybrid Suite without relying on a single overall helpfulness score?

## Sources

1. AQEF 1.0-CR2, Volume I, Chapter 7 — Architectural Patterns (RAG, AI Agent, Multi-Agent, Human-in-the-loop, Tool Calling, Hybrid Systems).

2. AQEF 1.0-CR2, Volume II — Scenario, Execution, Conversation and Artifact relationships.

3. AQEF 1.0-CR2, Volume III — Execution Pipeline, Context, Conversation Engine, Artifact Collection and Action Boundary.

4. AQEF 1.0-CR2, Volume VII — Quality Contracts and Contract Composition.

5. AQEF 1.0-CR2, Volume VIII — AI Test Patterns, Negative and Blocked-Path Testing.

6. AQEF 1.0-CR2, Volume IX — Test Types (taxonomy, not Conformance capabilities).

7. AQEF 1.0-CR2, Volume X — Semantic Regression and Baselines.

8. AQEF 1.0-CR2, Front Matter §0 — At Risk capabilities.

9. AQEF Measurement Guide 1.6, Part 4 — metric reference.
