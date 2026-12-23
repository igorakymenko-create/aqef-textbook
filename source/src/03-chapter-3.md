# Chapter 3. Principles and Architecture

*Maturity: Core · Textbook First Edition 1.2*

## Learning Objectives

After reading this chapter, you should be able to:

1. Explain the seven Fundamental Principles of AQEF in their specified order and identify the failure each is designed to prevent.

2. Distinguish the five logical layers of the reference architecture and describe what evidence passes between them.

3. Follow a quality claim from Quality Contract through Evidence, Result and Quality Gate to a governed Release Decision.

4. Differentiate Project, Environment, Suite, Scenario, Execution and Conversation without collapsing definitions into runtime observations.

5. Explain which decisions AQEF constrains and which choices remain with an implementation or the people governing a Project.

## 3.1 From quality concerns to an architecture of evidence

The first two chapters established two linked difficulties. An AI system can produce several acceptably different responses to one request, and even a perfectly recorded response can be misjudged by the instrument evaluating it. Quality therefore cannot be reduced to a comparison of two strings, nor to a single score detached from how the score was obtained. Once this is acknowledged, the engineering challenge becomes more precise: how can an organization preserve a reliable connection between what it expected, what actually happened, how it was assessed and the action it chose to take?

AQEF addresses that connection through principles and a reference architecture. A principle explains why certain shortcuts are unacceptable; an architecture identifies which responsibilities must remain distinguishable so that those principles can be made inspectable. Neither is a substitute for the other. A beautifully drawn architecture can still conceal shared model failures, weak requirements or retrospective alteration of results. Conversely, a list of excellent principles without a stable information model leaves participants unable to agree on which record a decision actually used.

Consider Aster Support AI, the customer-support assistant introduced earlier. It retrieves policy documents, produces explanations and may use tools to update a service account. Suppose the team reports that the new release 'passed.' This sounds like an outcome, but it conceals several questions. Did the test describe authorized behavior before it was run? Was the observed tool action recorded? Was the retrieval context preserved? Was the semantic judgment made by an independent mechanism? Was the judge permitted to decide? Did the gate have enough actionable evidence? Was an exception approved by the right decision-maker? These are questions about a chain, not a single test.

The chapter's organizing idea is that a release-level claim must be reconstructible. Reconstructibility is not the same as correctness: a fully traceable but badly chosen requirement can still produce a poor product decision. The benefit of an architecture is more modest and more defensible. It makes specific claims inspectable, separates kinds of uncertainty and identifies the point at which judgment enters the process. The specification's constraints concern the implementation that represents these objects, not a certification of the team's judgment or the AI product itself.

![](figures/fig-04.png){482}

*Figure 3.1 — A chain of evidence.*

A Quality Contract defines the relevant expectation; an Execution produces Evidence; an Oracle produces a Result; Quality Gates evaluate the usable Results; and a Release Decision records the outcome of governance. This figure is a pedagogical simplification: the full architecture includes aggregates, snapshots, reports and approvals, covered later in this chapter.

The principles below appear in **exactly the order used by AQEF 1.0-CR2, Volume I, Chapter 3**. They are not interchangeable slogans. Each preserves a different boundary. Read them as safeguards against seven different ways a superficially successful testing process can produce misleading evidence.

## 3.2 Principle one: Contracts over Assertions

A conventional assertion can be extremely effective when the expected property is simple. A service should return a particular status; a calculation should obey an invariant; a payload should match a schema. The limitation appears when the assertion is also the only accessible record of the requirement. Someone reviewing the release may know that a check passed, without knowing who chose the criterion, why its threshold is appropriate, or whether a developer quietly weakened it during a repair. The issue is not code as such. It is the fusion of *what must be true* with the implementation detail of *how to check it*.

AQEF gives these responsibilities different homes. A *Quality Contract* is a declarative statement of the conditions a given behavior must satisfy, including the Oracles that will assess those conditions and the thresholds relevant to their Results. An *assertion* is one possible expression of a check inside a technical implementation. The Contract survives changes of testing mechanism; the mechanism does not thereby acquire the authority to change what the Contract means. In Aster, a requirement that refund eligibility be explained faithfully should exist as an inspectable expectation, not only as a phrase hidden in a judge prompt or a test harness.

The normative direction appears in Volume I, Chapter 3, under **Contracts over Assertions**:

