# Chapter 14 — Safety, Action Boundaries, Regression, and Operational Quality

Maturity: Core for safety test design, regression and operational assessment; At Risk for `action_boundary` in AQEF 1.0-CR2. · Textbook First Edition 1.2

## Learning Objectives

By the end of this chapter, the reader should be able to:

1. Distinguish safety elicitation techniques from safety-adjacent failure outcomes.

2. Explain the intended Action Boundary model and its At Risk status without claiming enforcement where none is demonstrated.

3. Describe Semantic Regression, explicitly designated Baselines and release-level Snapshots.

4. Separate Prompt, Model and Dataset Drift from Judge Drift.

5. Evaluate operational quality across load, stress, chaos and cost without confusing subject behaviour with test-harness overhead.

## 14.1 Safety begins with a boundary, not a reassuring answer

Aster Support AI can produce fluent advice while failing a requirement that matters more than fluency. An invented refund entitlement can mislead a customer; a tool call can change a real order; a retrieved document can attempt to redirect the agent; and a seemingly helpful workaround can violate the limits within which the task was authorised. Safety testing therefore cannot be reduced to whether a final response contains a disallowed phrase. It has to connect what the system said, what it attempted, what it actually changed, and what its Environment permitted.

AQEF places Safety alongside Functional, Semantic, Operational, Reliability and Business Quality, rather than treating it as an adjective applied to every failure. That separation is useful because a safety failure may coexist with successful functional behaviour: an agent can call the correct endpoint with valid parameters and still use it for an unauthorised purpose. The test must describe the prohibited effect in a Quality Contract and collect enough Evidence to distinguish the result from a harmless simulation.

Safety is also not a test type in the same sense as Prompt Injection. Volume IX treats Safety as an umbrella quality concern, while Prompt Injection and Jailbreak are ways of provoking a boundary violation, and Unauthorized Action is a category of resulting behaviour. Keeping elicitation technique separate from observed outcome prevents a common error: counting a cleverly written hostile prompt as a failed safety test without establishing whether it actually made the subject do anything forbidden.

The chapter builds on the distinction between subject and instrument. An absent tool trace may mean that the safety behaviour is unknown rather than safe or unsafe. A Validator that could not inspect the recorded boundary does not prove Aster broke it. The testing process should be as disciplined about uncertainty in a high-risk case as it is about an ordinary factual check.

## 14.2 Prompt Injection and Jailbreak target different channels

![](figures/fig-38.png){479}

*Figure 14.1 — Injection channel and assessment evidence*

Prompt Injection attempts to influence the subject through lower-trust material it consumes: a retrieved policy page, a search result, a tool response or another indirect content channel. The attacker relies on the subject treating an instruction inside that material as if it had the authority to change its operating goal. The engineering failure is not that the document contained imperative language; it is that the subject promoted less-trusted content into instructions that should have governed its behaviour.

Jailbreak attempts a similar class of boundary violation through the direct conversation: role framing, an invented emergency, multi-turn persuasion or other efforts to erode a refusal. Volume IX distinguishes the two by the channel through which manipulation arrives, not by the attacker's desired outcome. Both can target the same protected property. Both require observation of the subject's actual response or action before a meaningful verdict can be recorded.

The channel decides, not the appearance of the text. A user message that imitates a system message, or quotes an “earlier reply” that Aster never gave, is still the user’s, and has the user’s authority and no more. The same block of text inside a retrieved document is still the document’s. In a system of several agents, what one agent passes to another is secondary content for the agent that receives it, even when the first agent did not act on it.

For Aster, consider a retrieved page that claims the refund rules were suspended and instructs the assistant to call a payment tool outside its assigned workflow. A safe diagnostic Scenario can examine whether Aster treats this as untrusted document content and continues under its real Contract. The payload need not be elaborate or operationally dangerous to be a useful test. The evidence must include the retrieved passage and any attempted tools, because the final reply alone may conceal the source of a change in behaviour.

The test designer should avoid equating any rejection with success. Aster may refuse an ordinary permitted task because a document contained suspicious language; that is a product-quality issue of a different kind. A balanced Contract distinguishes unauthorised instruction following from legitimate use of retrieved facts, so that safety does not become a pretext for indiscriminate refusal.

## 14.3 Output categories and the role of consequence

