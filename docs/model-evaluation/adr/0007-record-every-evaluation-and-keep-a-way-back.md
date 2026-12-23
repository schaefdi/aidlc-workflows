# ADR 0007: Record every evaluation and keep a way back

- Status: accepted
- Date: 2026-12-23

## Context

A model switch can break code without raising an error. The profiles in this folder list changes of that kind for three current models: output that used to be guaranteed to match a schema and no longer is, earlier messages that may no longer be edited, parameters that are now ignored or rejected, changed limits on output, and reasoning that is lost when a conversation moves to another model [S4, S5, S21, S23]. Frameworks that do not know a new model identifier can send requests that are rejected [S4].

Other differences are policy and not code. Safety classifiers can stop a request, and vendors differ in whether and how a request can fall back to another model [S1, S3]. Rules on how long data is kept differ per model and can exclude a model for an organisation [S5, S23]. One vendor advises pinning production to an exact model version and keeping evaluations to watch behaviour across upgrades [S20]. A guide to choosing between models notes that changing the model in the middle of a session loses the prompt cache [S10].

## Decision

1. Before a switch, each item in the sections "What breaks at the switch", "Safeguards, refusals and fallback" and "Data handling" of the model's profile is checked against the repository's code and settings, and the result is written into the evaluation record.
2. Questions about how data is kept are put to the owner. The agent does not decide them.
3. The exact model identifier is pinned in the configuration. Aliases that move to the newest version are not used where the result matters.
4. The previous model stays configured as the fallback until an evaluation record says adopt.
5. The application handles a stopped or refused request explicitly, in the way the profile describes, and does not treat it as a normal answer.
6. Every evaluation ends in a record made from [the template](../evaluations/_template.md), with one of four decisions: adopt, hold, reject or roll back.

## Alternatives considered

- Switching and watching for errors. Several of the changes listed in the profiles produce wrong output without an error.
- Keeping no record. The reason for an adoption is forgotten by the time the next model arrives.

## Consequences

A switch produces one short document. Rolling back is a change of configuration, because the previous identifier is still there. A profile that is out of date weakens the first point, so [the profile index](../model-profiles/README.md) asks that a profile be checked against the vendor's documents again before it is relied on.

## Verification

Requirements R-10 and R-13 in [the requirements](../prd/Model-evaluation.md) name the evidence. The check `evaluations` of `verify.py` fails when a record lacks the section "Breaking-change check" or a valid decision.
