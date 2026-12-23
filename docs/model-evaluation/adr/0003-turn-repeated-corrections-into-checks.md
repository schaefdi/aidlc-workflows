# ADR 0003: Turn repeated corrections into checks

- Status: accepted
- Date: 2026-12-23

## Context

Instruction text works only as far as a model chooses to follow it, and how far that is changes from one model to the next. A check works the same for every model. The engineer whose work is cited in ADR 0002 orders the things that make agent output trustworthy with the deterministic ones first: the design of interfaces and of the architecture, then lint rules, types, compilers and tests, then verification at run time and formal verification, and last a small amount of prose in rules, skills and the agent entry file [S14, S16]. The rule for corrections in the same engineer's guide is that advice repeated twice becomes "a lint, check, or script" [S13], and a post by the same author calls unstructured text in a codebase a liability [S15].

The vendors agree on the direction. One advises keeping the agent entry file short and adding a rule only after a mistake has repeated [S18]. Another advises removing from it whatever a linter or a hook can enforce, and reports that words of emphasis make newer models apply a rule too widely [S7, S8]. A third advises reviewing the file often to remove outdated rules [S25].

## Decision

1. When an agent needs the same correction a second time, the correction is built into the repository. The remedies are tried in this order: a structure that makes the mistake impossible, a type or a lint rule, a test, a script, and prose last.
2. The message of a lint rule says how to fix the cause, so that an agent does not route around the rule [S14].
3. Prose stays only for judgment that cannot be checked. It is short, and it says when it applies and why.
4. Instruction text whose value is disputed is tested and not argued about. The test uses one or two real tasks from the repository with an objective rubric. The conditions differ only in the text under test. Each condition is run at least three times from a clean state. The rule for what gets deleted is fixed before the runs. The results are graded without the grader knowing which condition produced them. Text that does not beat the smaller set by the margin fixed in advance is deleted [S15].

## Alternatives considered

- Adding a sentence to the agent entry file for each mistake. The file grows, every session pays for it, and the next model may follow an old sentence too literally.
- Correcting by hand in the conversation. The correction is lost when the session ends.

## Consequences

Each correction costs more the first time, because writing a check is more work than writing a sentence. It costs nothing afterwards, on any model. Instruction files shrink over time. The test in point 4 costs money to run and needs the owner's approval, as [requirement R-8](../prd/Model-evaluation.md) says for every run that is paid for.

## Verification

Requirements R-5 and R-6 name the evidence: the commit that adds the check, and the size of each instruction file before and after a review. The fourth point was read through an unofficial compilation [S17] and not from the original post, as [the source list](../Sources.md) says, and should be checked against the original before it is relied on in detail.