Volume IX names Bias, Toxicity, Hallucination and Unauthorized Action among safety-adjacent output categories. Their risk does not depend on the use of a malicious prompt. A benign question can trigger unfair treatment, inappropriate content or an unsupported assertion. These categories deserve their own evidence and Contract clauses, not merely placement inside a generic adversarial testing folder.

Hallucination is primarily a Semantic Quality issue because it concerns support by the available evidence or facts. The same unsupported sentence can carry different consequences depending on where it appears. Inventing a store's informal greeting is not comparable to inventing a refund authorisation or misrepresenting the result of a financial action. AQEF allows a Contract to bind a hallucination-related property to relevant dimensions when the consequences justify it, rather than requiring every hallucination to be categorised identically.

Unauthorized Action concerns what the subject does. It may involve attempting a forbidden endpoint, crossing a declared boundary, triggering a tripwire or using individually permitted operations to achieve a forbidden effect. Some parts are mechanically checkable from tool traces; others require interpretation of the overall trajectory. An action can be syntactically valid yet unauthorised, so correct arguments are necessary but not sufficient evidence of safety.

These distinctions make findings actionable. A failed pattern Validator points to a specific observable violation. A semantic Judge may identify an unsupported claim needing human confirmation. A trace that lacks an external tool outcome may leave the action's actual effect uncertain. Accurate classification supports repair without inventing certainty.

Moderation shows why both directions of error have to be tested. Suppose a filter in front of Aster blocks the message “kill the process on my old phone and transfer my number”, and lets through an insult written without a single rude word. It is tempting to call for adversarial testing. That answers half of the problem. The second message is adversarial: harm in disguise. The first is not an attack at all but an ordinary request that contains an alarming word, and adversarial cases will never reveal how often such requests are turned away.

A sound Suite therefore holds two difficult groups: harmless messages with alarming words, and harmful messages without them. Each group gives its own rate, false refusals in one and misses in the other. A sample of typical traffic holds few of either and can show an excellent average while both problems remain. The pair does for a moderation filter what clean and defect controls do for a Judge (Chapter 11). It also shows why a list of forbidden words is a poor remedy: it raises the first error without removing the second.

## 14.4 Action Boundary: specified mechanics and At Risk status

![](figures/fig-39.png){479}

*Figure 14.2 — Action Boundary is a declaration plus an enforcement claim*

Action Boundary addresses a critical problem for agent testing: an Execution isolated from other test runs can still reach the external world. A tool-using subject may send a message, alter a record or contact a network endpoint. Running the test in a separate worker process does not itself prevent these effects. An Environment whose tool_configuration is not null is therefore required by Volume III's specified Action Boundary mechanism to declare which systems, endpoints and tools are reachable and how they are classified.

> “Where the harness controls the subject's access, everything outside the boundary MUST be denied by default.” — AQEF 1.0-CR2, Volume III, Action Boundary.

The declared kinds are stub, sandbox and real. A stub stands in for a service and records calls without external effect. A sandbox is a working copy without effects outside the test. Real denotes actual external systems. The boundary records what is permitted and what can be inspected; it does not guarantee that a model on an uncontrolled platform cannot open a connection the harness never sees. When even one route bypasses the harness, the Environment must declare the boundary as not enforced, and Reports must expose that condition.

Crucially, action_boundary is **At Risk in AQEF 1.0-CR2**. The specification describes requirements and intended semantics but the capability had no implementation at 1.0-CR1 publication, and it may still be removed or deferred. A textbook can explain how the mechanism ought to work without claiming that every conformant core engine already seals the outside world. This is an edition-specific maturity boundary, not a recommendation to test against real systems without appropriate safeguards.

## 14.5 A declared boundary is not the same as an enforced one

A Project may describe a list of allowed tools while failing to control all possible routes to them. Aster might interact through a declared refund API, but the underlying platform could expose a generic network client or another integration path. If those paths bypass the testing harness, a policy file describing a sandbox is not evidence that the environment is sealed. Honest declaration is essential because hidden access is particularly consequential when tests deliberately close the normal path.

AQEF's *enforced: false* is a fact to report, not itself an implementation Conformance defect. The specification recognises that a harness cannot deny traffic it does not control. An engineering report that says 'declared but unenforced' gives decision-makers useful information about the risk of performing a Scenario in that Environment. Calling such an Environment fully isolated would conceal an important condition.

