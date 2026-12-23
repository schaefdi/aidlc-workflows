# PRD: model evaluation and adoption

- Status: active
- Date: 2026-12-23
- Protocol version: 1.0.0

## Problem

Agents on several models work in the owner's repositories, and new models arrive every few weeks. Each arrival raises the same questions. Is the new model better on this work? What breaks at the switch? Which instructions now do harm? How far can its output be trusted without a person reading every line? Without a fixed procedure the answers come from impressions, the instructions grow with every model, and nobody can say afterwards why a model was adopted.

## Who it is for

The owner, who decides which model works where and what it may do alone. Any agent that works in this repository, whichever model runs it and whichever tool starts it.

## Goals

1. The same checks decide whether work is done, on every model.
2. A new model is adopted or rejected on measurements from this repository's own tasks.
3. Instruction text shrinks as checks take over.
4. Each adoption leaves a record that a later reader can follow.

## Non-goals

Choosing a vendor. Ranking models in general. Running tasks that cost money without the owner's approval. Replacing the repository's own product documents.

## Requirements

Each requirement names the intents it serves, the decision behind it, and the evidence that shows it is met. The intents are in [Intent.md](../Intent.md).

### R-1: Done is stated as checks before work starts

The request, the issue or the first message of a task names the checks that decide whether it is finished. A check is something that can pass or fail when it is run.

- Serves: I-1, I-2
- Decided in: [ADR 0002](../adr/0002-prove-work-with-evidence-from-the-real-thing.md)
- Evidence: the task text lists the checks, and the final report gives the result of each one.

### R-2: The repository has verify commands that any agent can run

[The repository profile](../Repo-profile.md) lists the commands that build, test and exercise this repository. An agent runs them without a setup conversation, and each command has been run at least once since it was written down.

- Serves: I-2
- Decided in: [ADR 0002](../adr/0002-prove-work-with-evidence-from-the-real-thing.md)
- Evidence: the section "Verify commands" of the repository profile, with the date of the last confirmed run.

### R-3: A claim carries evidence from the real artifact

A report of finished work shows the commands that were run and what they printed. Where the change can be seen or heard, it also shows a screenshot, a recording or a before and after. A check that could not run is reported as "inconclusive".

- Serves: I-2
- Decided in: [ADR 0002](../adr/0002-prove-work-with-evidence-from-the-real-thing.md)
- Evidence: the report or the pull request description contains the output or links to the artifact.

### R-4: A check has been seen to fail

A new check is run once against a version that is broken on purpose, and it must fail there. Only then does its passing count.

- Serves: I-2, I-6
- Decided in: [ADR 0002](../adr/0002-prove-work-with-evidence-from-the-real-thing.md)
- Evidence: the failing run and then the passing run. For this folder, the output of `python verify.py --self-test`.

### R-5: A repeated correction becomes a check

The second time an agent needs the same correction, the correction is built into the repository as structure, a type, a lint rule, a test or a script, in that order of preference.

- Serves: I-3
- Decided in: [ADR 0003](../adr/0003-turn-repeated-corrections-into-checks.md)
- Evidence: the commit that adds the check, and no new sentence about the same mistake in an instruction file.

### R-6: Instruction text earns its place

Every instruction file is reviewed when the model changes. Text that restates the code, text that a check enforces and text that was written to steer an older model is removed. Text whose value is disputed is tested on real tasks and removed when it does not help.

- Serves: I-3
- Decided in: [ADR 0003](../adr/0003-turn-repeated-corrections-into-checks.md) and [ADR 0005](../adr/0005-delete-before-adding-when-the-model-changes.md)
- Evidence: the evaluation record lists each instruction file with its size before and after, and what was removed.

### R-7: Model names stay in model profiles

The intent, the requirements, the decisions, the templates and the readme of this folder name no model and no vendor. Knowledge about one model goes into [its profile](../model-profiles/README.md).

- Serves: I-1, I-5
- Decided in: [ADR 0001](../adr/0001-keep-the-protocol-free-of-model-names.md)
- Evidence: the check `model-free` of `verify.py` passes.

### R-8: A new model is evaluated on this repository's own tasks

