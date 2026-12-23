# ADR 0008: Vendor the protocol and check it by script

- Status: accepted
- Date: 2026-12-23

## Context

The owner wants the same protocol in every repository, read by agents on any model. Text that is copied by hand drifts. The sources behind this protocol prefer a script to a sentence wherever a step can be done the same way every time [S13], and ask that a change does not edit its own checks [S9]. One vendor notes that an agent entry file should say how to verify work [S18].

The source repository of the protocol is private. An agent that works in another repository cannot be assumed to have access to it, so a link alone would not do.

## Decision

1. The protocol lives in the `model_evaluation` repository. Each repository holds a copy of it in a folder named `model-evaluation`. The folder sits inside the documentation folder of the repository, or at the root where the repository has no documentation folder that it tracks.
2. `MANIFEST.json` in that folder records the version of the protocol and a hash of each vendored file. The hash is taken after line endings are normalised, so that a checkout on any system gives the same value.
3. Three kinds of file are local and not in the manifest: the repository profile, the evaluation records, and profiles for models that the source repository does not cover yet.
4. `verify.py` checks the folder: the required files, the manifest, the numbering and the sections of the decisions, the cross-references between intents, requirements and decisions, the links, the source numbers, the shape of profiles and records, the rule of [ADR 0001](0001-keep-the-protocol-free-of-model-names.md), and the pointer from the agent entry file.
5. `verify.py --self-test` breaks copies of the folder and passes only when each break is caught.
6. The agent entry file of the repository holds a short pointer to the folder between two marker comments. The pointer says when to read the folder and how to run the check. Where the entry file must stay untouched, the repository profile says so and gives the reason.
7. A change to the protocol is made in the source repository, gets a new version, and reaches the other repositories as a pull request.

## Alternatives considered

- A submodule. Every clone and every agent session would need access to the private source repository.
- A link to the source repository. An agent without access could not read the protocol.
- A copy without a manifest. Local edits would go unnoticed and the copies would drift apart.

## Consequences

An update means one pull request per repository. The check runs wherever Python 3.8 or newer is installed and needs nothing else. It is not wired into a pipeline by the rollout, so until a repository adds that step, agents and people run it by hand.

## Verification

`python verify.py` passes in the repository, and `python verify.py --self-test` reports every break as caught.
