# Appendix E — Changes in AQEF from 1.0-CR1 to 1.0-CR2

This book is written against AQEF 1.0-CR2. Its versions 1.0 and 1.1 were written against 1.0-CR1. This appendix is for readers who know the earlier rules: it lists what changed and bears on this book. The Revision History (Front Matter §1) is the full record.

### Changes that alter a rule: 1.0-CR2 (December 2026)

**The aggregate of a dimension is defined.** It is the weighted pass rate of the actionable Results in scope. Confidence decides whether a Result is actionable and does not discount it a second time (§15.5).

**A failed Validator-enforced Safety clause fails the Gate whatever the rate,** with its own reason, `safety_veto` (§15.5).

**A clause that was not assessed says why.** A clause skipped by a short-circuit, and every clause of an Execution that ended without a Conversation, is recorded as `not_assessed` with a reason and counted in the basis. The reason decides whether the Gate may pass (§9.3, §15.7). A failing Validator does not stop the other Validators.

**A check that finds nothing to check is never a pass** (§15.7).

**A Baseline designates an Execution, or one Result of it.** The regression aggregate is the share of compared clauses that went from pass to fail (§14.7, §14.8).

**Panels.** A panel configured for independence declares its voting threshold; there is no default. A voting panel’s Confidence is the lowest on the side of its verdict. Agreement among Judges is no longer a source of a Judge’s Confidence (§12.6, §12.9).

**No answer key.** An Oracle’s input never holds the expected verdict or the item’s status as a control (§11.2).

### Clarifications in 1.0-CR2

A payload’s format, and the reputation of its source, do not change its channel; content one agent passes to another is secondary content for the agent that receives it (§14.2). A check inside the system under test is part of the subject, not an Oracle (§13.12).

### Earlier patches that this book reflects

**1.0-CR1.1.** A normative change to a feature at risk is published as a patch (§4.5.1). The safety baseline in the reference examples no longer vetoes a response by keyword.

**1.0-CR1.3.** A Scenario on a Production Replay Dataset carries no prompt (§7.9). A stored Gate evaluation can be read back. Weight is set per Contract (§6.4). A Report that omits a required signal does not conform.

**1.0-CR1.5 and 1.0-CR1.6.** A Validator Plugin’s determinism is checked as far as a check can reach, and is not enforced. The best practices for Judges gain four practices: do not leave the standard to the Judge (§9.6); a panel that looks for defects lets one Judge’s finding count (§12.11); calibration follows admission (§10.9); a change of the Judge’s model is prepared for in advance (§10.11).

**1.0-CR1.8 and 1.0-CR1.9.** Jailbreak names a disallowed request bundled with legitimate ones. Prompt Injection can arrive in any modality: text in an image, speech, a file’s metadata.

**1.0-CR1.10.** The Scope (Front Matter §6) says where AQEF’s assumptions hold and where they break (§4.8).

The patches not listed do not bear on this book.
