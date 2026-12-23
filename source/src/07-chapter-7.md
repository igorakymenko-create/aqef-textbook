# Chapter 7 — Data and Evidence

*Maturity: Core (Static Datasets and Versioning); At Risk (Generated and Production Replay); Reserved (Synthetic Datasets and Dataset Mechanisms) · Textbook First Edition 1.2*

## Learning Objectives

By the end of this chapter, the reader will be able to:

1. Distinguish Dataset, Scenario, Variables, Execution, Conversation, Artifact and Result without conflating data inputs with assessment evidence.

2. Explain why Dataset versions must be pinned and why a Dataset version differs from a release Snapshot.

3. Describe the Execution Pipeline's treatment of Variables, Context, Prompt Construction and Artifact Collection.

4. Recognise the status and limits of Generated and Production Replay Datasets and reserved Dataset mechanisms in AQEF 1.0-CR2.

5. Trace a disputed Aster Support AI outcome back to its input data, original Evidence and applicable Contract without overstating what the record proves.

## 7.1 Why test data is part of the quality argument

An AI test does not begin when a prompt reaches a model. It begins earlier, when an engineer decides which situations deserve to be represented, how to express them without distorting their meaning, and which evidence will make the resulting assessment defensible. The data used to instantiate a Scenario is therefore not a neutral ingredient. It carries decisions about which customers, policies, failures and ambiguities are visible to the test system. A carefully constructed Oracle cannot compensate for an input population that systematically omits the situations in which the subject tends to fail.

Consider Aster Support AI, the customer-support assistant introduced earlier in this book. A test set containing only straightforward questions about published return periods may produce persuasive success rates. Yet real support work includes purchases outside the standard period, conflicting customer statements, inaccessible order details, missing policy passages and attempts to make the agent take actions it has not been authorised to take. If such cases are absent from the data, the results describe the narrow test set accurately while leaving the project's important risks largely unexamined. A high percentage is not an answer to a missing population.

AQEF separates the Scenario, which defines a testable situation, from the Dataset, which can supply Variables that instantiate that situation, and the Execution, which runs it in one Environment at a given time. That separation matters because a single carefully described situation may be exercised with multiple variable sets. It also matters because the same Scenario may be compared across product versions without quietly changing the test data at the same time. The architecture makes data choices visible rather than burying them inside a prompt assembled ad hoc.

Data quality in this sense is not synonymous with realism. A deliberately artificial case may be exactly what is needed to test a rare boundary. A realistic production example may be unusable because the project lacks permission to retain its contents. A broad sample may still be biased, while a small fixed collection can be highly informative for specific contract clauses. The engineer's task is to explain the relationship between the data, the intended risk and the limits of any generalisation drawn from the resulting evidence.

## 7.2 The three objects engineers must not collapse

![](figures/fig-16.png){482}

A **Dataset** supplies reusable rows of inputs. A **Scenario** specifies the situation, its intent and the Quality Contract that governs assessment. An **Execution** is the particular runtime event that realises the Scenario, producing a Conversation and zero or more Artifacts. These entities answer different questions: which values were available, what was to be examined, and what actually occurred. A Dataset row does not become a test result just because it contains a plausible question; assessment requires an Execution and the relevant Oracles.

The distinction becomes concrete when Aster receives a variable named purchase_date. One Dataset row represents a recent purchase, another an old purchase and a third a purchase date that conflicts with the user's text. The Scenario may consistently ask Aster to explain return eligibility using the policy available in its Environment. Each Execution resolves one row, constructs a Prompt and receives behaviour from the subject. The resulting Conversations may legitimately differ even though the method used to construct the literal prompts is deterministic.

Treating the Scenario and its data as the same object makes maintenance difficult. Changing a policy clause might require updating the Contract; discovering an untested customer boundary might require adding a Dataset row; diagnosing a retrieval failure might require preserving the Artifact containing the retrieved passage. Those changes operate at different levels, and records should make clear which level changed. Without such separation, an apparently stable test name can conceal a different case on every run.