Before a model is adopted, it runs a small set of tasks taken from this repository's history, at three or more effort levels, with repeated runs where results vary. The record gives the share of tasks passed, the cost per finished task, the time, the spread between repeated runs, the kinds of error and the time a person spent on rework.

- Serves: I-4
- Decided in: [ADR 0004](../adr/0004-evaluate-a-new-model-on-real-work.md)
- Evidence: an evaluation record made from [the template](../evaluations/_template.md).

### R-9: The model changes first and alone

The first run on a new model changes the model identifier and nothing else. Instructions, tools and settings change only afterwards, one change at a time, and each change is kept only if the tasks still pass.

- Serves: I-4
- Decided in: [ADR 0005](../adr/0005-delete-before-adding-when-the-model-changes.md)
- Evidence: the evaluation record shows the run with only the model changed before any run with changed instructions.

### R-10: The profile's list of what breaks is walked before the switch

Before the switch, each item under "What breaks at the switch", "Safeguards, refusals and fallback" and "Data handling" in the model's profile is checked against this repository's code and settings. Limits on how data is kept are put to the owner, who decides.

- Serves: I-4, I-5
- Decided in: [ADR 0007](../adr/0007-record-every-evaluation-and-keep-a-way-back.md)
- Evidence: the section "Breaking-change check" of the evaluation record, with a file and line or "does not apply" for each item.

### R-11: What cannot be undone is gated outside the model

The repository profile names the actions that cannot be taken back, such as publishing, deploying, deleting data, rewriting history and spending money, together with the mechanism that blocks or gates each one. The mechanism is a permission rule, a sandbox, a protected branch or a pipeline check. Until the list exists, every such action needs the owner's approval.

- Serves: I-6
- Decided in: [ADR 0006](../adr/0006-let-verification-earn-autonomy.md)
- Evidence: the section "Actions that cannot be undone" of the repository profile.

### R-12: An unattended run has earned it and carries a contract

An agent runs unattended only after the four preconditions of ADR 0006 hold. The handoff states the goal, a finish condition that can pass or fail, the permissions, an isolated place to work, a decision log and a point at which to stop and write up why.

- Serves: I-6
- Decided in: [ADR 0006](../adr/0006-let-verification-earn-autonomy.md)
- Evidence: the handoff text and the decision log of the run.

### R-13: Every evaluation is recorded and the way back stays open

Each evaluation ends in a record with one of four decisions: adopt, hold, reject or roll back. The exact model identifier is pinned in the configuration. The previous model stays configured until a record says adopt.

- Serves: I-4
- Decided in: [ADR 0007](../adr/0007-record-every-evaluation-and-keep-a-way-back.md)
- Evidence: the record in `evaluations/`, and the configuration that still names the previous model as the fallback.

### R-14: The protocol is vendored unchanged and checked by script

The vendored files of this folder match the manifest. The agent entry file of the repository points to this folder, or the repository profile says why it does not.

- Serves: I-1
- Decided in: [ADR 0008](../adr/0008-vendor-the-protocol-and-check-it-by-script.md)
- Evidence: `python verify.py` passes.

## Procedure when a new model arrives

1. Read the model's profile. If there is none, copy [the profile template](../model-profiles/_template.md) and fill it from the vendor's own documents, marking what was not confirmed (R-7).
2. Walk the profile's list of what breaks, its safeguards and its data handling against this repository, and put data questions to the owner (R-10).
3. Confirm that the verify commands in the repository profile run (R-2).
4. Pick three to ten tasks from this repository's history that have objective checks, and get the owner's approval for the cost of running them (R-8).
5. Run the tasks with only the model identifier changed, at the vendor's default effort level, one level below and one level above (R-8, R-9).
6. Remove instruction text one change at a time and rerun, keeping each removal only if the tasks still pass (R-6, R-9).
7. Add a model-specific line only where the behaviour it corrects was seen on the tasks, and note it in the record (R-9).
8. Write the evaluation record and the decision (R-13).
9. On adopt, pin the model identifier and keep the previous one configured as the fallback. On any other decision, change nothing (R-13).
10. Run `python verify.py` (R-14).

## How to tell that the protocol itself works

`python verify.py` passes, `python verify.py --self-test` reports every break as caught, and each model in use has an evaluation record.

## Open questions

The task set of each repository does not exist yet. Requirement R-8 cannot be met until the first evaluation builds it.
