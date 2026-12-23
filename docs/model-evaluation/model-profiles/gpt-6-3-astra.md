# Model profile: GPT-6.3 Astra

- Vendor: OpenAI
- Model id: `gpt-6.3-astra`
- Released: not stated in the sources read
- Profile checked: 2026-12-23
- Evidence: the vendor's API guides, model page, developer blog and best-practices page for its coding agent
- Terms: openai, chatgpt, gpt, codex, astra

## Status of this profile

Written from the vendor's own pages only [S18, S19, S20, S21, S22]. Write-ups by other people were found and were not used, because they disagree with each other about the name and the details of the model. The pages were read through a fetch tool that returns extracted text. The last third of the best-practices page for the coding agent came as a summary by that tool [S18]. The developer blog post speaks of "GPT-6 Astra" without a version number [S19], so it is not certain that every point in it holds for version 6.3. No evaluation has been run on the owner's repositories yet.

## When to choose it

- The API guide calls `gpt-6.3-astra` a strong default "when in doubt" [S20].
- The best-practices page for the coding agent advises starting most tasks with another of the vendor's models, GPT-6.2 Sol, and using this model for changes that span packages [S18].
- In the mode the vendor calls persistent reasoning, the model can work for up to 24 hours on a hard problem [S21].
- Pricing per million tokens is $8 for input and $40 for output. Above 272,000 input tokens the whole request is billed at $16 and $60. Batch costs half and fast mode costs double [S22].
- The context window is 1,050,000 tokens, with at most 922,000 for input and 128,000 for output [S22].

## Effort and thinking control

- The parameter is `reasoning.effort`. The levels are `low`, `medium`, `high`, `xhigh` and `max` [S21].
- The default level is not stated in the pages read.
- The best-practices page for the coding agent suggests starting this model at its lowest level, which it calls Light and which is `low` in the configuration, and going higher for complex changes, debugging and long agentic work [S18].
- With persistent reasoning, leave the effort out [S21].
- The mode `pro` and the service tier `ultrafast` are not supported on this model [S21].

## Getting the most out of it

1. Describe the result you need, how to verify it, and which decisions the model may make on its own [S20].
2. Define completion before the work starts. If the full loop of running, inspecting and fixing is wanted, say so in the request [S19].
3. Give explicit permission for safe steps, such as running local tests without asking for approval at each step, because the model can be tentative [S19].
4. Keep the instruction to persist explicit, for example to keep going until the request is completely resolved before ending the turn [S20, S21].
5. Ask for a plan, for a short explanation before a major tool call, and for progress tracked in a task list [S20].
6. State what to do when a part is blocked: finish the rest and explain what could not be done [S21].
7. For frontend work, name the libraries [S20].

## What to remove or change in older prompts

- Change the model first and keep the other settings. Then try removing broad instructions about formatting, coding style and frontend design, one at a time, and compare each removal on the same tasks [S21].
- Keep the conventions, design requirements and output formats that the application relies on [S21].
- Remove recipes that prescribe every step. Skills written as itineraries for older models can hinder this one [S19].
- Remove encouragement to test that was written for older models, because it causes needless testing [S19].
- Soften "ask first" wording, because the model may stop where the owner would be glad for it to continue [S19].
- Do not make the agent read a stack of documents before every edit. Point to each document for the situation it covers [S19].
- Keep the descriptions of skills short and say when to use each skill. Make the root document of a skill a small router to its supporting files [S19].
- An instruction to stop for review after the first implementation pulls the model toward stopping early [S19].

## Agentic behaviour to expect

- It can be more tentative than its predecessors and may wait for permission that the owner would have given [S19].
- It checks its work and tries a different approach when a check fails, in the vendor's description [S22].
- It tests without being told to [S19].
- In long tasks the sample prompts ask for a short progress note about once a minute [S21].
- The pages read say nothing about sub-agents for this model. The best-practices page advises handing bounded tasks such as exploration, tests and triage to sub-agents in general [S18].

## What breaks at the switch

1. Coming from `gpt-6.2-astra`, change the model name and keep the tools, the settings and the effort [S21].
2. Remove `mode: "pro"` from the reasoning settings [S21].
3. Change the service tier `ultrafast` to `fast`, or leave it out. On the Agents API the tier must change in the same request as the model, or the update fails [S21].
4. The output array of a response can hold several items. Do not assume that the text is the first item [S21].
5. The patch tool can report success after a failure, so validate patches [S20].
6. Fine-tuning, predicted outputs and the Realtime endpoint are not supported [S22].
7. Guidance that helps other models of the same vendor may over-constrain this one, so instruction files shared between them need a review [S19].

## Safeguards, refusals and fallback

Not stated in the sources read. None of the pages covers how a refused request shows up or whether it can fall back to another model.

## Data handling

Not stated in the sources read. The owner has to check the vendor's data controls before the switch.

## Verification notes

- For unsupervised tasks, define how the result is verified, with unit tests or commands. For an animation, check the motion between frames [S21].
- The agent entry file of a repository should hold the build, test and lint commands and the way to verify that work is done [S18].
- The coding agent has a review command that compares against a base branch, uncommitted changes or one commit [S18].
- The vendor advises pinning production to an exact model version and building evaluations before changing prompts [S20].

## Open questions

- The release date and the default effort level.
- How refusals and data retention work for this model.
- Whether the advice in the developer blog post, which names no version, applies unchanged to version 6.3.
- What the last third of the best-practices page says in its own words.

## Sources

The vendor's best-practices page for its coding agent, developer blog post, prompt engineering guide, guide to the model and model page [S18, S19, S20, S21, S22].
