# ADR 0006: Let verification earn autonomy

- Status: accepted
- Date: 2026-12-23

## Context

Newer models work alone for hours. Whether that is safe depends less on the model than on what surrounds it. The guide cited in ADR 0002 says that a loop which is not trusted "just produces unchecked work faster", and names four things that must hold before a loop runs alone: the task has been done once by hand or under watch, the agent has the tools and signals a person would use, every stage proves its work and can stop the line, and repeated failures seen in transcripts have been turned into tools, skills or checks [S12]. It adds that a duration is not a finish condition [S12].

A prompt is not a guarantee. One vendor says so about its own suggested prompt text, and advises enforcing in the application whatever must always hold [S3]. A study by a vendor found that about one in seven people caught a dangerous command that was planted in a permission prompt, while an automatic classifier blocked about nine in ten of the same commands [S7]. The advice for tools is least privilege: grant only what the work needs [S26, S18].

Models differ in how readily they stop to ask. Two vendors report that their newest models pause more often than the work needs, and each publishes its own prompt text to correct that. One of them adds that "ask first" wording written for older models is now applied too widely [S3, S19]. A rule about asking therefore cannot live in a prompt that is tuned to one model.

## Decision

1. Autonomy rises in steps: work under watch, then one unattended task, then a queue of tasks that merge themselves. Each step is taken only after the four preconditions above hold at the step below.
2. An unattended run carries a contract: the goal, a finish condition that can pass or fail, the permissions that are granted in advance, an isolated place to work such as its own worktree or sandbox, a decision log, and a point at which the agent stops and writes up why [S12]. Each row of the log records the time, the decision, the reason, a pointer to the evidence and the result [S12].
3. Actions that cannot be undone are blocked or gated by a mechanism outside the model: a permission rule, a sandbox, a protected branch or a pipeline check. They are listed in [the repository profile](../Repo-profile.md). Until the list exists, each such action needs the owner's approval.
4. Work that can be undone proceeds without asking. The agent reports side effects and does not stop for them.
5. The author of a change does not judge it. A session that did not write the change verifies it, the checks are read from the base branch, and a change does not edit its own checks [S9, S11].
6. A warning from another agent is something to check, and not a rule to obey [S2, S3].

## Alternatives considered

- Asking a person before every step. It does not scale, and people approve without reading.
- Full autonomy from the start. It multiplies unchecked work.
- Stating the limits in the prompt alone. How well a prompt is followed varies with the model.

## Consequences

The first unattended run in a repository comes late, after the verify commands, the gates and a few watched runs exist. The gates need setting up once for each repository. The decision log makes a night of work reviewable in minutes.

## Verification

Requirements R-11 and R-12 in [the requirements](../prd/Model-evaluation.md) name the evidence. The check `repo-profile` of `verify.py` fails when the repository profile lacks the section "Actions that cannot be undone".