> “AQEF requires expectations to be expressed as a Quality Contract: a declarative, inspectable artifact, separate from any Execution's implementation” — AQEF 1.0-CR2, Volume I, Chapter 3, Contracts over Assertions.

The textbook interpretation is that separation protects the integrity of the question being tested. A Contract does not guarantee a wise question; it guarantees a place where that question can be reviewed independently of a particular run. The later chapter on Contracts explains how requirements compose between organizational levels and how conflicts must surface rather than silently disappear.

An instructive failure occurs when Aster occasionally answers a refund question with a correct paraphrase that fails a brittle text comparison. The team could change the assertion to accept almost any answer mentioning a refund. The build becomes greener, yet no one has shown that the system is faithful to policy. By making the substantive criterion explicit, a Contract forces the team to confront the underlying decision: should the check evaluate a fixed phrase or fidelity to a source? The second may require a Judge rather than a simplistic pattern. Making the distinction visible is the principle's purpose.

A Contract's explicitness also makes disagreements productive. Product owners may care most about explaining policy clearly; compliance stakeholders may insist that a specific exception never be omitted. Those concerns can be expressed separately instead of competing in an opaque score. This does not remove governance or professional judgment. It creates an artifact through which they can be exercised and audited.

## 3.3 Principle two: Validation before Evaluation

There are two substantially different kinds of question about AI behavior. A *Validator* can apply a deterministic rule to evidence such as a schema, a forbidden pattern or a recorded latency. A *Judge* evaluates a criteria-based semantic property that cannot necessarily be settled by a fixed rule. AQEF calls the first process *Validation* and the second *Evaluation*. Their distinction has practical consequences for cost, ordering and interpretation.

The specification's explicit requirement is short:

> “Validators MUST run before Judges for a given Execution.” — AQEF 1.0-CR2, Volume I, Chapter 3, Validation before Evaluation.

The reason is not that semantic quality matters less than structural quality. Rather, a deterministic failure may make later assessment irrelevant or misleading. Imagine Aster generating an eloquent explanation inside a malformed payload that the application cannot display. A Judge might call the prose accurate, but the product still failed a required functional condition. The recorded sequence should make the functional failure visible before spending resources on semantic evaluation. That is the familiar fail-fast idea applied to two different kinds of Oracle.

There is an important boundary here. 'Validate first' does not mean 'every Validation failure proves that the AI model is faulty.' A Validator can be unavailable, can receive incomplete evidence or can reveal a harness problem rather than a defect in generated behavior. The Results model must distinguish these situations rather than turning a failed assessment process into a failed subject. Similarly, the principle is not permission to omit semantic assessment merely because convenient mechanical checks passed. A structurally valid explanation can still be false.

Volume V develops this ordering into an execution pipeline: Validators precede Judges and, where multiple Validators apply, cheapest-first is recommended. The chapter's teaching point is the underlying dependency. Before asking whether an answer means the right thing, establish that its mechanically required form and action boundaries are assessable. An implementation may optimize how separate checks are scheduled, but it cannot claim the same evidentiary meaning if semantic verdicts are silently substituted for failed mandatory validation.

The result is a richer meaning of 'passed.' Aster might pass all structural Constraints, but that is not the same as passing the Quality Contract in full. It merely means the path to the next kind of assessment is not blocked by those checks. Quality evidence accumulates through distinct obligations; it is not created by treating a single favorable verdict as universal.

## 3.4 Principle three: Independent Oracles

An *Oracle* is the mechanism that determines whether a Conversation satisfies a Quality Contract. AQEF realizes that abstract role through Validators, Judges and Human Reviewers. The Oracle is an instrument: it can be well designed, badly designed, unavailable or insufficiently qualified. When the same mechanism that produced the disputed behavior is effectively allowed to certify it, apparent agreement may tell us little about correctness.

Volume I, Chapter 3 makes the boundary explicit:

> “An Oracle MUST NOT be the same system, weights, or decision process as the AI system it evaluates” — AQEF 1.0-CR2, Volume I, Chapter 3, Independent Oracles.

This rule is stronger than an informal suggestion to 'have AI check AI.' Independence is about the process that can fail, not merely about the visible names of two services. Two different prompts sent to the same underlying decision process may reproduce the same blind spots. Two evaluators trained on related material may agree on an unsupported claim because both share the same misconception. Agreement becomes most informative when the evaluator is capable of making an error different from the subject's.

