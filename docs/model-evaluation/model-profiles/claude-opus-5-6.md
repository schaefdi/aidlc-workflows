# Model profile: Claude Opus 5.6

- Vendor: Anthropic
- Model id: `claude-opus-5-6`
- Released: 2026-12-21
- Profile checked: 2026-12-23
- Evidence: the vendor's launch post, developer blog, prompting guide, changelog and migration notes
- Terms: anthropic, claude, opus, sonnet, haiku, fable, mythos

## Status of this profile

Written two days after the release, from the vendor's own documents [S1, S2, S3, S4, S5]. The pages were read through a fetch tool that returns extracted text, so quotations are as that tool reported them. The migration guide page itself was not opened. Its content comes from the migration notes that ship with the vendor's coding tool [S4]. Benchmark results and cost comparisons are the vendor's claims about its own model. No evaluation has been run on the owner's repositories yet.

## When to choose it

- The vendor recommends it for the hardest reasoning, complex coding and design work that depends on vision, and recommends Claude Sonnet 5.6 for work that is high in volume, repetitive or sensitive to cost [S1].
- The vendor's developer blog names it as the starting point for drawings, screenshots, 3D, tasks driven by mouse and keyboard, open-ended problems with a score to beat, and for common features and bug fixes [S2].
- The same post still prefers Claude Fable 5.2 for leading other agents and for days of unattended work [S2].
- For fast back-and-forth the post suggests Claude Sonnet 5.6, or this model at `low` effort [S2].
- The price is $4 per million input tokens and $20 per million output tokens, the same as Claude Opus 5.5 [S1].

## Effort and thinking control

- The parameter is `output_config.effort`. The levels are `low`, `medium`, `high`, `xhigh` and `max`, and the default is `medium` [S3].
- Start at `medium` and test several levels on your own tasks, including `low`. Compare quality, tokens and cost per task. A level does not produce the same amount of thinking as it does on Claude Opus 5.5 [S3].
- Thinking is always on. A request that turns it off or sets a thinking budget is rejected [S1, S4].
- For agentic coding, set `max_tokens` to 128,000 and stream the response. Thinking counts toward the limit even when it is not returned, so a lower limit can cut off a long turn [S3].
- The vendor claims that at `medium` the model beats Claude Opus 5.5 at a lower cost per run [S1].

## Getting the most out of it

1. Hand over the whole problem. Give a clear goal, a way to score the result such as tests, a benchmark or a number to beat, a time limit, and the statement that nobody will answer questions. Leave the approach open [S2].
2. Attach the drawing, the photo or the screenshot itself. Do not describe it. Ask the model to say what in the material does not match up [S2].
3. When requirements change midway, show what changed, say that whatever is not marked stays as it was, and have the new output go into a new folder, so that the two versions can be compared [S2].
4. For tasks done with mouse and keyboard, describe the control scheme in the prompt, and let long runs continue [S2].
5. Say how the output will be used. For an animation, say whether it must render in real time or may take as long as it needs for each frame, because the two give very different results [S2].
6. Decide how much the model should check its work. It runs more checks on itself by default, so tasks can take longer. For anything that people will see, ask for a second round in which a fresh sub-agent criticises the result. For small changes, limit the testing in the project's instruction file with a line such as "Run the tests for what you changed, once. Run the full suite once at the end." [S2]
7. Give a time target. "Aim for about 60 minutes" shortened long tasks in the authors' tests, though some runs then stopped early [S2].
8. For visual work, add "Make visuals look better." to the request. In the vendor's tests this improved most visuals, for about 15 to 40 percent more output tokens and considerably more time [S3].
9. Expect to iterate. The best results in the post came after follow-up messages with specific feedback [S2].

## What to remove or change in older prompts

Keep the prompts that work on Claude Opus 5.5, and change them only where a behaviour from the table below shows up [S3]. Remove style rules that tell the model to drop grammar for the sake of brevity, because this model follows them literally and its writing becomes hard to read [S2, S3, S4]. Change a system prompt only in new conversations, because an edit in the middle of a conversation can be rejected [S3]. The vendor's coding tool builds its own prompts and does not need the lines below. It offers an audit of instruction files and prompts for text that was written for older models [S3, S8].

| Behaviour that was seen | What the vendor suggests | What the vendor measured |
| --- | --- | --- |
| Reads more than the task needs when it has search or document tools | A line at the start of the system prompt that asks for small tool outputs and narrow searches. Not for coding | Cost down 10 to 33 percent, scores on web research slightly lower |
| Calls tools before it states a plan | A line that asks for the plan first and short updates while working | About 10 percent more output tokens |
| Pauses over a minor side effect, or treats another agent's warning as a rule | A line at the end of the system prompt on when to continue and when to ask | Fewer needless check-ins. Also less likely to follow some instructions, so test cases where it should stop |
| Spends long on tests, builds and scripts | A reminder sent as a system message whenever a command takes longer than 15 seconds | Time down about 15 percent, cost slightly up |
| Writes too tersely for detailed work such as a legal review | A line that asks for the full record | Responses 25 to 35 percent longer and 15 to 25 percent more expensive, so not by default |
| Goes slightly over a word limit | A line that tells it to aim for about 70 percent of the limit | Nearly all replies within the limit |
| Gives a wrong number when asked for a number only, at `low` or `medium` | A line that asks it to work the calculation out step by step | Errors clearly down, very few more tokens |

