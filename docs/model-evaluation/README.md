# Model evaluation protocol

This folder says how work in this repository is specified, proved and re-evaluated, so that the result does not depend on which model does the work. It holds an intent, requirements, decisions, one profile per model and a script that checks all of it. The intent, the requirements and the decisions name no model and no vendor, and the check enforces that.

## When to read it

Do not read this folder before every task. Read it in these three situations.

1. A model, a model version or an effort setting that has not been used here before is about to do work here. Follow [the procedure in the requirements](prd/Model-evaluation.md).
2. Agent instructions, skills, prompts or harness settings in this repository are about to change. Read [ADR 0003](adr/0003-turn-repeated-corrections-into-checks.md) and [ADR 0005](adr/0005-delete-before-adding-when-the-model-changes.md).
3. This repository has no verify commands yet, or an agent is about to run unattended. Read [ADR 0002](adr/0002-prove-work-with-evidence-from-the-real-thing.md) and [ADR 0006](adr/0006-let-verification-earn-autonomy.md), then fill in [the repository profile](Repo-profile.md).

One rule holds for every task, and the agent entry file of the repository repeats it: report work as done only together with evidence from running it.

## The protocol in eight lines

1. Before starting, state what done means as checks that can pass or fail.
2. Prove the result by running the real thing. Show the commands and their output. Say "inconclusive" when a check could not run.
3. Trust a check only after seeing it fail on a broken version.
4. When the same correction is needed a second time, turn it into a type, a lint rule, a test or a script. Keep prose for judgment that cannot be checked.
5. When a new model arrives, change the model and nothing else, then rerun this repository's own tasks at several effort levels. Compare cost per finished task, time, repeatability and kinds of error, not only pass or fail.
6. Then remove instructions that were written for older models, one at a time, and keep each removal only if the tasks still pass.
7. Read the model's profile for what breaks at the switch and what to tune. If there is no profile, write one from the vendor's own documents first.
8. Record the evaluation, and keep the previous model configured until the record says adopt.

## What is in the folder

| File | What it holds | Edited in this repository |
| --- | --- | --- |
| [Intent.md](Intent.md) | What the owner wants, as six intents | No |
| [prd/Model-evaluation.md](prd/Model-evaluation.md) | The requirements and the procedure for a new model | No |
| [adr/0001 to 0008](adr/0001-keep-the-protocol-free-of-model-names.md) | Eight decisions with their reasons | No |
| [model-profiles/](model-profiles/README.md) | Everything that is specific to one model | Only profiles added here |
| [evaluations/](evaluations/README.md) | One record per evaluation run in this repository | Yes |
| [Repo-profile.md](Repo-profile.md) | The verify commands and the agent entry file of this repository | Yes |
| [Sources.md](Sources.md) | Where each claim comes from and how it was read | No |
| `verify.py` | The check for this folder | No |
| `MANIFEST.json` | The version and the hashes of the vendored files | No |

Files marked "No" are vendored from the `model_evaluation` repository. Change them there and sync them from there. A change made here fails the check, because the check compares each vendored file with the manifest.

## Run the check

```text
python verify.py
python verify.py --self-test
```

Run both from this folder, or give the path of the script from anywhere. The first command checks the structure, the cross-references between intents, requirements and decisions, the links, the manifest, and the rule that only model profiles may name a model. The second command breaks copies of the folder in several ways and passes only when every break is caught, which is the proof that the checks can fail.