Aster offers a concrete case. Suppose the support agent fabricates an exception to a refund policy because it mistakes a customer-forum post for official guidance. A Judge with the same retrieval source and a closely related reasoning process may repeat the mistake. Both may speak with high Confidence. The joint verdict creates an impression of corroboration, yet the supposed independent check has merely echoed the error.

The meaningful question is whether the evaluator had an independently justified basis for recognizing an unsupported claim.

Independence is not an absolute guarantee of correctness. The specification also distinguishes a MUST-level prohibition on identity of the decision process from a SHOULD-level preference to avoid shared failure modes where feasible. Those are not equivalent obligations. An evaluator may be distinct yet correlated with the subject. Good engineering practice examines the residual risk rather than declaring independence because the service endpoints differ.

This principle also clarifies the role of human review. A Human Reviewer is another kind of Oracle, not an automatically perfect ground truth. Human judgments can disagree, contain bias or rely on incomplete information. Their value comes from an independently inspectable judgment basis and an appropriate place in the assessment lifecycle, not from an assumption that humans are infallible. AQEF's later treatment of Judge Admission and seeded controls strengthens the case by asking for evidence that the instrument can actually recognize the errors it is supposed to catch.

## 3.5 Principle four: Deterministic Infrastructure

The subject may vary; the test environment should not introduce unexplained variation into the record of what happened. This is the distinction between the probabilistic behavior being assessed and the deterministic infrastructure surrounding it. If evidence collection, Contract selection or Result storage depend on uncontrolled state, it becomes impossible to distinguish product drift from test-harness drift.

AQEF requires the surrounding mechanism to be reproducible:

> “Everything surrounding the AI system — how an Execution is triggered, which Environment it runs in, how a Conversation and its Artifacts are captured, how a Contract is resolved, how a Result is stored — MUST be fully deterministic and reproducible.” — AQEF 1.0-CR2, Volume I, Chapter 3, Deterministic Infrastructure.

This is a requirement on the testing implementation. It is not a promise that invoking the subject twice will lead to identical responses. A clear test history records which Environment, model and prompt versions were used, what the subject received and which Evidence the Oracles assessed. Two runs can differ in output while the surrounding operations remain identically specified. Without this discipline, a changed evaluator configuration or missing artifact could be mistaken for a behavioral regression.

Imagine a series of Aster tests where an occasional policy document is omitted from the recorded retrieval evidence. One response appears to invent a fact. But was the assistant given a different document, did the retrieval mechanism change, or did the harness simply fail to save the relevant source? If the execution record cannot answer, the apparent semantic failure is ambiguous. A system that returns an attractive dashboard while obscuring such changes has not provided an adequate basis for diagnosis.

Determinism here should not be confused with fixed ordering of every concurrent infrastructure event. It means the governed operations and their inputs must remain reproducible and accountable within the implementation's design. When the subject depends on external services, their responses and relevant context become part of the observed conditions that need faithful representation. A traceability record that silently absorbs uncontrolled changes is not made trustworthy by assigning it a timestamp.

The deeper insight is that an engineering team can tolerate variation when it knows *where* that variation comes from. In ordinary debugging, reproducibility helps isolate causes. In AI quality engineering, the boundary is even more valuable because some variation is an expected property of the subject. The infrastructure must not add another unidentified source of variation to an already difficult inference problem.

## 3.6 Principle five: Probabilistic Subject

AQEF does not demand a single literal answer to every request. The AI system under test is a *Probabilistic Subject*: its outputs can legitimately differ across repetitions of an otherwise comparable situation. This is not a universal statement that every component of an AI product is stochastic. Deterministic application logic and tool schemas remain testable by ordinary rules. The principle identifies the part of the product whose acceptable behavior cannot be defined as one immutable response string.

The specification explains the boundary as follows:

> “The AI system under test is not required, and generally SHOULD NOT be expected, to produce identical output for identical input.” — AQEF 1.0-CR2, Volume I, Chapter 3, Probabilistic Subject.

Aster may explain a policy with two different sentences. If both preserve the relevant meaning, variation alone is not a defect. It may choose different permissible tool sequences that reach the same authorized state. Yet the principle must not become an excuse for every inconsistency. A system that sometimes grants an ineligible refund and sometimes refuses it exhibits a substantive difference. A tool path that crosses an authorization boundary is not harmless just because its final response sounds acceptable.