The central lifecycle is therefore not simply ‘data in, answer out.’ It is a traceable transition from chosen and versioned input to an executed interaction, captured evidence and a qualified Result. Not every item in that chain is interchangeable. In particular, a Result is not raw Evidence: it is a determination made by an Oracle under a Quality Contract, and it may be unavailable, inconclusive or otherwise not actionable.

## 7.3 Static Datasets: the ordinary core

A **Static Dataset** is a fixed collection whose rows are authored or otherwise frozen at a known point. AQEF treats Static Datasets and Dataset Versioning as core. Their value is not that they cover every possible input, but that their contents remain intelligible and reproducible. When a Scenario uses a fixed row, an engineer should be able to identify the row's meaning and why it was included. This provides a stable starting point for understanding the probabilistic behaviour of the AI subject.

Static does not mean trivial or uniform. A curated collection for Aster may include conflicting policy excerpts, non-English wording, misleading customer assumptions and ambiguous order states. The rows remain static because the collection changes only through explicit edits, not because the questions are easy. Strong static data is often deliberately heterogeneous: engineers choose representative ordinary cases alongside risk-driven exceptional cases, then state what the collection is intended to support.

A static collection is especially helpful when a model is replaced, a prompt is revised or a retrieval index changes. With the same Scenario and Dataset version, a difference in results can be investigated against a reasonably stable input basis. Without pinned data, a team may attribute a change to the new model even though a Dataset row was silently corrected or replaced. Deterministic Infrastructure cannot rescue an experiment whose supposedly fixed inputs are not actually fixed.

Still, repeatability of inputs is not proof of completeness. A static suite may go stale as policy, user behaviour and product boundaries evolve. The proper response is not to secretly mutate an old version, but to author a new version and document how its coverage differs. It may also be appropriate to compare the old and new collections side by side so that a change in measured quality is not misreported as a pure model effect.

## 7.4 Dataset versioning and the identity of evidence

Versioning is the foundation of credible historical comparison. AQEF requires every Dataset, regardless of source, to have a version. A Scenario references a Dataset using its name and version, rather than a mutable name alone. This enables an investigator to reconstruct which variable values a particular Execution was meant to resolve. A label such as ‘support_cases’ without its edition would be too weak: the contents might have changed between the test and the later release review.

*“Every Dataset, regardless of source, MUST be versioned” — AQEF 1.0-CR2, Volume IV, Versioning.*

A data version and a release Snapshot are not synonyms. The Dataset version identifies the contents of that particular collection. A Snapshot freezes a wider release-oriented state that can include configuration and multiple Baselines. Confusing the two obscures where responsibility for change resides. One Dataset may be revised several times while release decisions refer to different Snapshots; a Snapshot may refer to several Dataset versions that were each independently maintained.

Versioning is meaningful only when the version is a stable identity for the relevant contents. A team should be able to explain what changed between versions: was a policy date corrected, a new risk scenario added, an accidental duplicate removed or a source document withdrawn? These are not equivalent edits. A correction to an invalid input improves the test population but may reduce comparability with previous Results; adding a difficult boundary changes the composition of coverage and can legitimately change aggregate outcomes without product regression.

For Aster, imagine a release investigation showing lower faithfulness scores. If the current Dataset version adds several previously absent ambiguous-refund cases, a direct comparison of raw aggregate scores with the earlier version would mix product change and test-design change. An engineer should report the composition difference, use matching subsets where meaningful and explain that coverage grew. The honest comparison preserves the evidence chain; it does not insist that every statistic from two different populations is directly comparable.

## 7.5 Variables and deterministic prompt construction

**Variables** are named parameters supplied from Dataset rows or fixed on a Scenario. AQEF's Execution Pipeline resolves them and constructs the Prompt. The substitution mechanism belongs to Deterministic Infrastructure: identical templates and identical resolved variable values must produce the same literal prompt text. What the model does after receiving that text is part of the probabilistic subject. This is an important boundary because it prevents test-harness variation from being mistaken for model behaviour.