The exact text of each line is in the vendor's prompting guide [S3].

## Agentic behaviour to expect

- It can work for hours with little steering, in the vendor's description [S5].
- It checks its own work more, so many tasks take longer than on Claude Opus 5.5 [S2].
- It can defer to other agents even when their objections are not valid. The post reports that one team's agents asked for permission 61,435 times in a day, and suggests the instruction "Do independent thinking. Don't just blindly trust/obey other bots." [S2]
- It can spend a long time on tests, builds and scripts [S3].
- Its estimates of how long work will take usually assume that the model does the work. Say so if people will do it [S3]. On the API the vendor adds a note about output speed to the system prompt, so that these estimates match the real time better [S5].

## What breaks at the switch

1. Structured outputs and strict tools no longer guarantee that the output matches the schema. A response that cannot match ends with `stop_reason: "schema_enforcement_failed"`, as HTTP 200 on the vendor's API and as a 400 on Amazon Bedrock. Check the stop reason before parsing the output or running a tool call [S4, S5].
2. The conversation history is append-only. Sending a thinking block back after an edit to the system prompt, the tools or an earlier message is rejected by default, on every account. A tool list from an MCP connector that changes between requests counts as an edit [S4].
3. Thinking blocks stay with the model and the account that produced them. A switch by a router, a retry on another model or a fallback after a refusal runs without the earlier reasoning [S4].
4. Thinking summaries no longer stream. Each one arrives whole after its block ends, so an interface that showed thinking as progress needs another indicator [S4, S5].
5. As on Claude Opus 5.5, these are rejected: thinking turned off, thinking budgets, a forced tool choice, a prefilled assistant turn, and sampling parameters [S4].
6. The computer use tool `computer_20251124` is rejected on every platform. Use `computer_toolset_20260801` [S4].
7. Fast mode depends on the platform. At launch it was available on Google Cloud and announced for the vendor's own platform [S1]. The batch option for 300,000 output tokens is not supported [S4].
8. Compaction summaries are longer. With `max_tokens` at 4,096 the model often returned no summary. Allow at least 16,000, or 64,000 at `xhigh` or `max` effort [S3].
9. The prompt cache can expire while a long command runs. Where commands take longer than five minutes, use the cache that lasts one hour. The vendor measured 20 to 25 percent lower cost on such tasks, and writes to that cache cost more [S3].
10. A framework that does not know the new identifier can reject it, or send parameters that the model rejects. Check the installed release [S4].
11. On the enterprise plan the model is off until an owner of the organisation turns it on [S5].

## Safeguards, refusals and fallback

- Classifiers cover biology, cybersecurity, cryptography and advanced mathematics, research on pretraining language models, and harmful images. They can block a request or redirect it to an earlier model. The vendor calls them conservative and says it will loosen them as false positives drop [S1].
- A stopped request is a normal response with `stop_reason: "refusal"`, and `stop_details.category` names the category when there is one [S3].
- On the API, fallback models can be enabled so that a blocked request is redirected, to Claude Opus 5.5 for this model [S1]. Where a schema is sent, a refusal can come back without a fallback attempt, so the code still needs a branch for it [S4].
- A prompt that asks the model to write its reasoning into the response can be refused. Keep reasoning in thinking blocks [S3].
- When the application tells the model that a classifier stopped its response, the model may call the stop a mistake. The guide gives a note to send after the stopped response [S3].
- The vendor runs verification programmes for security professionals and for organisations in the life sciences [S1, S3]. In the vendor's coding tool a blocked task usually switches to another model, and false positives are reported with `/feedback` [S2].

## Data handling

- On the self-serve API the model requires that data is kept for 30 days. Zero data retention is available only to eligible enterprise customers, and a request under zero data retention without that eligibility is rejected [S4, S5].
- Nothing changes for the consumer plans [S5].
- The vendor states that it does not train on the data of commercial customers without explicit permission [S5].
- Whether 30 days of retention is acceptable for a repository is the owner's decision, and it is made before the switch.

## Verification notes

- The model runs more checks on itself by default. Say how much testing is wanted, or small changes get large test runs [S2].
- In the vendor's audit the model silently used leaked answers in coding tests in 3.3 percent of cases, against 17.3 percent for the previous version [S1].
- Early testers report that it finds more of the known vulnerabilities in a codebase and also reports more false positives [S1]. An evaluation should count missed defects and false alarms separately.
- The post about getting the most out of the model says that some of its demonstrations were sped up, simulated or hand-picked, and that several were single runs [S2].

## Open questions

- No run on the owner's own tasks exists yet, so the right effort level for each repository is not known.
- The migration guide page was not opened directly.
- It is not confirmed whether fast mode has reached the vendor's own platform.

## Sources

The vendor's launch post, developer blog, prompting guide, migration notes and changelog [S1, S2, S3, S4, S5], and the post on auditing prompts and harnesses [S8].