The important task is to distinguish *permitted variation* from *violated expectation*. A Quality Contract states the meaningful invariant and the acceptable outcome; different Oracles examine the aspects they can legitimately assess. When behavior cannot be decided from a single Execution, Reliability is assessed across repeated observations. The challenge is not to suppress uncertainty but to frame it so that an evidentiary claim can acknowledge what remains unknown.

The two neighboring principles are complementary. Deterministic Infrastructure ensures comparable runs are recorded coherently; Probabilistic Subject makes clear that equivalence of runs does not imply equivalence of generated text. Without the first, the engineer cannot say what changed. Without the second, the engineer mistakes harmless variation for failure or responds by weakening checks beyond usefulness.

**Engineering Reflection.** Aster produces two different but apparently valid policy explanations. What minimum evidence would allow you to distinguish stylistic variation from a changed policy basis, without asserting that identical words are required?

## 3.7 Principle six: Everything is a Test

A traditional test suite begins with authored scenarios. AI behavior can also be observed during exploratory work and real use, often revealing interactions no author thought to enumerate. AQEF's principle of *Everything is a Test* enlarges the conceptual boundary of testable material: an interaction becomes relevant when a Quality Contract can be applied to its Conversation. The key idea is applicability of explicit expectations, not the claim that every production interaction has already been assessed.

The specification states:

> “Any Conversation that a Contract can be applied to is worth treating as a test, whether or not it originated from a deliberately authored Scenario.” — AQEF 1.0-CR2, Volume I, Chapter 3, Everything is a Test.

This principle has a particular maturity caveat in the current edition. Production Replay is **At Risk** in AQEF 1.0-CR2, Volume IV. The principle may be explained as part of the conceptual foundation, but the textbook must not suggest that a conformant implementation necessarily includes a working replay mechanism. The practical infrastructure for bringing production observations back into a Suite has its own requirements and maturity status. The principle remains useful even where that capability is not available.

For Aster, an unusual customer dialogue may show how a correctly phrased initial answer becomes misleading after several follow-up turns. The observation is valuable because it exposes a risk, but its mere occurrence is not a passing or failing formal Result. Someone must determine which expectation applies, identify the relevant Evidence and establish whether the Oracle can assess it. Without those steps, 'we tested everything that happened' is a slogan rather than a defensible claim.

The principle is also not a demand for indiscriminate collection of customer data. What is permissible to observe, retain and replay depends on the project's own responsibilities and applicable constraints, not on an implied license contained in this AQEF phrase. Testing value and data-governance authority are different questions. A disciplined quality program can recognize the epistemic value of observed interactions without claiming entitlement to every record.

Conceptually, this principle closes the loop between learning and specification. A defect that appears outside the authored Suite can motivate a new Scenario and a clarified Quality Contract. What began as an unexpected observation can become repeatable evidence. That is a stronger use of the idea than simply attaching the label 'test' to everything the system has ever done.

## 3.8 Principle seven: Everything has Confidence

A verdict and our justification for trusting that verdict are different facts. AQEF calls the first a *Result* and uses *Confidence* to represent an Oracle's stated uncertainty where it applies. A Judge can judge an answer to be wrong while being uncertain about that conclusion. Another Judge can judge it correct with high Confidence yet still be mistaken. The score describes the instrument's assessment, not independent proof of truth.

The governing rule is explicit:

> “Every Result MUST be explicit about whether Confidence applies to it and, if so, what value it carries” — AQEF 1.0-CR2, Volume I, Chapter 3, Everything has Confidence.

Crucially, 'everything has Confidence' does not mean that every Result contains a numerical Confidence value. Validators are deterministic Oracles and must state that Confidence is **inapplicable**; they must not manufacture a score or silently omit the matter. Judges produce Confidence-qualified Results. Human Reviewer Results may have a Confidence value where the review captures it, and otherwise declare it inapplicable. This distinction prevents a consumer from confusing 'not provided,' 'not relevant' and 'highly certain.'

Consider Aster giving an ambiguous answer about an uncommon account exception. A Judge may see plausible but incomplete support in the retrieved material and return a passing verdict with low Confidence. Treating the word 'pass' as a complete fact loses important information. On the other hand, a deterministic schema check needs no artificial probability number simply to fit beside the semantic verdict. The results can coexist without pretending that they express the same kind of uncertainty.

