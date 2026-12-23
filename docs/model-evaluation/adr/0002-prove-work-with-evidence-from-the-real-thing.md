# ADR 0002: Prove work with evidence from the real thing

- Status: accepted
- Date: 2026-12-23

## Context

A model can report success fluently whether or not the work succeeded. The published guide of an engineer who reports shipping about three thousand changes in a month with coding agents [S14] puts it this way: "It compiles" is not evidence, and "An artifact beats a plausible explanation", because an artifact can be challenged without repeating the whole run [S11]. The same guide observes that verification is the slowest step in agent work because it usually waits for a person, so the agent has to be able to do it [S11].

The vendors say the same in their own terms. One advises handing over the whole problem together with a way for the model to check the result [S2]. Another advises describing the result, how to verify it, and which decisions the model may make alone, and warns that a patch tool can report success after it failed [S20]. A third lists the build, test and lint commands and the way to verify that work is done among the things an agent entry file should hold [S18]. A team that builds an agent tool ranks end-to-end tests first because they are hard to fool [S9].

## Decision

1. Done is stated before the work starts, as checks that can pass or fail.
2. The check matches the change. A command-line change runs the real command. A change to an interface walks the changed flow in the running application. A parser or a migration replays a saved input. A performance change compares measurements from before and after. A storage change reads back what was written [S11].
3. Evidence is an artifact that the owner can inspect: the commands with their output, a failing test followed by the same test passing, a screenshot, a recording, a trace.
4. "Inconclusive" is an honest result. A confident report without evidence is treated as a warning sign [S11].
5. A check that has never been seen to fail proves nothing. A new check is shown failing on a broken version before its passing counts [S11].
6. The repository keeps its verify commands in [the repository profile](../Repo-profile.md). Where the application has to be launched and driven, the repository keeps a committed script or skill for that, with steps to launch, to check health, to drive a feature, to capture evidence and to clean up, and a map of the features and of the result that proves each one [S11].

## Alternatives considered

- Review by reading the diff. It does not scale with the number of changes, and it misses what only shows when the code runs.
- Trust in the test suite alone. Tests that assert how the code is built, and not what its users can observe, pass while the behaviour is broken [S13].

## Consequences

Verification takes a large share of the effort. A talk by the engineer cited above reports that a colleague spends about 70 percent of a day's tokens on verification, a figure that was read through a secondary source [S14]. Review moves from reading every line to inspecting artifacts. A repository without a way to run and drive its product has to build one before agents can be trusted with it.

## Verification

Requirements R-1 to R-4 in [the requirements](../prd/Model-evaluation.md) name the evidence. This folder applies the rule to itself: `python verify.py --self-test` breaks copies of the folder and passes only when each break is caught.
