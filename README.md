# Demand Before Dashboard

[![skills.sh](https://skills.sh/b/thhdaniel/demand-before-dashboard)](https://skills.sh/thhdaniel/demand-before-dashboard)

An agent skill that asks what decision a dashboard serves before anyone builds it.

A report is not value. Value is a **decision that changes work**. If nobody will do something different when the number moves, the report is inventory: built, refreshed every day, and never used. AI makes reports cheap to produce, which makes this worse, not better.

## The four questions

1. **Decision.** What will someone do differently when this number moves? "Visibility" is not a decision.
2. **Owner.** A named person or role. Not "leadership."
3. **Cadence.** When does that decision happen? If there is no moment in the work, the report has nowhere to live.
4. **Failure mode.** What goes wrong if we don't build it? If the answer is "nothing," that is the answer.

Then a verdict:

- **Proceed:** the agent fills a one-page Demand A3 (decision, owner, action when the number is bad, key measure) and helps write the request.
- **Stop:** the agent names the waste (information **overproduction**) and offers one **Kaizen** alternative, such as an alert that fires only when the number crosses a threshold, or reusing a report that already exists.

It draws on Drucker ("nothing is so useless as doing efficiently what should not be done at all"), Lean, and Six Sigma's **Define before Measure**.

## Install

```bash
npx skills add thhdaniel/demand-before-dashboard
```

Works with Claude Code, Cursor, Codex, GitHub Copilot, Gemini CLI, and other agents that read `SKILL.md`. The skill is at `skills/demand-before-dashboard/SKILL.md` if you want to copy it by hand.

## License

MIT
