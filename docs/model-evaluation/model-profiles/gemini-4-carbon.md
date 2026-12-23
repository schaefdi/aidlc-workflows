# Model profile: Gemini 4 Carbon

- Vendor: Google
- Model id: `gemini-4-carbon`
- Released: not stated in the sources read
- Profile checked: 2026-12-23
- Evidence: the vendor's developer guide to the model, its general prompting pages and the documentation of its command-line agent
- Terms: google, deepmind, gemini, carbon, neon, argon, hydrogen, helium

## Status of this profile

Written from the vendor's own pages only [S23, S24, S25, S26, S27]. The developer guide to the model was read in full [S23]. No prompting guide for this model was found. The general prompting page was written for the previous generation and mentions the current one only in passing [S24], so its advice is marked below as not confirmed for this model. Write-ups by other people were found and were not used. The pages were read through a fetch tool that returns extracted text. No evaluation has been run on the owner's repositories yet.

## When to choose it

- The vendor describes it as its frontier model for deep work on complex tasks in coding, finance, law, cybersecurity and science [S23].
- It is available to verified enterprise customers in selected regions [S23].
- A second identifier, `gemini-4-carbon-cyber-permissive`, is for projects approved through a programme of the vendor [S23].
- The guide does not compare the model with the other models of the same generation, and it shows no prices [S23].

## Effort and thinking control

- The parameter is `thinking_level`. The levels are `low`, `medium` and `high`, written in capitals on the older interface [S23].
- The default is `medium`. It is `high` on the cyber-permissive variant [S23].
- A thinking budget and the level `minimal` are rejected with HTTP 400 [S23].
- The vendor advises `high` for software engineering across files, formal proofs, architecture and finding vulnerabilities, `medium` for general coding, tool use and questions about documents, and `low` for classification, summaries and extraction [S23].
- Keep the level unchanged across the segments of one long response [S23].

## Getting the most out of it

1. Put content that does not change at the start of the prompt. Shared prefixes of 4,096 tokens or more are cached without any setting [S23].
2. Ask for structured output through the response format or the response schema, not through sampling settings [S23].
3. Do not ask for visible step-by-step reasoning. The models of this and the previous generation think internally. For heavy reasoning the vendor suggests asking the model to think very hard, at the cost of thinking tokens [S24].
4. Not confirmed for this model: be precise and direct, use one kind of delimiter throughout, and with a long context give the context first and the instruction at the very end [S24].
5. Not confirmed for this model: the vendor's sample instruction for agents asks for a plan before any action, treats reads as low risk and writes as high risk, retries on transient errors, and changes strategy on other errors [S24].
6. Use objective limits, such as a number of sentences, and avoid emotional appeals and threats in prompts [S27].

## What to remove or change in older prompts

- Remove `temperature`, `top_p` and `top_k`. They are ignored [S23].
- Remove `frequency_penalty`, `presence_penalty` and a candidate count above one. They are rejected with HTTP 400 [S23].
- Remove explicit references to cached content. Explicit context caching is not supported [S23].
- Remove prefilled model turns. They are not supported, and a history cannot end with a model turn [S23].
- Replace a thinking budget with `thinking_level` [S23].
- In a loop of your own, do not append partial output and ask the model to continue. Use the continuation token [S23].
- A request for a fixed length is not followed [S23].

## Agentic behaviour to expect

- The developer guide has no advice on planning, persistence or self-checking for this model [S23].
- Each function result must match the identifier, the name and the order of the call before it. The guide prefers tool calls in sequence within loops of several steps [S23].
- The guide advises against unstructured text before tool calls and suggests a dedicated function for logging state [S23].
- Built-in tools are web search, code execution and reading a URL. Search is billed per query [S23].
- The vendor's command-line agent shows a banner that it has not been optimised for another model of this generation and points to a newer tool, so its support for this model is not confirmed [S25].

## What breaks at the switch

1. Input and output share one limit of 1,048,576 tokens. Output includes thinking, function calls and the final answer [S23].
2. The default output budget is 65,536 tokens. One segment is capped at 65,536 tokens when streaming and 32,768 when not. Longer output continues through a continuation token, which recent releases of the vendor's libraries handle. Older releases and the compatibility layer for another vendor's interface cannot retrieve long completions [S23].
3. Changing the model, the system instruction or the function declarations on a continuation segment is rejected with HTTP 400 [S23].
4. Without server-side storage, the full list of returned steps has to be sent back, including the thought steps that carry a signature [S23].
5. Starting a new turn from a segment that needs continuation, or continuing a finished interaction, is rejected with HTTP 400 [S23].
6. The vendor's migration list from the previous generation is: change the identifier, upgrade the library, plan for the shared limit, replace thinking budgets, remove explicit caching, and remove the ignored and rejected parameters and prefilled turns [S23].

## Safeguards, refusals and fallback

The developer guide has no section on refusals. It links to the vendor's page on abuse monitoring for its frontier models, which was not read [S23]. How a refused request shows up, and whether it can fall back to another model, is not stated in the sources read.

## Data handling

- On the newer interface with storage turned on, data is kept on the server for seven days by default. With storage turned off nothing is stored. Background mode needs storage turned on [S23].
- Zero data retention applies to the older interface and to the newer one when it is used without storage [S23].
- Every token the model processes is billed, including thinking tokens. A finished segment is billed even when a later one fails [S23].
- Which storage setting to use is the owner's decision, and it is made before the switch.

## Verification notes

- The vendor's pages for this model say nothing about how it checks its own work, so the rules of this protocol apply without a model-specific addition.
- The general prompting page includes a validation step in its sample template, in which the model reviews its output against the task [S24].
- For the vendor's command-line agent: keep the instruction file focused, say what not to do, review it often, and use the command that shows what the model receives at the start of a session [S25].
- For extensions of that agent: grant only the permissions that are needed, exclude dangerous commands in the manifest, and test the tool logic with unit tests [S26].

## Open questions

- The release date, the prices and how the model relates to the other models of its generation.
- Whether a prompting guide for this model exists.
- How refusals work, and what the abuse monitoring page requires.
- Whether the vendor's command-line agent supports this model.

## Sources

The vendor's developer guide to the model, its two general prompting pages, and the documentation of its command-line agent [S23, S24, S25, S26, S27].
