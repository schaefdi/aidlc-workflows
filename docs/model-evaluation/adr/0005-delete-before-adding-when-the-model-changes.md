# ADR 0005: Delete before adding when the model changes

- Status: accepted
- Date: 2026-12-23

## Context

When a new model behaves differently, the first impulse is to add instructions. The vendors of three model families advise the opposite, each for its own models. One says to change the model name, keep the other settings, tools and effort, and only then try removing broad instructions one at a time, comparing each removal on the same tasks [S21]. Another says to keep the prompts that work, to change them only where a described behaviour shows up, and to remove outdated style rules [S3]. A third says that elaborate recipes written for earlier models can hinder a newer one, and that instructions which pushed older models to test now cause needless testing [S19].

Measurements point the same way. On one benchmark a ritual of repeated lookups raised cost by about a quarter, a reviewer on every tool call raised it by about nine tenths, and an order to delegate fact-finding raised it by about half, each without a gain in accuracy [S8]. A countdown of tokens that was not enforced made the model stop early [S8].

## Decision

1. The first run on a new model changes the model identifier and nothing else.
2. Instructions are then removed one change at a time. The candidates are words of emphasis, step-by-step recipes, orders to think harder where an effort setting exists, encouragement to test that was written for an older model, blanket rules of style, corrections for mistakes that the new model does not make, and anything that a check already enforces [S7, S8, S19].
3. A removal is kept when the tasks of [ADR 0004](0004-evaluate-a-new-model-on-real-work.md) still pass, and reverted when they do not.
4. A line is added only where the behaviour it corrects was seen on those tasks. The line goes where the model's profile says it belongs, and the evaluation record notes it.
5. Harness structure is treated like instruction text: reviewers on every step, forced delegation, fixed roles and budgets that are not real are removed first and added back only on evidence [S8].

## Alternatives considered

- Rewriting the instructions for each new model. The effect of the model and the effect of the rewrite cannot be told apart.
- Leaving the instructions untouched for good. They keep costing tokens, and some of them now do harm.

## Consequences

A switch takes several runs, not one. The instruction files get shorter with each model. A rule that guards against something that cannot be undone is not a candidate for removal. It moves to a mechanism, as [ADR 0006](0006-let-verification-earn-autonomy.md) decides.

## Verification

Requirements R-6 and R-9 in [the requirements](../prd/Model-evaluation.md) name the evidence: the evaluation record shows the run with only the model changed, then each removal with its result.
