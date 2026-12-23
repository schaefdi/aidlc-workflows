# ADR 0004: Evaluate a new model on real work

- Status: accepted
- Date: 2026-12-23

## Context

Public benchmarks do not say how a model does on one repository's work. Six teams that evaluate new models described what they do instead: they build the evaluation from their own work and grade it against the standard of their own experts, they test every effort level again when a model arrives, they score more than pass or fail, and they maintain the evaluation as tasks become too easy [S6]. Several of them found that a newer model at a lower effort level matched an older one at a higher level for fewer tokens [S6].

One vendor states that an effort level does not mean the same amount of thinking on a new version as on the previous one, and advises starting at the default and testing several levels, including the lowest [S3]. A guide to choosing between models advises adding a way for the model to verify its work first, raising the effort second and changing to a larger model third, and judging cost per finished task [S10]. Another vendor advises building tests and evaluation checks before changing a prompt in production, and comparing each change on the same tasks with the settings that production uses [S20, S21].

## Decision

1. Each repository keeps a small set of tasks from its own history, each with a check that is objective: a merged change that can be replayed, a bug with a regression test, a file with known defects. Three to ten tasks are enough to decide an adoption.
2. A new model runs the set at three or more effort levels, starting from the vendor's default. Where results vary between runs, each level is run three times.
3. The record gives, for each level: the share of tasks passed, the cost per finished task, the time, the tokens, the spread between repeated runs, the kinds of error with missed defects and false alarms counted separately, and the time a person spent on rework [S6].
4. The model is adopted at the lowest level that meets the bar which the owner set for that kind of work [S6].
5. A task that every model passes is retired and a harder one takes its place [S6].
6. Runs that cost money need the owner's approval for the budget before they start.

## Alternatives considered

- Adopting on the vendor's benchmark numbers. They are measured on other work, and vendors report them for their own models.
- Adopting by impression after a few sessions. It cannot be repeated, and it leaves no record.

## Consequences

A set of this size is noisy, and the record has to say so and give the spread. Building the first set takes effort that later evaluations reuse. A model that scores higher but raises false alarms, or needs more rework, can lose to a cheaper setting, and the record shows why.

## Verification

Requirement R-8 in [the requirements](../prd/Model-evaluation.md) names the evidence. The check `evaluations` of `verify.py` fails when a record lacks a section of [the template](../evaluations/_template.md) or has no valid decision.
