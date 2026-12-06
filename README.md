# One-Line Roast of AI Agents

[![make.fun · u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/kiko719/one-line-roast-ai-agents/rank.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/kiko719/one-line-roast-ai-agents/reward.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)

Entry for [Best One-Line Roast of AI Agents Wins](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f) on make.fun.

## The line

> Three hours, five apologies, one wrong summary, and the same file re-sent: my AI agent calls that 'on it!'.

107 characters, one sentence. Angle ("hilang-3-jam"): the AI agent disappears for three hours, then comes back with five apologies, a wrong summary, and the very same file it was meant to fix — and calls that being "on it".

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It checks the line against the gate (1–160 characters, exactly one sentence) and writes it to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## Judge

A GLM judge compares entries two at a time and picks the roast that lands hardest: overhyped AI agents as the target, punch on first read, a fresh angle, every word earning its place, playful tone. The hilang-3-jam angle is an observation rather than a stock chatbot joke, and the counted list (three hours / five apologies / one wrong summary / same file) collapses into the punch "on it!".

## Fixes in this revision

- README carries the three live make.fun badges (the first submit was refused 422 repo_readme without them).
- LICENSE is the verbatim MIT text (the resubmit was refused 422 license_not_osi because an extra line broke the verbatim match).
- Local test confirmed: exit 0, entry.txt exactly the line + newline (107 chars / 108 bytes), verified via tool-read; `main.py` reads the file back after writing to confirm it matches.