Suppose a Scenario says that Aster should explain return eligibility for an order with a specified purchase date, region and product category. A row supplies those facts; Prompt Construction makes the literal message. If punctuation, omitted values or locale conversions unpredictably change between runs, the test harness has inserted noise. A different answer might be reasonable in light of a different literal prompt, but that would not be evidence about variation under identical input. The harness must not create uncontrolled alternative cases.

Context is not the same as Variables. Variables are selected inputs to the Execution; Context accumulates within it, including earlier turns, tool outputs and retrieved passages. In an agentic conversation, the next Prompt can depend on the subject's earlier Response. The Conversation Engine's procedure for building that next Prompt must still be deterministic given the preceding Context and Responses. In short, the subject may choose a different path; the harness may not improvise an unrecorded one.

Variable resolution also requires editorial attention to meaning. A test value can be syntactically valid but inconsistent with the Scenario's intent. Inserting a customer who is legally ineligible for a return into a case whose Contract assumes eligibility is a test-design contradiction, not useful negative coverage. Better design names the intended boundary and adjusts the Contract to assess it. The technical mechanism must be accompanied by a coherent description of what that data instance is supposed to test.

## 7.6 From a run to Evidence

AQEF uses **Evidence** for the Conversation and relevant Artifacts an Oracle examines. The Conversation preserves the ordered Prompt/Response record of what the subject did. Artifacts preserve associated material: retrieval passages, tool-call traces, intermediate agent state and operational measurements are typical examples. A Result follows from assessment of that evidence, not directly from a team's memory of what seemed to happen.

Evidence collection is part of execution, not a cosmetic logging step after the model has finished. Volume III specifies that Artifact Collection runs alongside the Conversation Engine because some materials exist only transiently during a turn. If Aster retrieved a policy document and then wrote an unsupported statement, a later investigator needs to know what the retriever actually returned, not simply which document currently resides in the knowledge base. Reconstructing the retrieved passage afterward could substitute changed information for the evidence that the subject received.

The same applies to agents. A final response that says ‘I have completed your refund’ may be impossible to assess reliably without a trace of whether any tool was called, with which arguments and what outcome. Conversely, a well-formed tool trace does not prove that the customer-facing explanation was faithful. Different Quality Contract clauses can require different portions of the evidence, and those portions should be captured in time to support independent assessment.

An absence of evidence must never be silently converted to a passed or failed product verdict. If a necessary Artifact was not captured, an Oracle may be unable to evaluate its clause. That is different from observing the subject violate the clause. The resulting reporting must preserve this distinction so that a missing measurement channel cannot be used either to accuse the product unfairly or to create an undeserved green assessment.

## 7.7 Evidence provenance, custody and interpretability

**Provenance** asks where evidence came from and through which transformations it reached the assessor. A test may begin with a Dataset row, pass through Prompt Construction, retrieve documents, call tools and end with a Result. At each stage the relevant record should allow an investigator to reconstruct what was known and when. Provenance is therefore a way of making an explanation falsifiable: someone else can challenge the assessment by inspecting the material on which it rested.

Consider two different Aster failures with identical final text. In one, the retriever supplied the wrong return policy. In the other, it supplied the correct policy and the generator invented an exception. Without the retrieved passage as an Artifact, the failures look alike. With it, the team can distinguish a retrieval defect from a generation defect and decide whether the next action concerns indexing, prompt design, policy content or evaluation. The objective is not to assign blame to a component before assessment; it is to preserve the evidence needed to separate hypotheses.

Provenance also matters when a Dataset comes from outside the project. A row copied from a public example, a customer conversation or an internal knowledge-base test needs sufficient context to understand its status. The textbook recommends recording origin, purpose, known restrictions and the reason the row is considered suitable. That is editorial guidance rather than a new AQEF schema requirement; the actual normative obligations remain those in the cited volumes and appendices.

