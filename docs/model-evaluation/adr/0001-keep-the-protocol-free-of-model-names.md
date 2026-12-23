# ADR 0001: Keep the protocol free of model names

- Status: accepted
- Date: 2026-12-23

## Context

The owner works with models from several vendors, in several agent tools, on the same repositories, and wants the outcome to be the same whichever one is used. The vendors' own guidance shows why instructions tied to one model do not last. One vendor reports that an effort level does not produce the same amount of thinking as it did on the previous version of the same model, and that a style rule which the older version mostly ignored is followed literally by the newer one [S3, S4]. Another warns that guidance which helps one of its models can over-constrain another [S19]. A team that builds an agent tool removed more than four fifths of its system prompt for two newer models and measured no loss on its coding evaluations [S8].

## Decision

1. The intent, the requirements, the decisions, the templates and the readme of this folder describe goals, constraints and checks. They name no model, no model family and no vendor.
2. Everything that is true of one model only goes into one profile for that model. Every profile has the same sections in the same order, so that two models can be compared section by section.
3. A repository has one agent entry file. Where a tool reads a file of another name, that file only points to the entry file.
4. A source is cited by its number in [the source list](../Sources.md), not by the name of the vendor.

## Alternatives considered

- One set of instructions per model. It multiplies the text by the number of models, and the copies drift apart.
- No model-specific knowledge anywhere. The breaking changes at a switch are real and differ from model to model, so they have to be written down somewhere.

## Consequences

Adding a model adds one profile and one evaluation record, and changes nothing else. A sentence such as "the newest model tends to do this" cannot be written into a decision. It becomes either a rule that holds for every model or a line in a profile. Reading a profile is one more step at a switch, and [requirement R-10](../prd/Model-evaluation.md) makes that step part of the procedure.

## Verification

The check `model-free` of `verify.py` fails when one of the files named in the decision contains a term from its built-in list or from the "Terms" line of any profile. The check `profiles` fails when the sections of a profile differ from the template. The self-test writes a model name into the requirements and expects the first check to fail.
