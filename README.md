# coach-skills

Production-grade running and trail coaching skills for AI coding agents —
covering the full training lifecycle from athlete intake to race day recovery.

`coach-skills` turns any Claude agent into a scientifically-grounded coach for
road runners (5k → marathon), trail runners (short → ultra), from first-time
beginners to advanced athletes. It is modeled after
[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) — same
rigor, same anatomy, same "process, not prose" philosophy — applied to
endurance sport.

## What's inside

- **19 skills** organized by training phase (Assess → Plan → Execute → Verify
  → Recover → Race).
- **3 specialist agents**: head coach, sports physiotherapist, sports
  nutritionist.
- **7 slash commands** to trigger the right workflow on demand.
- **7 shared reference tables** — training zones, periodization models, race
  distance profiles, common injuries, fueling tables, trail gear checklist,
  athlete profile template.

## The 19 skills

### Assess
- [`athlete-profiling`](skills/athlete-profiling/SKILL.md)
- [`fitness-assessment-and-zones`](skills/fitness-assessment-and-zones/SKILL.md)
- [`goal-setting-and-race-targeting`](skills/goal-setting-and-race-targeting/SKILL.md)

### Plan
- [`periodization-and-macrocycle`](skills/periodization-and-macrocycle/SKILL.md)
- [`weekly-microcycle-design`](skills/weekly-microcycle-design/SKILL.md)
- [`workout-prescription`](skills/workout-prescription/SKILL.md)
- [`trail-specific-training`](skills/trail-specific-training/SKILL.md)
- [`strength-and-conditioning`](skills/strength-and-conditioning/SKILL.md)

### Execute
- [`running-technique-and-form`](skills/running-technique-and-form/SKILL.md)
- [`environmental-adaptation`](skills/environmental-adaptation/SKILL.md)

### Verify
- [`load-and-recovery-management`](skills/load-and-recovery-management/SKILL.md)
- [`workout-feedback-and-analysis`](skills/workout-feedback-and-analysis/SKILL.md)

### Recover
- [`injury-prevention-and-rtr`](skills/injury-prevention-and-rtr/SKILL.md)
- [`nutrition-and-hydration`](skills/nutrition-and-hydration/SKILL.md)
- [`sleep-and-lifestyle`](skills/sleep-and-lifestyle/SKILL.md)

### Race
- [`taper-and-peaking`](skills/taper-and-peaking/SKILL.md)
- [`race-day-execution`](skills/race-day-execution/SKILL.md)
- [`post-race-recovery`](skills/post-race-recovery/SKILL.md)

### Cross
- [`mental-training-and-mindset`](skills/mental-training-and-mindset/SKILL.md)
- [`using-coach-skills`](skills/using-coach-skills/SKILL.md) — meta skill, start here

## Slash commands

| Command    | Purpose                                                        |
|------------|----------------------------------------------------------------|
| `/intake`  | Onboard a new athlete, produce `ATHLETE.md`                    |
| `/plan`    | Build a dated periodized plan for a target race                |
| `/workout` | Prescribe today's session (warm-up / main / cool-down)         |
| `/debrief` | Post-workout analysis against the planned session              |
| `/check-in`| Weekly load, recovery and readiness review                     |
| `/taper`   | Produce the race-specific taper protocol                       |
| `/race`    | Race-day pacing, fueling and mental strategy                   |

## Specialist agents

- [`head-coach`](agents/head-coach.md) — orchestrates the full workflow.
- [`physiotherapist`](agents/physiotherapist.md) — pain, injuries, biomechanics, return-to-run.
- [`sports-nutritionist`](agents/sports-nutritionist.md) — periodized fueling, race-day strategy, RED-S screening.

## Install

### Claude Code

Clone into your plugins directory (or use your team's marketplace):

```bash
git clone https://github.com/thomasnavarro/coach-skills ~/.claude/plugins/coach-skills
```

Then in Claude Code, run `/intake` to get started — the meta skill
[`using-coach-skills`](skills/using-coach-skills/SKILL.md) will walk you through
the rest.

### Any other Markdown-compatible agent

Point your agent's system prompt at `CLAUDE.md` at the repo root. Skills under
`skills/*/SKILL.md` are surfaced by the `description` frontmatter — the agent
picks the right one based on the user's intent.

## Design philosophy

- **Process, not prose.** Every skill is a workflow with numbered steps,
  checkpoints and verification, not a textbook.
- **Specific, verifiable, battle-tested, minimal** — the four quality gates
  inherited from `addyosmani/agent-skills`.
- **Honesty over optimism.** Skills flag overtraining, injury risk and RED-S
  markers proactively. They refer athletes to qualified professionals when
  needed — an agent is not a substitute for a physician or physiotherapist.
- **Never invent metrics.** The coach only cites numbers the athlete provided
  or that can be derived from them.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the quality bar and the SKILL.md
anatomy. New skills must pass the four quality gates.

## License

[MIT](LICENSE).