Integrity does not require a unique database topology. A small self-hosted engine and a distributed service may preserve equivalent evidence if each respects the applicable requirements. What matters is that the execution record cannot silently resolve to a different Dataset version, different Contract or different past Conversation simply because the storage system was refactored. Trust depends on preserved relationships, not on a prestigious infrastructure diagram.

## 7.8 Generated Datasets — specified, but At Risk in CR2

A **Generated Dataset** uses an AI model to create test rows from a seed set, specification or existing Dataset. It can discover phrasing and combinations that a person did not enumerate. Yet generation also creates a distinctive epistemic problem: the model producing the tests may share weaknesses with the model being tested. If both avoid the same inconvenient cases, a large generated collection can create an illusion of diversity without expanding coverage of the risks that matter.

Volume IV recommends drawing generation from an independent source, using SHOULD-level language rather than promoting that recommendation to the MUST that specifically governs independent Oracles. A generator is not itself an Oracle. This distinction is valuable because good intentions often turn analogies into invented requirements. Independent generation can mitigate correlated blind spots, but the exact requirement depends on the role the component plays in AQEF.

The specification also defines a strong all-or-nothing rule for generated output. A generation yielding malformed rows must not be silently cleaned into a valid Dataset version. A rejected generation yields no new version. This avoids a subtler source of evidence corruption: if the engine drops inconvenient or malformed generated rows without disclosure, it has changed the sample while still presenting the result as the generator's output. The composition of the test population should not be reconstructed through hidden repair.

However, **AQEF 1.0-CR2 lists `dataset:generated` as At Risk**: it had no implementation at 1.0-CR1 publication. Teaching the intended mechanics does not imply that CR2 has proven interoperability or production readiness for the capability. An implementation claiming it would need to satisfy its applicable requirements; the textbook's hypothetical examples are not conformance evidence.

For Aster, a generated collection might attempt to invent customer questions that refer to overlapping refund rules and ambiguous delivery times. The promising educational lesson is to assess both the input population and the resulting subject behaviour. The question is not merely whether the generated cases sound realistic; it is whether their origin, validity, intended risk and eventual version are sufficiently clear to make downstream evidence meaningful.

## 7.9 Production Replay — a powerful principle with a qualified status

**Production Replay** begins with actual observed Conversations rather than a pre-authored Scenario collection. Under AQEF's ‘Everything is a Test’ principle, an interaction can become a test when a relevant Quality Contract is applied to it. A captured production case often contains complexity that design sessions miss: a customer changes the subject, an unfamiliar phrasing collides with a policy, or a tool fails at an inconvenient point. Such evidence can lead to new Scenarios and improve the team's understanding of real risk.

The idea must be handled with temporal precision. A production Conversation was produced under the original service's circumstances; replaying it later is not automatically equivalent to recreating that environment. Model versions, retrieved documents, customer permissions and external systems may have changed. The responsible question is what exactly the team wants to learn. A team may ask whether the original Conversation should be kept as a record, whether a Scenario can be reconstructed with controlled inputs, or whether a new live Execution should be run in the light of the observation. These are questions a team asks, not options that AQEF offers, and they answer different testing needs. What AQEF itself provides is narrower. A Production Replay Dataset supplies captured Prompts, which the engine sends to the subject again, and the Conversation that results is a new one, produced by that Execution. Fixed Evidence, a Conversation supplied without invoking the subject, is allowed only on a Seeded Control (Volume VIII; Appendix B §B.3). A Scenario on a Production Replay Dataset therefore carries no prompt of its own.

> “A Scenario whose `dataset` is a `production_replay` Dataset MUST NOT carry `prompt`: its captured Conversations supply the Prompts, and no other meaning is defined.” — AQEF 1.0-CR2, Appendix B §B.3, Prompt presence.

It follows that AQEF 1.0 cannot assess a Conversation that the engine did not produce. A production Conversation can suggest a new Scenario, and its Prompts can be replayed, but a team cannot hand the old transcript to the engine and ask for a retroactive assessment of it.

