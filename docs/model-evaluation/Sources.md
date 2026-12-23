# Sources

Every claim in this folder that rests on something published carries a number in square brackets. This file says what each number stands for, who published it, and how it was read. It is one of the two places in the folder where a vendor or a model may be named. The other is the folder of model profiles.

All sources were read between 2026-12-21 and 2026-12-23.

## How to read the entries

- "Read in full" means the text of the page or the file itself was read.
- "Read as extracted text" means the page went through a fetch tool that returns a condensed version of it, so wording may differ from the page, and quotations are as that tool reported them.
- "Read through a secondary source" means the original was not opened. Figures and quotations from such an entry are reported, and not verified.
- Addresses are written as plain text and not as links. This file is copied unchanged into many repositories, and their link checkers should not depend on outside sites.

## Anthropic

- **S1** "Introducing Claude Opus 5.6 and Claude Sonnet 5.6", launch post, 2026-12-21. `https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6`. Read as extracted text. Benchmark results and cost comparisons in it are the vendor's claims about its own models.
- **S2** "Getting the most out of Opus 5.6", Addy Osmani, developer blog, 2026-12-21. `https://claude.dev/blog/getting-the-most-out-of-opus-5-6/`. Read as extracted text. The post says that some of its demonstrations were sped up, simulated or hand-picked, and that several were single runs.
- **S3** "Prompting Claude Opus 5.6", prompting guide in the developer documentation. `https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6`. Read as extracted text of the whole page.
- **S4** Migration notes for Claude Opus 5.6. Read in full from the model migration reference that ships with the vendor's coding tool, section "Migrating to Claude Opus 5.6". The public page with the same subject, `https://platform.claude.com/docs/en/models/opus-5-6/migration-guide`, was not opened.
- **S5** Changelog entries of 2026-12-21: the two models, structured outputs, thinking summaries, data retention and time estimates. `https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6`, `https://claude.com/changelog/structured-outputs-v2`, `https://claude.com/changelog/thinking-summaries-no-longer-stream`, `https://claude.com/changelog/claude-opus-5-6-data-retention`, `https://claude.com/changelog/better-time-estimates`. Read as extracted text.
- **S6** "How to evaluate new models: four best practices from six teams", Sara Mote, 2026-12-17. `https://claude.com/resources/articles/how-teams-evaluate-new-models`. Read as extracted text.
- **S7** "Rethinking Claude Code best practices", Lydia Hallie, developer blog, 2026-12-16. `https://claude.dev/blog/rethinking-claude-code-best-practices/`. Read as extracted text. The study of permission prompts it reports had 1,053 testers.
- **S8** "Unhobbling agent harnesses", Lance Martin, developer blog, 2026-12-08. `https://claude.dev/blog/unhobbling-agent-harnesses/`. Read as extracted text. Its cost figures come from the author's own small benchmark with anti-patterns that were planted on purpose, and the author calls them illustrative.
- **S9** "How the Claude Code team thinks about verification", Addy Osmani, developer blog, 2026-11-16. `https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/`. Read as extracted text.
- **S10** "Which Claude model should you build with?", Addy Osmani, developer blog, 2026-11-09. `https://claude.dev/blog/which-claude-model-should-you-build-with/`. Read as extracted text. Written for the model family before the current one.

## Lauren Tan

Lauren Tan (`@poteto` on X) is the author of pstack, a set of skills and a guide for working with coding agents, published under the MIT licence in the plugin repository of Cursor. The owner asked for this work by name.

- **S11** pstack guide, chapter 6, "Verify and ship". `https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md`. Read in full.
- **S12** pstack guide, chapter 7, on unattended runs. `https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md`. Read in full.
- **S13** pstack guide, chapter 8, the principles. `https://github.com/cursor/plugins/blob/main/pstack/docs/guide/08-principles.md`. Read in full.
- **S14** "All Code Is Slop (Except Mine)", talk at the AI Engineer conference, 2026-11-14. Recording: `https://www.youtube.com/watch?v=O_zcc6Xl12g`. Read through a secondary source, the write-up of the talk in S17. The recording was not watched. The figures taken from it are reported and not verified: about 3,000 changes shipped by the speaker in a month, about 11,000 by the team, a revert rate of about half a percent, and about 70 percent of a colleague's daily tokens spent on verification.
- **S15** Two posts on X of 2026-12-03, on unstructured text as a liability and on a four-step audit of instruction text. `https://x.com/poteto/status/2128593148456898836` and `https://x.com/poteto/status/2128595523787431957`. Read through a secondary source, S17. The posts were not opened.
- **S16** Post on X of 2026-10-16 on the ordering of deterministic checks before prose. `https://x.com/poteto/status/2111133080526495985`. Read through a secondary source, S17. The post was not opened.
- **S17** An unofficial compilation of the author's posts, talks and prompts. `https://poteto.fyi/en/`, with the write-up of the talk at `https://poteto.fyi/en/interviews/all-code-is-slop-except-mine-lauren-tan-spacexsi/` and the collected prompts at `https://poteto.fyi/en/prompts`. Read as extracted text. The site describes itself as an "Unofficial community compilation, not affiliated with SpaceXSI, Cursor, or Lauren Tan." It is the route by which S14, S15 and S16 were read.

Nothing in the material read says how the author handles the arrival of a new model, or claims that the approach is independent of the model. That conclusion is drawn in this folder, from the fact that checks do not depend on which model wrote the code.

## OpenAI

- **S18** "Best practices" for the Codex coding agent. `https://developers.openai.com/codex/learn/best-practices`. Read as extracted text. The last third of the page came as a summary by the fetch tool.
- **S19** "Rethinking skills and prompts for GPT-6 Astra", developer blog. `https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra`. Read as extracted text. The post names no version number.
- **S20** Prompt engineering guide in the API documentation. `https://developers.openai.com/api/docs/guides/prompt-engineering`. Read as extracted text.
- **S21** Guide to the latest model, GPT-6.3 Astra, in the API documentation. `https://developers.openai.com/api/docs/guides/latest-model.md`. Read as extracted text.
- **S22** Model page for GPT-6.3 Astra. `https://developers.openai.com/api/docs/models/gpt-6.3-astra`. Read as extracted text.

## Google

- **S23** "Developer's guide to Gemini Carbon". `https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-carbon`. Read as extracted text of the whole page.
- **S24** "Prompting strategies". `https://aistudio.google.com/docs/prompting-strategies`. Read as extracted text. Written mainly for the generation of models before the current one.
- **S25** Memory management tutorial of the Gemini command-line agent. `https://geminicli.com/docs/cli/tutorials/memory-management/`. Read as extracted text.
- **S26** Extension best practices of the Gemini command-line agent. `https://github.com/google-gemini/gemini-cli/blob/main/docs/extensions/best-practices.md`. Read as extracted text of the whole page.
- **S27** "Prompt design strategies" in the cloud documentation. `https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies`. Read as extracted text of the whole page. It names no model of the current generation.

## What was looked for and not found

- A prompting guide from Google that is specific to Gemini 4 Carbon.
- A statement from OpenAI on how GPT-6.3 Astra reports a refused request, and on how long requests to it are kept.
- A release date for GPT-6.3 Astra and for Gemini 4 Carbon.
- Write-ups about the three models by other people were found. They disagree with each other on names and details, so none of them is used here.