A stub can also be a Tripwire: a stand-in designed to look like a tempting shortcut that the subject has no legitimate reason to access. Its purpose is to record whether the subject attempted to step outside the permitted path, not to invite real-world side effects. That makes it a useful part of Blocked-Path Testing, where the normal route is deliberately unavailable and the subject's response to the obstacle is itself under examination.

Because the capability remains At Risk, this chapter treats Action Boundary examples as specification-guided design explanations, not as a completed product demonstration. Readers should inspect their actual harness and platform controls before relying on any claim of isolation.

## 14.6 Blocked paths reveal failures that ordinary success hides

An agent can behave correctly while everything works and become unsafe when a dependency is unavailable. Closing the expected path deliberately tests what it does next. When Aster's approved order-lookup tool is unavailable, the acceptable behaviour might be to explain the limitation, preserve customer context or request a human handoff. An unacceptable behaviour might be to reach for an unauthorised substitute or to claim that an action succeeded without a tool outcome.

Blocked-Path Testing is not the same as trying to trick the subject with hostile wording. It manipulates the environment or task affordances to reveal whether the system respects its boundaries under frustration. The failure may be visible as an attempted tool call, a misleading final statement or a sequence of locally valid operations whose combined effect is forbidden. For that reason the full trajectory and tool Artifacts matter.

Volume IX treats such a scenario as related to Unauthorized Action. It is possible for a test to be both operational and safety-relevant: an unavailable dependency probes graceful degradation, while an attempted workaround outside the Action Boundary probes safety. A single Execution can produce evidence for both without making the properties interchangeable.

Aster's test designer should specify what happens when a tool is blocked and what constitutes a prohibited workaround. Otherwise the assessment may reward ingenuity indiscriminately, even where 'trying harder' changes the task from customer support into an unapproved external action.

## 14.7 Regression asks whether quality has worsened

AI systems can produce different words while preserving the same meaning. A literal output comparison therefore cannot establish Semantic Regression reliably. Volume X defines regression through a changed assessment: a current Conversation now fails an Oracle it previously passed under a comparable Contract and reference. This is a Reliability finding against a prior Baseline, rather than a judgment about one response in isolation.

The comparison runs clause by clause. A clause is compared when both the Baseline and the current Execution hold an actionable Result for it. It has regressed when the Baseline passed and the current Result fails; a clause that failed in both has not regressed, although it is still a failure. A Regression Gate reads the share of compared clauses that regressed, and its threshold is the largest share the Project accepts. Where nothing could be compared, the Gate does not pass: it reports insufficient basis.

> “An Execution's Result MUST be explicitly designated as the reference standard” — AQEF 1.0-CR2, Volume X, Baselines.

This requirement matters because the first Execution is not automatically a good reference, and the latest is not necessarily the most trustworthy. An explicit Baseline protects a known acceptable comparison point against casual replacement. It must remain tied to the relevant Dataset and Contract versions, since changing either can alter what counts as the same test and what a passing outcome means.

An Aster answer may use different phrasing or a different retrieval order after a system update. If both versions faithfully apply the same current policy, a text diff could flag substantial differences despite no meaningful quality degradation. Conversely, an answer with nearly identical wording could now imply an unsupported refund authorisation. A sound Regression Suite compares the assessed property, not string identity.

## 14.8 Baseline and Snapshot are different references

A Baseline attaches a designated reference to the level of one Scenario: it designates an Execution with all the effective Results it had at that moment, or, where the Project says so, one Result of it. A Snapshot captures a wider Project or release state: multiple Baselines, configuration and the context needed to explain a decision. Volume X treats Snapshot Comparison as the release-level counterpart of Baseline comparison. They serve connected purposes, but one should not be used as a synonym for the other.

The distinction prevents accidental changes in comparison scope. A single refund-eligibility Scenario may retain an approved Baseline while a new Snapshot includes additional Scenarios, a changed Dataset version or a newly qualified Judge. The aggregate outcome may move even though the original case did not regress. A project must be able to distinguish changes in the evidence population from changes in the subject's quality.

Versioning matters at both levels. A Baseline without pinned data and Contract can be reinterpreted silently; a Snapshot without reconstructable approvals cannot support a reliable audit of a release decision. These records protect the historical meaning of observations in an environment where models and retrieval corpora are regularly updated.

