# Intent: work that holds on any model

Read this first when a new model is about to be used, or when the way agents are instructed and checked in this repository is about to change. It says what the owner wants. [The requirements](prd/Model-evaluation.md) say what that asks for, and the decisions in `adr/` say how and why.

## What the owner asked for

In the owner's words, from 2026-12-23:

> "create intents and adr, prd that needs to be checked by agents for new models and especially the opus 5.6 approach to how to get most out of it"
>
> "with also verification"
>
> "look up lauren tans post or blog entries on x … on how agents should work and be verified tested"
>
> "it also at the end shouldnt matter if it is opus 5.6 astra 6.3 or gemini 4 carbon"
>
> "maybe gemini and codex have also best practices for this so look them up as well"

The last two lines set the frame. The guidance of each vendor was read, and so was the published work of an engineer who ships with agents at scale. What they agree on became the six intents below. What is true of one model only went into that model's profile.

## I-1: The same outcome on any model

Work in this repository is specified by goals, constraints and checks. It is not specified by instructions that were tuned to one model. Changing the model must not change what done means.

- Why: instructions written for one model age when the next one arrives, and the vendors themselves report that guidance for older models holds newer ones back [S3, S8, S19].
- Holds when: the intent, the requirements and the decisions name no model, and the same checks decide whether work is done whichever model did it.
- Decided in: [ADR 0001](adr/0001-keep-the-protocol-free-of-model-names.md) and [ADR 0008](adr/0008-vendor-the-protocol-and-check-it-by-script.md).
- Required by: R-1, R-7, R-14.

## I-2: Evidence, not assertion

A claim that work is done counts only together with evidence from running the real thing. Reading the code, a passing build and a confident summary are not evidence.

- Why: a reply without evidence cannot be challenged without repeating the whole run, and verification that waits for a person is the slowest step in agent work [S11].
- Holds when: every report of finished work carries the commands that were run and what they printed, or says "inconclusive" and names the check that could not run.
- Decided in: [ADR 0002](adr/0002-prove-work-with-evidence-from-the-real-thing.md).
- Required by: R-1, R-2, R-3, R-4.

## I-3: Checks before prose

When an agent makes the same mistake twice, the fix is a check that fails, and the last resort is a sentence in an instruction file. Instruction text stays only where judgment cannot be checked, and only while it can be shown to help.

- Why: a check holds for every model, while prose holds only as far as a model chooses to follow it, and a newer model may follow an old sentence too literally [S13, S16, S7].
- Holds when: each repeated correction can be traced to a type, a lint rule, a test or a script, and the instruction files get shorter over time.
- Decided in: [ADR 0003](adr/0003-turn-repeated-corrections-into-checks.md) and [ADR 0005](adr/0005-delete-before-adding-when-the-model-changes.md).
- Required by: R-5, R-6.

## I-4: A new model means re-evaluation, not rewriting

A new model is adopted on evidence from this repository's own work. The switch is tested first with nothing else changed, the result is recorded, and the way back stays open until the record says adopt.

- Why: an effort level does not mean the same amount of thinking from one model version to the next, a newer model at a lower level can match an older one at a higher level, and several changes made at once cannot be told apart [S6, S3, S21].
- Holds when: each model in use has an evaluation record that names the tasks, the effort levels, the measurements and the decision.
- Decided in: [ADR 0004](adr/0004-evaluate-a-new-model-on-real-work.md), [ADR 0005](adr/0005-delete-before-adding-when-the-model-changes.md) and [ADR 0007](adr/0007-record-every-evaluation-and-keep-a-way-back.md).
- Required by: R-8, R-9, R-10, R-13.

## I-5: What is specific to one model stays in its profile

Parameter names, limits, breaking changes, safeguards, prices and prompting advice differ between models and change with each release. They are data. They live in one profile per model, all profiles have the same shape, and nothing else depends on them.

- Why: this keeps the protocol stable while models change, and it lets two models be compared section by section.
- Holds when: adding a model means adding one profile and one evaluation record, and no other vendored file changes.
- Decided in: [ADR 0001](adr/0001-keep-the-protocol-free-of-model-names.md).
- Required by: R-7, R-10.

## I-6: Verification earns autonomy

An agent works alone for hours, or merges its own work, only where the verification loop already exists and has caught real failures. What cannot be undone is stopped by a mechanism outside the model, because a prompt is not a guarantee.

- Why: a loop that is not trusted produces unchecked work faster, and the mess grows with every round [S12].
- Holds when: every unattended run has a finish condition that can pass or fail, a decision log and a way to stop, and every action that cannot be undone is named together with the mechanism that gates it.
- Decided in: [ADR 0006](adr/0006-let-verification-earn-autonomy.md).
- Required by: R-4, R-11, R-12.

## What this intent does not cover

It does not choose a vendor or a model for the owner. It does not replace the intent, the decisions or the requirements that a repository keeps for its own product. It does not ask for benchmark runs beyond the small set of tasks that decides an adoption.