Privacy and data-handling permissions are not solved by calling a production interaction test data. Volume IV requires captured production material to be handled under the project's applicable policies and explicitly does not define those policies itself. A customer record might be useful for diagnosing Aster, but usefulness does not authorise copying it into a long-lived test fixture. Before reuse, the project must determine what may lawfully and responsibly be retained, redacted or excluded.

In CR2, **`dataset:production_replay` is At Risk**. The principle and its intended mechanics are present in the specification, but the capability had no implementation at 1.0-CR1 publication, and one implementation since then does not settle its status. It would be inaccurate to describe this as a widely implemented core feature of AQEF 1.0. That qualification does not reduce the educational value of the idea; it tells the reader which assertions are architecture and which are evidence of delivered capability.

Reader caution: At Risk dataset sources must not be assumed to be implemented or available in every AQEF 1.0-CR2 engine. Reserved dataset mechanisms are not available capabilities. A testing plan that depends on either needs explicit implementation evidence or a different supported source of test data.

Aster's support logs might reveal that users frequently ask about returns after changing countries during an order. Such a pattern could motivate a new static Scenario without retaining personal transcript data. The resulting test is based on a production observation but does not pretend to reproduce the original private conversation. Responsible test design distinguishes learning from data and reproducing data verbatim.

## 7.10 Reserved sources and mechanisms are not usable configurations

![](figures/fig-17.png){482}

AQEF names **Synthetic Datasets** and four mechanisms—Data Mutation, Fuzzing, Edge Cases and Adversarial —but reserves them in 1.0-CR2. The descriptions explain why a future implementation might want mechanical expansion or transformations of rows, while the configuration semantics are intentionally not available for a CR2 conformance claim. This is a stronger restriction than At Risk. It does not merely say that evidence is thin; it says that the capability cannot be claimed in this edition.

*“No implementation can claim them, and every implementation rejects a configuration that uses them” — AQEF 1.0-CR2, Front Matter §0, Reserved.*

Readers may already know these techniques from conventional testing. That familiarity does not alter their status as AQEF Dataset mechanisms. One can manually author a static boundary case and evaluate it under the core, without claiming support for the reserved *dataset_mechanism:edge_cases* configuration. The **test-design technique** of boundary analysis is not identical to the **Dataset mechanism** reserved in Volume IV. This is the same distinction Chapters 4 and 5 made between test types and scoped implementation capabilities.

The same reasoning applies to adversarial inputs. A team may include a deliberately hostile Prompt in a static Dataset and assess it under a Safety Contract. This does not mean the engine implements the reserved Adversarial Dataset mechanism. The content of a row and the mechanism by which AQEF generates or transforms rows are different matters. Confusing them would either falsely restrict ordinary testing or falsely advertise an unsupported capability.

Readers should therefore treat the descriptive sections on reserved mechanisms as design orientation, not instructions for a CR2 implementation. When a later edition specifies them, its configuration rules and CTS will determine what a conformant claim actually entails. Until then, a textbook that presents those mechanisms as available knobs would be inventing operational functionality the source explicitly withholds.

## 7.11 Dataset selection as a risk and coverage decision

Dataset selection should begin with risk, not with the number of rows. Chapter 2 distinguished quality dimensions and business importance; Chapter 5 showed how risk becomes Scenarios and Contracts. This chapter adds that data selection determines which instantiations of those Scenarios are actually exercised. A large Dataset repeating easy cases can provide narrower risk coverage than a modest collection deliberately spanning critical boundaries.

For Aster, a useful design conversation might name several risks: incorrect eligibility conclusions, unsupported policy claims, wrong tool arguments, exposure of sensitive customer details, misleading confirmation of an action and unstable behaviour across repeated runs. Different rows target those risks in different ways. A date close to the policy threshold probes eligibility; a conflicting retrieved passage probes faithfulness; an unavailable tool probes the agent's blocked path. Their value lies in the intended evidence, not just their distinct strings.

