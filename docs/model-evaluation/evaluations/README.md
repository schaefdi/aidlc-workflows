# Evaluations

This folder holds one record for each evaluation of a model in this repository. A record is the evidence behind the decision to adopt a model, to wait, to reject it or to go back to the previous one. [ADR 0004](../adr/0004-evaluate-a-new-model-on-real-work.md) says what is measured, and [ADR 0007](../adr/0007-record-every-evaluation-and-keep-a-way-back.md) says why the record is kept.

## Writing a record

1. Copy [the template](_template.md) to a file named with the date and the model identifier, for example `2027-01-15-some-model-id.md`.
2. Fill every section. Write "does not apply" with a reason where a section has nothing to report. An empty section fails the check.
3. Set the line "Decision" to one of four values: adopt, hold, reject or roll back.
4. Run `python verify.py` from the folder above this one.

## Rules for a record

- A record reports only what was run in this repository. No number is estimated, and none is carried over from a vendor's benchmark or from another repository.
- A run that costs money needs the owner's approval before it starts. The record names the budget that was approved.
- The record names the commands that were run and says where the raw output is kept, so that a later reader can repeat the run.
- A record is not edited after the decision. A new evaluation of the same model gets a new record with a new date.
- A set of three to ten tasks is small. The record gives the spread between repeated runs and says what the numbers cannot show.

## Where the records are listed

This file is vendored and stays unchanged. The section "Evaluations" of [the repository profile](../Repo-profile.md) lists the records of this repository, each with its date, the model and the decision.