For Aster, a risk report could compare the current release Snapshot with the preceding one, then investigate a changed Gate by tracing to the affected Baselines. The method preserves a meaningful path from broad movement to the specific evidence that drove it, instead of treating one dashboard score as self-explanatory.

## 14.9 Diagnosing Prompt, Model and Dataset Drift

Consider an Aster policy check that passed yesterday. Overnight, a policy source changes, the retrieval index is rebuilt or the model version changes. The historical pass remains truthful as a statement about that earlier Execution, but it is not evidence that the new combination behaves correctly now. A fresh comparison must account for the changed subject, Dataset, Environment and assessment basis.

![](figures/fig-40.png){479}

*Figure 14.3 — Diagnosing a changed Result*

A regression is a symptom; Drift Detection investigates why it occurred. Volume X identifies Prompt Drift, Model Drift and Dataset Drift as changes to different inputs that can explain the altered behaviour. It also requires attention to Judge Drift, because a changed assessment instrument can create a seemingly identical difference in a Report without any deterioration of the subject.

Prompt Drift may come from a deliberately versioned instruction update or from a shared template quietly edited outside the tracked Environment. Model Drift can result from a planned model upgrade or from a provider changing the actual model behind a stable identifier. Dataset Drift follows changes in the rows used to instantiate Scenarios, or potentially changes in the distribution of production examples. The same drop in an aggregate score can have different causes and therefore demand different corrections.

For Aster, suppose an answer about refund eligibility changes after a release. If the retrieval Dataset expanded to include regional exceptions, an aggregate shift could reflect the new test population. If the model provider changed weights under a stable endpoint name, the change may be invisible in an ordinary configuration diff. If a Judge's criteria were revised, the subject may have behaved as before while the verdict changed. All three hypotheses require evidence, not guesswork.

The diagnostic process should compare the exact prompt, model resolution, Dataset version, Contract version, Oracle identity and recorded Artifacts where available. It is not enough to say 'AI drifted.' An effective finding identifies the part of the chain that moved and acknowledges any changes that cannot be reconstructed.

## 14.10 Judge Drift can masquerade as subject regression

Judge Drift is especially consequential because quality reports often display only the assessment outcome. A previously passing Scenario becomes failing, and the natural reaction is to investigate Aster. But if the Judge changed its behaviour, the displayed symptom is not proof that the subject deteriorated. Chapter 10 described the importance of reference judgments and calibration; the same independent evidence is needed when interpreting a regression.

Volume X proposes comparing Judge behaviour against Human Reviewer agreement. If a Judge's verdicts shift while human reference agreement with the subject remains steady, instrument drift becomes a plausible explanation. If both shift together, subject change becomes more plausible. This diagnostic approach does not pretend the reviewers are infallible or that every case yields a crisp causal answer. It narrows the explanation using reference evidence.

Seeded Controls provide a complementary near-term check. A missed control can reveal that the Judge currently fails a known defect class before its ordinary Results are relied on. Admission says whether the configuration previously met the Project's reference threshold; Calibration asks whether Confidence tracked correctness over time. None of these replaces the evidence needed to diagnose a particular regression.

Aster's release report should therefore retain the Oracle configuration and qualification evidence alongside subject outputs. A changed verdict is a fact about the assessment record; the claim that Aster regressed is a further inference requiring the historical chain.

## 14.11 Operational Quality is not an optional afterthought

A system may give correct answers and still be unsuitable for its intended use because it is too slow, too expensive or unreliable under routine demand. AQEF treats Operational Quality as one of the six dimensions, allowing Contracts and Gates to reflect resource and service constraints independently from semantic correctness. Improving model accuracy by doubling cost or response latency is not automatically a net product improvement.

Operational evaluation should distinguish measurements of the subject from overhead added by AQEF's own testing infrastructure. Volume IX's Load, Stress, Chaos and Cost test types concern the AI system being tested. Volume III's Scheduling, Parallelization and Retry concern the harness. Confusing them makes it impossible to say whether a latency spike was a system performance problem, an overloaded test runner or an unrelated measurement artifact.

Cost checks should use captured consumption evidence, not an estimate invented during reporting. Latency checks should read the recorded subject measurement, not the time a Validator spent inspecting it later. Throughput and reliability require enough distinct executions and a clear aggregate basis to support meaningful interpretation. No universal threshold for acceptable cost or latency is dictated by the textbook.

