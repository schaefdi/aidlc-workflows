# Model profiles

This folder is the only place in the protocol where a model or a vendor may be named. Each profile holds what is true of one model: how to choose it, how its effort control works, how to get the most out of it, what to remove from older prompts, how it behaves as an agent, what breaks at the switch, its safeguards, its data handling and what was not confirmed. All profiles have the sections of [the template](_template.md) in the same order, so that two models can be compared section by section.

## Profiles

| Model | Profile | Checked | Evidence |
| --- | --- | --- | --- |
| Claude Opus 5.6 | [claude-opus-5-6.md](claude-opus-5-6.md) | 2026-12-23 | Vendor's documents and developer blog |
| GPT-6.3 Astra | [gpt-6-3-astra.md](gpt-6-3-astra.md) | 2026-12-23 | Vendor's documents and developer blog |
| Gemini 4 Carbon | [gemini-4-carbon.md](gemini-4-carbon.md) | 2026-12-23 | Vendor's documents |

The first profile is the most detailed, because its vendor published the most about getting the most out of the model in the week it was written. That is a difference in what was published, and not a recommendation.

## Before relying on a profile

A profile is a snapshot. Models, prices and limits change, and vendors revise their guidance. Before a profile is used for a switch, open the vendor's documents named in its last section, correct what has changed, and set the line "Profile checked" to the date of that check. A profile that came with the protocol is corrected in the `model_evaluation` repository. A profile that was added in this repository is corrected here.

## Adding a profile

1. Copy [the template](_template.md) to a file named after the model, in lower case with hyphens.
2. Fill it from the vendor's own documents first. Use what other people wrote only where the vendor is silent, and say so in the section "Status of this profile". A profile that is added in this repository gives the addresses of its sources in its own last section, because the shared source list is vendored and cannot be extended here.
3. Write "not stated in the sources read" where a section has no answer. An empty section fails the check, and a guess is worse than a gap.
4. On the line "Terms", list the words that name the model, its family and its vendor. The check uses them to keep those names out of the intent, the requirements and the decisions. A term that is also an ordinary word makes the check flag ordinary sentences, so leave such a word out if the check then fails on text that names no model.
5. Run `python verify.py` from the folder above this one.
6. Follow the procedure in [the requirements](../prd/Model-evaluation.md) before the model does real work.