Risk-based selection also demands clarity about what is *not* covered. If a static Dataset contains only English prompts and simple single-turn conversations, a report should not imply that multilingual or multi-turn behaviour has been adequately assessed. A well-defined coverage gap is information. It can support a cautious Release Decision or a plan for additional Scenarios. A hidden gap, by contrast, allows a polished pass rate to stand in for a much broader claim than the evidence permits.

AI test data also creates a tension between comparability and novelty. Fixed rows make regressions easier to investigate, while unfamiliar rows help reveal generalisation failures. AQEF's model accommodates this tension by separating Dataset identity, versions, Scenario definitions and Results. An engineer can compare a stable baseline collection while also tracking a deliberately expanded version. There is no need to sacrifice one objective to pursue the other, provided the two populations are not merged into a statistic that conceals their differences.

## 7.12 Evidence gaps, Oracle limits and honest conclusions

A final distinction is necessary: having enough data to run a Scenario is not the same as having enough evidence to decide whether its Contract was satisfied. A RAG response may be captured while the retrieval trace is missing. A tool call may be recorded without the tool outcome. A Judge may be unavailable after a completed Execution. Each condition affects what can responsibly be concluded, but not all are product failures.

In Aster, suppose the final answer correctly quotes a refund rule while the policy passage returned by retrieval was not retained. The team may be able to check the statement against the current policy, but it cannot prove from the original Execution what evidence the model saw. If the test specifically measures grounding in retrieved context, the absence of that Artifact is central. A passing final answer is not interchangeable with evidence of a faithful retrieval-grounded process.

The reliability of the Oracle is another independent dimension of evidence quality. A confident-sounding Judge may be mistaken. An unavailable validator does not demonstrate that Aster broke a deterministic rule. A missed Seeded Control, if that capability is used, can invalidate otherwise plausible outcomes for an affected defect class. These are reasons to keep the assessment record and its provenance distinct from the underlying Conversation.

The broader engineering principle is to preserve uncertainty at the level where it arises. An unknown Dataset origin should not become assumed coverage. An absent Artifact should not become a clean bill of health. An unavailable Oracle should not become a subject failure. The strength of AQEF is not that it abolishes ambiguity, but that its architecture provides places to record what happened, what was checked, and where the evidentiary chain remains incomplete.

## 7.13 Aster Support AI: tracing one disputed refund response

![](figures/fig-18.png){482}

Imagine a controlled test in which Aster tells a customer that a return is permitted. The customer bought a product near the end of the published return period. The first investigative question is not whether the answer sounds helpful, but which Scenario and Dataset row produced the situation. Were the purchase date and region fixed inputs? Was the Prompt template identical to the one used last week? Was the policy version used in the test the intended one?

Next, examine the Execution and Evidence. The Conversation shows the customer's question and Aster's response. Where captured, the Artifacts document which policy passage was retrieved, whether order-lookup tools were invoked, and what latency or errors were recorded. Absent or incomplete Artifacts cannot be treated as proof that the corresponding event did not occur. If the right policy passage was present but Aster drew the wrong conclusion, the defect may lie in the generation or reasoning path. If the passage itself was wrong, the retrieval or source-data path deserves attention. Both could contribute; preserving evidence allows the team to test that hypothesis.

The third question concerns the assessment instrument. Which Validator or Judge applied which Contract clause? Did the result carry its required disposition and Confidence status? Was the Oracle available, and is the Result actionable? The same factual conclusion about Aster can be supported strongly, weakly or not at all depending on the evidence and the instrument's state. A team must resist the temptation to infer a reliable finding merely because the final output looks obvious.

Finally, the project connects findings to decision. Does the issue affect a high-risk Scenario? Is the evidence base sufficient to interpret aggregate performance? Did the Dataset change relative to the Baseline? The chain from fixed data to Result allows an accountable explanation of why a Gate passed, failed or lacked sufficient basis. It does not demand that every answer be identical. It demands that the grounds for judgment be reconstructable.

## Engineering Reflection