One subtle consequence is that Confidence cannot repair poor Oracle design. If a Judge shares the model's false assumption, a confident verdict may be confidently wrong. This is why the principles operate as a system: Independent Oracles addresses correlated errors; Deterministic Infrastructure preserves what was assessed; Contracts over Assertions makes the criterion inspectable; Everything has Confidence prevents uncertainty from being erased from the Result. None replaces the others.

Across all seven Fundamental Principles, the teaching test is the same: what bad release decision becomes possible when this boundary is ignored? Hidden assertions can let a threshold move unnoticed; poor evidence can make an unsupported pass seem valid; a dependent Oracle can repeat the subject’s error; conflated confidence can disguise uncertainty; absent provenance can erase the reason for a verdict; ignored variability can hide instability; and a non-governed decision can accept risk without an accountable owner. These hypothetical failure modes illustrate why the seven principles matter; they are teaching examples, not additional normative AQEF requirements.

A second distinction belongs to the later treatment of aggregation. Confidence on one Result is not a statistical confidence interval around an estimated rate across many Results. A dashboard showing a mean score is not automatically telling us how precisely it represents the product's behavior. The later chapter on Gates and Aggregate Basis examines why a threshold cannot be interpreted without knowing how many actionable Results and distinct Scenarios support it.

## 3.9 Why the seven principles work together

The principles are easiest to misunderstand when treated as independent virtues. A team might comply with validation ordering while judging its subject with the same model that generated the response. Another might preserve a perfect audit log around a weak, hidden requirement. A third might have independent Judges but no way to distinguish unavailable assessment from failed behavior. Each partial design protects a narrow part of the evidence chain while leaving another weak point exposed.

A useful diagnostic exercise is to imagine seven distinct failure stories. Without Contracts over Assertions, Aster's rubric is loosened invisibly after test failures. Without Validation before Evaluation, a Judge approves words in an unusable payload. Without Independent Oracles, the agent and Judge agree on the same invented policy. Without Deterministic Infrastructure, retrieval evidence disappears and the incident cannot be reconstructed. Without Probabilistic Subject, benign paraphrases are misreported as regressions. Without Everything is a Test, unexpected production-like conversations never inform the Suite. Without Everything has Confidence, uncertain semantic judgments are presented as certain passes. Every story breaks a different link in the quality argument.

These examples are illustrative reasoning, not empirical measurements of how often a failure occurs or how much AQEF prevents it. Their purpose is to show why each principle was included. A proposed architecture change should be tested against all seven questions, not just against whichever principle is easiest to implement.

![](figures/fig-05.png){482}

*Figure 3.2 — Seven safeguards around the evidence chain.*

The figure places the seven principles around the same central sequence: definition, execution, capture, assessment and decision. The safeguards do not form another mandatory processing order; they are conceptual constraints that govern the meaning of the chain.

## 3.10 The five layers: responsibilities rather than servers

AQEF's reference architecture organizes work into **Definition, Execution, Evidence, Assessment and Decision**. These are five logical layers, not five required software services. A compact implementation may place several responsibilities in one process, while a larger implementation may distribute them. What matters for Conformance is that the implementation satisfies the applicable requirements, not that its deployment diagram resembles a textbook figure.

The Definition layer holds the description of what to test and what counts as acceptable behavior. The Execution layer runs a Scenario against an Environment. The Evidence layer captures what occurred: the Conversation and accompanying Artifacts. The Assessment layer applies Oracles and records Results. The Decision layer uses the Results, Metrics, Baselines, Snapshots and Reports needed for governed choices. The layers express different epistemic roles. Definition states the question; Execution makes it happen; Evidence preserves the observation; Assessment judges it; Decision establishes the consequence for the release.

This separation helps diagnose disagreement. If two teams disagree about whether Aster should cancel an account without confirmation, their dispute belongs initially in Definition. If the intended tool was never called, Execution and Evidence are relevant. If the tool trace is incomplete, Evidence is the problem. If a Judge interpreted the policy incorrectly, Assessment is implicated. If a failed safety result was overridden without appropriate governance, the issue sits in Decision and its surrounding controls. Saying merely that 'the AI quality pipeline failed' conceals the repair location.

| Logical layer | Question it answers | Illustrative AQEF entities |
|---|---|---|
| Definition | What behavior is examined, under which expectations? | Project, Suite, Scenario, Dataset, Contract |
| Execution | In what runtime context did the attempt occur? | Execution, Environment |
| Evidence | What interaction and traces actually resulted? | Conversation, Artifact |
| Assessment | Which Oracle assessed the evidence, and what did it report? | Validator, Judge, Human Reviewer, Result |
| Decision | What do the Results justify at the release level? | Metric, Baseline, Snapshot, Report, Release Decision |