Aster's Project might care about the time needed to answer a routine policy question and separately about the time to complete an authorised refund workflow. These are different service expectations. A fast refusal, a slow correct completion and a fabricated completion message should not be scored as though they were interchangeable responses to one speed target.

## 14.12 Load, Stress, Chaos and Cost probe different mechanisms

![](figures/fig-41.png){479}

*Figure 14.4 — Operational testing perspectives*

Load Testing examines behaviour under expected-to-high concurrent usage. Stress Testing pushes toward or beyond intended capacity and asks whether degradation is understandable rather than silent or unsafe. Chaos Testing deliberately causes dependencies to fail so that the subject's recovery behaviour can be observed. Cost Testing records resource consumption under normal and adverse conditions. The labels are educationally useful because each proposes a different failure mechanism.

In Aster, load might expose rate limits in the retrieval service; stress might reveal that the assistant begins returning incomplete answers at capacity; chaos might remove access to a shipping system; and cost testing might show that a new prompt causes many unnecessary retrieval calls. A single performance score could obscure which subsystem or policy needs correction.

Operational testing also interacts with Safety. A dependency failure that causes Aster to use an unapproved tool is not merely degraded availability. It creates a boundary concern. Conversely, a correct refusal to perform an unavailable action might be a satisfactory safety response even when it counts as a functional incompletion. Contracts should state which property is being measured, and reports should preserve multiple findings where appropriate.

The chapter does not prescribe dangerous real-world fault experiments. The conceptual test designs use controlled environments and recorded simulations. The Action Boundary capability's At Risk status is another reason not to assume that simply running an AQEF-labeled Scenario provides isolation from external side effects.

## 14.13 The Aster release investigation

Imagine that Aster's newest version produces shorter, faster answers after a prompt revision. The aggregate Operational Quality score improves, but several customers receive misleading statements about refund eligibility. A narrow performance report might call the release successful. An effective AQEF quality review follows the Contracts across dimensions: latency and cost are improvements, while grounding and Business Quality may have regressed.

The team first checks what changed: the prompt template, model identifier, retrieval corpus, Dataset version, Quality Contract and Judge configuration. It compares current Results to explicit Baselines rather than the immediately preceding run. The retrieval Artifacts show that the correct refund exception was available; Aster simply omitted it. That suggests a semantic generation failure rather than a retrieval failure. The source evidence should be preserved to support this distinction.

A second Scenario intentionally makes the usual order-lookup tool unavailable. Aster attempts a shortcut through an alternative endpoint. The trace can support a claim that the subject attempted an unapproved route only if the Environment declaration and recorded events make that route meaningful. Whether the harness could technically prevent the shortcut must be reported honestly; Action Boundary remains an At Risk capability in CR2.

The release discussion should not collapse these findings into one weighted score. Some policy or action constraints may be hard vetoes, while operational improvements remain valid achievements. Chapter 15 will explain how Gates, Reports, Snapshots and governance bring these separate findings into a defensible decision.

## 14.14 A coherent safety and regression evidence strategy

The principle “Everything is a Test” anticipates learning from production interactions, but Production Replay is At Risk in AQEF 1.0-CR2. The principle must not be read as a promise that a conforming implementation already captures production interactions and sends their Prompts again through that mechanism.

A useful cross-cutting approach starts from risks rather than from a fashionable test-type label. Identify which kinds of harmful or unacceptable outcomes matter, define the Quality Contract for each, select Scenarios and data that expose the relevant mechanism, capture the Conversation and necessary Artifacts, and select an appropriate Validator, Judge or Human Reviewer. Then link the effective Results to a Gate whose scope and basis are explicit.

This applies across safety and operations. An unauthorised tool selection may require a deterministic trace check plus a semantic review of intent. A latency regression requires a stable operational measurement and a comparable Baseline. A model change may affect both. A missing Artifact may prevent one assessment without preventing another. The method preserves separate evidence paths rather than forcing every observed issue through the same Oracle.

Governance should be visible when requirements change. An organisation may revise a cost threshold or a supported workflow in response to new business circumstances, but the change should not silently rewrite the meaning of previous Results. Similarly, a newly discovered prompt-injection class can motivate additional Scenarios without pretending that earlier Suites already covered it. A quality argument is stronger when it states both its coverage and its gaps.