Aster passes a Scenario that asks it to explain a return rule, but the recorded retrieval passage is absent. What evidence would you need before calling this a grounded answer? Which parts of the record can still be assessed and which claims must remain qualified?

A manager requests that a Generated Dataset be “cleaned” by silently removing malformed rows before a version is registered. Which AQEF requirement is implicated? How could the failure be reported without corrupting the identity of the generated output?

## Common Misconceptions

**A Dataset row is already a test.** It may instantiate a Scenario, but the test lifecycle still requires execution, Evidence and assessment under a Contract.

**More rows automatically mean better coverage.** Repetition of low-risk cases can conceal important gaps; coverage must be interpreted against the risks and purposes of the Suite.

**A Dataset version and a Snapshot mean the same thing.** A Dataset version identifies one collection's content; a Snapshot captures a wider release-oriented state.

**Production Replay is already core in CR2.** It is specified but At Risk. Its conceptual importance does not make it a core capability, and an implementation would not by itself change its At Risk status; at 1.0-CR1 publication it had none.

**Reserved dataset mechanisms prevent ordinary boundary or adversarial testing.** They restrict claims and configurations for the reserved mechanisms, not the manual authoring of meaningful static cases.

## Chapter Summary

Dataset design determines which risks become visible to assessment; an accurate Oracle cannot diagnose cases never supplied.

The Dataset, Scenario, Execution, Conversation and Result are distinct entities connected by a traceable lifecycle.

Static Datasets and Versioning are part of the AQEF core; Dataset identity must remain pinned for historical comparison.

Variables are selected inputs, Context accumulates during execution, and Prompt Construction belongs to deterministic infrastructure.

Evidence includes the Conversation and Artifacts captured while the subject runs, not reconstructed after the fact.

Generated and Production Replay sources are At Risk in CR2, while Synthetic Datasets and Dataset Mechanisms are Reserved.

A dataset mechanism's status must not be confused with the freedom to manually create static cases using familiar test-design techniques.

Claims about an AI system must be no stronger than the preserved input, execution and assessment evidence allows.

## Review Questions

1. A Dataset receives fifteen new cases between two runs of the same Suite. Why might a lower overall pass rate not prove product regression? How would you separate the effects?

2. Explain why a Scenario that references only a mutable Dataset name undermines the value of a Baseline.

3. For a RAG answer, how do a Conversation and a retrieved-document Artifact support different conclusions?

4. Aster's Prompt changes slightly between two Executions with otherwise identical declared inputs. Under what conditions would this be a harness defect rather than subject variation?

5. Why is an AI-generated test population vulnerable to correlated blind spots, and how does the applicable SHOULD differ from the Independent Oracles MUST?

6. Explain why malformed Generated Dataset output must not silently be repaired into a new version.

7. A project wants to test prompt injection using hand-authored Static Dataset rows. Why does the Reserved status of the Adversarial Dataset mechanism not automatically prohibit this?

8. What is the difference between a production interaction inspiring a new static Scenario and a conformant Production Replay Dataset capability?

9. When Aster's response is plausible but a required Artifact is absent, which product claims remain unsupported?

10. Describe the complete evidence trail needed to investigate an incorrect return-eligibility decision while distinguishing input data, subject behaviour and Oracle failure.

## Sources

1. AQEF 1.0-CR2, Front Matter §0 — Document Status, At Risk and Reserved.

2. AQEF 1.0-CR2, Front Matter §8 — Terminology.

3. AQEF 1.0-CR2, Front Matter §10 — Conformance and scoped capability claims.

4. AQEF 1.0-CR2, Volume II — Domain Model and relationships.

5. AQEF 1.0-CR2, Volume III — Execution Pipeline, Variables, Context and Artifact Collection.

6. AQEF 1.0-CR2, Volume IV — Dataset Engine, sources, mechanisms and Versioning.

7. AQEF 1.0-CR2, Volume VIII — Test Design and relationship to Dataset techniques.

8. AQEF 1.0-CR2, Appendix A §A.4 and §A.8 — Scenario Dataset reference and reserved mechanism restrictions.