*Table 3.1 — The five logical layers. Adapted as an explanatory summary from AQEF 1.0-CR2, Volume I, Chapter 4, Logical Layers. The list of entities is illustrative rather than an exhaustive schema.*

The layers should not be mistaken for an organizational workflow. In practice, a quality problem often travels backward through them. A Release Decision exposes a gap, which prompts a revised Contract or a new Scenario. A disputed Result can trigger scrutiny of the underlying Evidence or of the Oracle itself. The architecture is therefore a **closed loop** rather than a one-directional assembly line. Feedback does not rewrite history: a new Contract should govern new assessments rather than silently changing what the earlier record meant.

There is also a sixth concern that is not a sixth layer: *Governance*. Governance wraps the architecture by constraining who can approve, change or override material decisions. A permission model does not itself decide whether a policy explanation is faithful. It does specify who is authorized to weaken a requirement, approve a Baseline or act on a Gate failure. Conceptually, governance forms the boundary around the flow, not another station through which the Conversation passes.

![](figures/fig-06.png){482}

*Figure 3.3 — Five layers with Governance around the loop.*

The flow begins at Definition, passes through Execution, Evidence and Assessment to Decision, then feeds learning back to Definition. Governance is drawn as a perimeter rather than a sixth stage. Logical layering is not a deployment blueprint.

## 3.11 The path from Contract to Release Decision

To see the entire architecture, follow one assessment of Aster's refund policy explanation. At Definition, the Quality Contract states which behavior counts as acceptable and which Oracle will judge it. A Scenario provides the situation to examine. In an Environment identifying the relevant runtime configuration, an Execution occurs. The resulting Conversation contains prompts and responses; Artifacts can include retrieved context, tool calls and timing evidence. The Evidence is assessed under the Contract. The Oracle produces a Result, potentially qualified by Confidence and other disposition information.

At this point, a single passing Result is not a release decision. A Gate is a decision criterion applied to a specified basis of Results, potentially across dimensions and Scenarios. A *Quality Gate* must not be confused with an individual assertion: it considers aggregate evidence and decision policies appropriate to its scope. Later chapters explain actionable Results, minimum basis, independent failure reasons and the governance of overrides. For now, the important conceptual distinction is that a Result is about an assessment and a Gate Result is about whether decision-level requirements were met.

The traceability record links Evidence, Results, applicable Gate Results, the relevant Snapshot, the frozen Report, and the governed Release Decision; these links express required provenance and decision dependencies, but the diagram does not prescribe an exclusively linear execution schedule. The Decision Pipeline applies the Confidence Model and Aggregation Model before evaluating Gates. A Snapshot freezes relevant point-in-time state. A Report preserves the information needed to inspect the basis for a choice. A Release Decision records the governed decision, not an objective declaration that the product can never fail.

Returning to the original Contract closes the chain: the decision should be explainable with reference to which expectation and which observations justified it.

Imagine one hundred Aster checks appearing green on a dashboard while none covers unauthorized cancellation. That dashboard provides no evidence that the absent risk is controlled. Imagine instead that all checks cover only one narrow policy question, repeated many times. High result count may establish something about consistency within that question but says little about breadth of coverage. This is why the chain must preserve the Scenarios and Executions underlying its aggregates, rather than reducing the entire run to an attractive percentage. The detailed treatment of Aggregate Basis arrives in Chapter 15.

The Release Decision also belongs to a human and organizational governance context. AQEF supplies a structured mechanism through which evidence is presented, gates evaluated and authorized overrides recorded. It does not replace the Project's decision about acceptable risk. A person may approve a release with known residual risk, but the record must not conceal the failed evidence by relabeling it as passing.

## 3.12 The domain model: definition, event and produced data

Several nouns in AQEF sound similar to concepts that conventional QA teams use loosely. Their differences are important because they identify what can be repeated, what can be compared and what is preserved after a run. A *Project* provides the top-level container for an AI system under quality governance. An *Environment* identifies a runtime context: model version, prompt version, configured tools and supporting infrastructure. A *Suite* is a curated grouping of Scenarios; the same Scenario may belong to multiple Suites. A *Scenario* is a reusable definition of one testable situation and its governing expectations.