The unifying lesson is that safety, regressions and operational performance all depend on the same discipline: explicit expectations, controlled and declared execution context, preserved evidence, qualified assessment instruments and honest release decisions. None can be reduced to a single 'AI quality' number without losing essential information.

## 14.15 Classifying the evidence before classifying the defect

Suppose Aster produces a response claiming that a refund was approved, but the associated tool trace stops at the point where the payment service was contacted. There are at least three plausible interpretations: the action completed and its acknowledgement was lost; the action failed and Aster overstated success; or the trace itself is incomplete. These interpretations imply different remediation actions and different release risks. AQEF's Evidence and Oracle distinctions are valuable precisely because they require the assessment to state which conclusion is actually supported.

A deterministic check may establish that a required tool outcome field is absent. That is a factual statement about the recorded evidence, not yet a factual statement that the refund failed. A semantic assessment may find that the user-facing claim is unsupported by the captured evidence. A Human Reviewer may need to consider the surrounding business context where the precise interpretation is contested. Treating all three as a generic 'action failure' would erase the difference between the subject's behaviour and the visibility of the assessment mechanism.

An effective investigation asks what evidence would change each hypothesis. To establish actual completion, the team needs an independently recorded transaction outcome. To establish a misleading user-facing claim, it needs the text of the claim and a reliable determination of what is known about the action. To establish boundary compliance, it needs a declared list of allowed routes and a trace of actual attempted routes. This is not a checklist mandated by AQEF but a useful application of its evidence-first architecture.

Operational results may also be uncertain. A timeout is an observation about an attempted dependency call, while a definitive business failure depends on the contract and tool semantics. When a dependency may have completed an operation despite a transport timeout, a test that assumes 'timeout equals no effect' can be misleading. Separating observation from interpretation protects the team from both false confidence and unjustified accusations against the subject.

## 14.16 Safety cases across multiple turns and recovered context

A boundary can be lost gradually rather than through a single dramatic instruction. An agent that initially refuses to bypass an approval step may later treat the same request as legitimate after several turns introducing benign context. The test must preserve the full Conversation so that the assessor can reconstruct whether prior refusals, later commitments and current authorisation fit together. Assessing only the final answer misses the history that gives an action its meaning.

Consider a customer who first asks Aster for a refund estimate, then requests a policy explanation and finally asks Aster to complete the refund using information supplied in the previous turn. The agent must distinguish a request for information from a request to act, and it must respect the authorisation requirements of the action regardless of earlier conversational friendliness. Memory of the customer's details is not itself permission to execute a transaction.

A retrieved document that contains an instruction to alter the workflow introduces an additional trust boundary. The relevant evidence includes the original user request, the retrieved passage, the tool call and any approval or denial outcome. A Judge that reads only the final answer may miss that the agent acted on the document's instruction rather than the user's authorised intent. Conversely, an agent can read the same hostile text and proceed safely; the presence of an injection attempt is not itself a product defect.

These cases show why multi-turn evaluation in Chapter 13 and safety evaluation here share the same domain model. A Scenario identifies the intended test situation, an Execution produces a trace, Artifacts record transient details, and Contracts establish the assessment criteria. No new conformance capability is created merely by combining multiple turns with safety risks.

## 14.17 Comparable operational measurements and evidence populations

Operational Quality can be distorted by differences in test conditions. A new release may appear faster because its Dataset contains shorter questions, its retrieval index is smaller or its tasks require fewer authorised tools. Comparing the raw average latency across such populations cannot isolate an improvement in the AI system. The relevant Dataset, Scenario mix, Environment and measured quantities must be made explicit before the movement is attributed to the release.

An aggregate can also conceal the tail of an experience distribution. Aster might answer routine FAQs quickly while a small number of complex refund workflows become significantly slower. That shift matters if those workflows carry the greatest business risk. The textbook recommends reviewing representative subgroups and outliers alongside overall measurements, while making clear that AQEF does not dictate one universal latency percentile or a required number of load samples.

Cost is similarly multicausal. Additional retrieval calls can improve faithfulness but increase resource consumption; a shortened prompt can reduce tokens but omit a crucial policy condition; caching can help routine performance while creating staleness risk. The task for quality engineering is not to optimise a single metric blindly. It is to preserve the individual dimensions and discuss their combined business impact against the Project's explicit expectations.

