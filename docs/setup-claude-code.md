# Setup — Claude Code

## Install as a plugin

```bash
git clone https://github.com/thomasnavarro/coach-skills ~/.claude/plugins/coach-skills
```

Claude Code picks up the `.claude-plugin/plugin.json` automatically and wires
the slash commands under `.claude/commands/`.

## First session

1. Start a Claude Code session in any working directory (you can create
   `~/coaching` and work from there).
2. Run `/intake`. The agent walks you through the intake questionnaire and
   writes `ATHLETE.md` — this is your persistent athlete profile.
3. Run `/plan` and describe your target race. The agent produces a dated
   periodized plan.
4. Each training day, run `/workout` to get today's session, then `/debrief`
   after you finish.
5. Weekly, run `/check-in` to review load, recovery, and adjust the plan.

## File layout produced by the plugin

```
<working-dir>/
├── ATHLETE.md                   # your persistent profile (update via /intake)
├── plans/
│   └── <goal-race>-YYYY-MM-DD.md  # dated periodized plans
└── debriefs/
    └── YYYY-MM-DD.md            # post-workout analyses
```

Nothing is sent to third-party services in v1 — everything stays in your
working directory.

## Updating the plugin

```bash
cd ~/.claude/plugins/coach-skills && git pull
```

## Uninstall

```bash
rm -rf ~/.claude/plugins/coach-skills
```
