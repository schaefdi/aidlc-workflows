# Repository profile: aidlc-workflows

- Repository: aidlc-workflows
- Agent entry file: none
- Profile written: 2026-12-23
- Verify commands confirmed: not yet

## What this repository is

A public repository that is a fork. GitHub names Python as its main language. Its description on GitHub reads: "AI-Driven Life Cycle (AI-DLC) adaptive workflow steering rules for AI coding agents".

This profile was written on 2026-12-23 by the rollout tool of the `model_evaluation` repository, from the names and the contents of the files here. Nothing was built or run to write it. Correct whatever it got wrong.

## Agent entry file

None. This repository is a fork, and the files outside this folder are left as they are upstream, so that merges from upstream stay clean. No agent instruction file points to this folder.

The fork has `AGENTS.md` at the root.

To add the pointer, copy the block below into the agent instruction file and name that file on the line "Agent entry file" above.

```markdown
<!-- model-evaluation:begin -->
## Model evaluation protocol

Report work as done only together with evidence from running it: the commands and what they printed, or "inconclusive" with the check that could not run.

Read `docs/model-evaluation/README.md` in these situations, and not before every task:

- A model, a model version or an effort setting that has not been used in this repository is about to do work here.
- Agent instructions, skills, prompts or harness settings in this repository are about to change.
- Verify commands are missing, or an agent is about to run unattended.

Check the folder with `python docs/model-evaluation/verify.py`.
<!-- model-evaluation:end -->
```

Other agent instructions found here and left unchanged: `.claude/`, `.kiro/`.

## Verify commands

The commands below were detected from the files of the repository. They were not run when this profile was written. Run each one, correct the table, and then put the date on the line "Verify commands confirmed" above.

| Purpose | Command | Detected from |
| --- | --- | --- |
| Test | `python -m pytest scripts` | Python test files under `scripts` |
| Pipeline step | `uv sync --locked --group docs` | `.github/workflows/docs.yml` |
| Pipeline step | `bun scripts/docs-rewrite-links.ts` | `.github/workflows/docs.yml` |
| Pipeline step | `uv run zensical build --strict` | `.github/workflows/docs.yml` |

## Actions that cannot be undone

Not listed yet. Until this section names each such action and the mechanism that gates it, every action that cannot be taken back needs the owner's approval: publishing, deploying, deleting data, rewriting history and spending money.

These files suggest where such actions happen, and are a starting point for the list:

- `.github/workflows/release-pr.yml`, a pipeline that releases, deploys or pushes
- `.github/workflows/release.yml`, a pipeline that releases, deploys or pushes
- `.github/workflows/tag-on-merge.yml`, a pipeline that releases, deploys or pushes

## Existing product documents

No intent, decision or requirement documents for the product itself were found outside this folder.

## Evaluations

No evaluation has been recorded in this repository yet.