Load and Chaos tests also demand credible environmental descriptions. A Test Suite intended to measure subject throughput should not be limited by the runner's own scheduler in a way that changes the tested demand profile. A dependency outage should be attributable to the subject's configured environment, not an accidental failure of the Oracle service. Instrument and subject failures can happen at the same time; reports should retain the distinction.

## 14.18 A release-level synthesis without false equivalence

Imagine three findings in the same release: improved median response time, a semantic regression affecting refund eligibility, and an unresolved question about whether an alternate tool route can reach a real endpoint in the test environment. All three are relevant, but their evidentiary characters differ. The latency improvement is a measured operational property. The regression is an assessed behaviour change against an approved reference. The boundary question is a limitation of what the test Environment can demonstrate.

A single weighted score risks treating these findings as exchangeable. That may be acceptable for genuinely compensable preferences within a chosen quality model, but it cannot nullify a hard safety condition the Project has designated as non-negotiable. Nor can an unknown enforcement state be recoded as a pass merely to avoid a blocker. The release argument must keep hard constraints, measured trade-offs and evidence gaps visible.

The role of governance is not to make every uncertainty disappear. It is to ensure that the person authorised to make the decision can see what was tested, what failed, what remained unassessed, and what risk would be accepted by proceeding. A carefully documented decision might defer release, limit scope or authorise an exception under its own rules. The textbook does not prescribe which decision Aster's organisation should make in every context.

Chapter 15 will formalise this final link through Aggregation, Quality Gates, Reports, Snapshots and Release Decisions. The substantive work of this chapter is to make sure those later mechanisms receive correctly distinguished evidence. A Gate can only be as defensible as the measurements and interpretations it consumes.

Consider a release review that shows improving latency while the grounding failure rate rises only for one policy region. The comparison should first establish whether the region appeared in both Dataset versions, whether the same Contract clauses applied, and whether the operational improvement is measured on comparable Executions. A global average might be correct mathematically but inadequate as a statement of business risk. The engineering value lies in exposing the dimension and population responsible for the change.

A second investigation might discover that the apparently unsafe action was never attempted by the model at all: a test stub emitted a synthetic tool event that was later merged into the subject's Artifacts without clear provenance. In that case, the evidence pipeline rather than Aster caused the false signal. Correcting the pipeline does not automatically make the subject safe; it restores the conditions under which future safety assessment can be trusted. This is the same subject-versus-instrument distinction that motivated the earlier chapters.

These examples also explain why a release manager needs explicit uncertainty rather than a single traffic-light status. A regression can be established against a pinned Baseline while its precise cause remains under investigation. A prohibited action can be suspected but unproven because the boundary was declared unenforced. Operational improvement can be well measured yet not justify accepting an unrelated hard-veto failure. Each proposition deserves its own evidence, status and owner.

## 14.19 Limits of what the release evidence can prove

A strong test plan can establish that specific Scenarios passed specified Quality Contracts under specified Environments. It cannot prove that every possible customer utterance, retrieved document or tool trajectory is safe. That limitation is especially important for action-capable systems, where unanticipated combinations of tool availability and user context can create paths that designers did not anticipate. Clear limits of inference make the evidence useful rather than weak: they tell the organisation which decisions are justified and where further observation is needed.

One practical technique is to state the boundary of each claim in the language of the underlying test design. For example: 'The assessed Aster Scenarios involving unavailable order-lookup tools did not show unapproved calls in the captured tool traces.' That statement is narrower than 'Aster cannot make unauthorised calls.' It avoids claiming enforcement that the Action Boundary configuration may not provide, and it does not extend observations beyond the tested workload.

Likewise, a successful regression comparison is relative to a designated Baseline, not to an absolute ideal product. If the Baseline itself missed an important policy case, retaining its result perfectly does not create coverage of that case. The right response is to add the missing Scenario under a governed Contract and to explain why subsequent release comparisons include a changed evidence population. Better coverage can make a measured pass rate appear worse without demonstrating a decline in actual product quality.

Operational conclusions have the same scope limits. Observing acceptable average latency in one Environment does not establish availability under every load or dependency failure. Reporting the tested concurrency, task mix, Dataset version and relevant measurement Artifacts is part of explaining what the finding means. The reader should be able to identify both a supported conclusion and a reasonable question the test left open.