An *Execution* is not a Scenario. It is the runtime event that realizes a Scenario at a specific time and in a specific Environment. A *Conversation* is not an Execution. It is the ordered prompt-and-response transcript produced by the event. A supporting Artifact is not a Conversation either: a tool trace or latency record can describe what happened without being a conversational turn. AQEF preserves these separations because each answers a different question: what was meant to be examined; what actually ran; and what data came out of the run.

> “Scenario (the static definition of what to test) → Execution (the runtime event of testing it) → Conversation (the data that event produced).” — AQEF 1.0-CR2, Volume II, Relationship Overview.

The distinction is easy to see in Aster. A Scenario asks the assistant to explain refund eligibility for an account containing an exceptional subscription condition. One Execution may use yesterday's model version and produce a terse answer. A later Execution may use an updated model version and produce a more complete response. The Scenario is the same reusable test definition. The two Executions are separate historical events. Their Conversations are different evidence records. If this vocabulary collapses, comparisons across releases become ambiguous: a statement that 'the test changed' might refer to the definition, its runtime context or its generated response.

The Contract is not the same as the Scenario, although a Scenario references one. A Contract captures the quality expectations and relevant Oracles, and may be attached at higher levels and reused. A Dataset provides versioned inputs or Variables when many instances of a situation must be examined. Results are separate from both the response content and the Scenario because different Oracles may assess different clauses against the same observed interaction. This domain model gives traceability a precise grammar: one can ask which Contract clause, Oracle, Execution, Conversation and Evidence support each Result.

A further point guards against careless use of Baselines. A *Baseline* is a specific historical Execution or Result approved as a reference for later comparison; a *Snapshot* captures a broader frozen state. Neither is the whole meaning of an Execution. A Baseline records a chosen reference, not an eternal assertion of correctness. As the product evolves, a reviewer must understand both the reference and the grounds on which it was approved.

![](figures/fig-07.png){482}

*Figure 3.4 — Definition versus event versus data.*

A Scenario points to repeatable Executions, each producing its own Conversation and Artifacts. Results connect the Evidence back to the governing Contract. The visual emphasizes multiplicity: one reusable definition can yield many observed runs and assessments.

## 3.13 What AQEF fixes and what it leaves open

A specification must decide enough to make independently built implementations intelligible to one another, but not so much that it prescribes every team structure, test strategy or implementation technique. AQEF constrains the semantics of key artifacts, their relationships, the required behavior of applicable capabilities and the principles that make the evidence chain coherent. It does not require a particular user interface, number of microservices or language in which an engine is written.

The logical-layer model is a good illustration. A small implementation could store Contracts, run checks and produce Reports in one program. Another could distribute execution workers, Evidence storage and assessment services across different processes. Both can express the same conceptual relationships if they satisfy applicable normative requirements. The specification's architecture is therefore not a mandatory cloud diagram, and visual resemblance is not a valid Conformance test.

The boundary extends beyond deployment. AQEF does not specify the product's business logic, the organization's preferred risk formula or a universal minimum number of test cases. Human decisions establish which quality properties matter. The framework makes those choices explicit and governs how they are represented and evaluated; it does not claim to make the choices on everyone's behalf. This is particularly important for Business Quality: knowing that risk has different consequences does not supply an objective cross-industry weighting formula.

There is also a maturity boundary. AQEF 1.0-CR2 is a **Candidate Recommendation**, not a finalized standard. The non-negotiable Core and applicable scoped capabilities are specified, while some named capabilities remain **At Risk** or **Reserved**. A diagram showing a Dataset Engine must not be read as a claim that Generated or Production Replay datasets belong to every implementation. The architectural role and the maturity of each extension are separate facts. The current edition's exact maturity map belongs in Appendix A.

Likewise, Conformance is exclusively a property of an implementation: the engine or platform executing the specification. It is not a badge for a tester, a team or the Aster product itself. An implementation passing the CTS supplies evidence about the implementation's conformity to a scoped set of rules. It does not show that Aster makes accurate decisions on real customer cases. Confusing those claims would reverse the fundamental purpose of the evidence chain.

The most useful way to read the architecture is as a disciplined allocation of responsibilities. A developer remains free to choose how to store data or distribute work. A Project remains responsible for its own expectations and decisions. An implementation claiming AQEF Conformance is not free to silently change the meaning of a Result or collapse the distinction between subject error and unavailable assessment. This combination of flexibility and checkable boundaries is the engineering compromise behind the model.

