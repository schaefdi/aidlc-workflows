# Evaluation: (model) in (repository)

- Date: (the day the decision was made, as YYYY-MM-DD)
- Model id: (the exact identifier that was evaluated)
- Compared with: (the exact identifier of the model in use before)
- Run by: (the person or the agent that ran the evaluation)
- Budget approved: (the amount the owner approved, and when)
- Decision: (adopt, hold, reject or roll back)
- Protocol version: (the version in MANIFEST.json)

## Why this evaluation

What prompted it: a new model, a new version, a change of price or a problem with the model in use.

## Breaking-change check

One line for each item under "What breaks at the switch", "Safeguards, refusals and fallback" and "Data handling" in the model's profile. Give the file and line that is affected, or "does not apply" with the reason. Say what the owner decided about how data is kept.

## Tasks

The three to ten tasks that were used. For each one: where it comes from in this repository's history, and the check that decides whether it passed.

## Runs

The order of the runs. The first run changes the model identifier and nothing else. Give the effort levels, the number of repeated runs at each level, and the commands that were used.

## Results

For each effort level: the share of tasks passed, the cost per finished task, the time, the tokens, the spread between repeated runs, the kinds of error with missed defects and false alarms counted separately, and the time a person spent on rework. Say where the raw output is kept.

## Instruction changes

Each instruction file with its size before and after. Each removal with the result of the rerun. Each line that was added, the behaviour that was seen, and the task it was seen on.

## Decision and reasons

The decision, the effort level that was chosen, and the reasons. Say what the numbers do not show.

## Way back

The model identifier that stays configured as the fallback, where it is configured, and what would trigger a return to it.