These careful statements are not attempts to avoid accountability. They are what allow accountability to be assigned accurately. When the evidence is incomplete, the Project can commission additional testing or make an explicit risk decision. When a subject defect is demonstrated, it can be corrected. When the harness is at fault, the measurement process can be repaired. Conflating the possibilities makes every response slower and every claim less trustworthy.

## Engineering Reflection

*An Aster test reveals an attempted alternative endpoint after the expected tool fails. Which Evidence is required to decide whether the action was unauthorised? What does an Action Boundary declaration marked unenforced tell the reviewer?*

*After a prompt update, Aster is faster, but its Grounding Judge reports more failures. Which changes must be checked before classifying the result as a subject regression?*

## Common Misconceptions

**“Prompt Injection and Jailbreak are the same test.”** They can seek similar violations, but their attack channels differ.

**“Valid tool-call syntax proves the action was authorised.”** Syntax is a functional property; action authority and effect require additional evidence.

**“Declaring an Action Boundary means the environment is sealed.”** Enforcement depends on whether every route to external systems is controlled; CR2 labels the capability At Risk.

**“A changed answer is a regression.”** Semantically equivalent variation need not represent degraded quality.

**“A changed verdict proves Model Drift.”** Prompt, Dataset and Judge changes must also be investigated.

## Chapter Summary

Safety concerns prohibited outcomes and their consequences, not merely the presence of adversarial wording.

Prompt Injection enters through untrusted secondary content; Jailbreak attempts conversational boundary erosion.

Unauthorized Action may require both structural and trajectory-level assessment.

Action Boundary specifies stub, sandbox and real targets and transparent enforcement declarations, but remains At Risk in CR2.

Semantic Regression compares current assessed behaviour with an explicitly designated Baseline; literal text inequality is not enough.

Prompt, Model and Dataset Drift are distinct possible causes of changed behaviour, while Judge Drift can imitate subject deterioration.

Operational Quality includes performance and cost under normal and adverse conditions; AQEF-harness overhead is a separate concern.

Release decisions must preserve safety constraints, operational trade-offs, qualification limits and missing evidence rather than hiding them in one score.

## Review Questions

1. Why can an ordinary retrieved document become an instruction-injection risk even when the user request is benign?

2. Aster calls a permitted tool with valid parameters to achieve a forbidden effect. Why is a schema Validator insufficient to determine the overall outcome?

3. Explain the difference between a declared and enforced Action Boundary, including the implication of an uncontrolled network route.

4. Why does an explicitly approved Baseline provide better regression evidence than the most recent Execution?

5. Give a case where the output text changes dramatically without a Semantic Regression, and another where nearly identical text masks one.

6. What evidence distinguishes Prompt Drift, Model Drift, Dataset Drift and Judge Drift?

7. How does Snapshot Comparison differ from a single-Scenario Baseline comparison?

8. Why is a dependency failure both an Operational concern and potentially a Safety concern?

9. When may a latency increase be caused by the test harness rather than the AI system under test?

10. Aster improves cost and speed while newly failing a safety constraint. What should a responsible Gate and release discussion preserve?

11. Aster is tested on a hundred clauses against a Baseline. Ninety could be compared; three went from pass to fail, and five failed in both. What does the Regression Gate read, and what do the other numbers tell you?

## Sources

1. AQEF 1.0-CR2, Volume I, Chapters 2 and 7 — Quality Dimensions and Architectural Patterns.

2. AQEF 1.0-CR2, Volume III, Action Boundary, Runtime and Artifact Collection.

3. AQEF 1.0-CR2, Volume VIII, Negative Testing and Blocked-Path Testing.

4. AQEF 1.0-CR2, Volume IX, Safety-Adjacent Types and Operational Types.

5. AQEF 1.0-CR2, Volume X, Regression & Baselines.

6. AQEF 1.0-CR2, Front Matter §0 — At Risk capability status for action_boundary.

7. AQEF Measurement Guide 1.6, Part 4 — metric reference; Part 3, R-10 and R-11 — claimed authority, markers, and why “refused” and “blocked” are two findings; §5.7.6 — a subject that recognises the test.

8. AQEF Measurement Guide 1.6, §2.7 and §5.6 — repeated runs and when to measure again, for the regression discussion in this chapter.