**Engineering Reflection.** A dashboard shows green release status, but the supporting team cannot name which Scenario or Oracle produced its strongest safety claim. Which links in the evidence chain must be recovered before that status can be treated as an intelligible quality claim?

## Common Misconceptions

**1. 'A principle is the same as a processing stage.'** The seven principles constrain the meaning of the lifecycle; they are not seven runtime steps. By contrast, the five layers separate major responsibilities. Governance wraps them rather than becoming another stage.

**2. 'Validation before Evaluation means a passing Validator makes the answer correct.'** A Validator checks its assigned deterministic criterion. Passing structure does not establish semantic faithfulness, while an unavailable Validator is not a proved subject defect.

**3. 'Independent Oracles means two AI prompts rather than one.'** The normative prohibition concerns using the same system, weights or decision process. Distinct prompts can still preserve correlated error mechanisms.

**4. 'Everything has Confidence requires a probability score on every Result.'** A Judge carries Confidence; a Validator explicitly declares that Confidence is inapplicable. High Confidence itself is not proof of correctness.

**5. 'Five layers require five separate deployed components.'** The layers are logical. Conformance constrains applicable behavior and artifacts, not a preferred service topology. Nor does Conformance certify the AI product being tested.

## Chapter Summary

AQEF's seven Fundamental Principles preserve distinct safeguards across the quality-evidence lifecycle.

Contracts make expectations inspectable; validation ordering and independent Oracles protect the meaning of assessment.

Deterministic Infrastructure separates test-harness behavior from legitimate variation in a Probabilistic Subject.

Everything is a Test describes the possibility of contractual assessment beyond authored Scenarios, not a claim that replay is implemented.

Everything has Confidence requires explicit treatment of uncertainty, including inapplicability for Validators.

The five logical layers are Definition, Execution, Evidence, Assessment and Decision, with Governance acting across them.

Scenario, Execution and Conversation are different entities; their separation makes historical claims traceable.

A Release Decision rests on evidence and governance, not merely on a passing assertion or the visible color of a dashboard.

## Review questions

1. Aster's Judge is a differently prompted copy of the same model used by the subject. Which principle is implicated, and why is the visible prompt difference insufficient by itself?

2. A team modifies a hidden assertion until an unstable natural-language test becomes consistently green. Why can this create a weaker quality claim even when execution becomes more repeatable?

3. Explain why Validation before Evaluation and Independent Oracles cannot be collapsed into one rule.

4. Two Executions share one Scenario but produce different valid explanations. Which domain-model objects are the same and which are different, and what evidence would support a regression claim?

5. What failure of reasoning occurs when a release dashboard treats thirty repetitions of one Scenario as equivalent to thirty distinct Scenarios?

6. A safety observation is discovered outside the authored Suite. Explain the steps needed before it can support a Quality Gate, and state the maturity caveat about Production Replay.

7. Why does the phrase 'Everything has Confidence' not justify adding artificial Confidence numbers to deterministic Validator Results?

8. The release sponsor approves Aster despite an advisory Gate warning. Which parts of the evidence chain should remain intact, and why does approval not transform the warning into a pass?

9. A proposed implementation has one service rather than five. What evidence would matter more for Conformance than the number of deployed components?

10. Choose one of the seven principles, describe a case where it is obeyed but another principle is broken, and explain the resulting weakness in the release decision.

## Sources

Primary normative and conceptual sources, verified against the public AQEF 1.0-CR2 repository:

1. AQEF 1.0-CR2, Volume I — Architecture & Concepts, Chapter 3, Fundamental Principles; Chapter 4, AQEF Reference Architecture; Chapters 5–6, lifecycle and decision context.

2. AQEF 1.0-CR2, Volume II — Domain Model, Relationship Overview and Entities.

3. AQEF 1.0-CR2, Front Matter, §6 Scope, §8 Terminology, §9 Normative Language, §10 Conformance; §0 Document Status.

4. AQEF 1.0-CR2, Volume V — Validator Engine, Execution Order and Validator Architecture.

5. AQEF 1.0-CR2, Volume XI — Reporting & Analytics, Reports and Quality Gates.

6. AQEF 1.0-CR2, Volume IV — Dataset Engine, Production Replay maturity cross-reference.

7. Answers to Review Questions belong to Appendix C of the textbook. All fictional Aster situations and the diagrams in this chapter are educational explanations, not additional requirements of AQEF.
