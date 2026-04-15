# Contributing to coach-skills

Thanks for contributing. `coach-skills` is modeled after
[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) — we keep
the same quality bar and the same SKILL.md anatomy, applied to endurance sport.

## The four quality gates

Every skill, every edit must pass all four:

1. **Specific** — actionable steps and numbers, not vague advice. "Reduce
   weekly volume 20%" not "take it easy this week".
2. **Verifiable** — measurable exit criteria. The skill tells the agent how
   to know it succeeded.
3. **Battle-tested** — grounded in established sports-science practice
   (Jack Daniels, Pfitzinger, Seiler's polarized model, Skiba's ACWR,
   Burke's fueling guidelines, etc.), not hot takes.
4. **Minimal** — only essential guidance. Reference material >100 lines
   lives in `references/` and gets linked, not inlined.

## Adding a new skill

1. Create a directory under `skills/` in lowercase `kebab-case`.
2. Add a `SKILL.md` following the anatomy below.
3. If you need shared reference material, put it in `references/` and link
   via a relative path.
4. Update the skills index in [`README.md`](README.md).
5. If the skill is triggered by a new user intent, update the routing table
   in [`CLAUDE.md`](CLAUDE.md).

### SKILL.md anatomy (enforced)

Frontmatter — `name` matches the directory, `description` starts with "Use when":

```yaml
---
name: load-and-recovery-management
description: Use when planning or adjusting training load, reviewing weekly volume, or checking whether the athlete is fit to absorb the next session. Applies to all runners. Skip when the athlete reports acute injury — delegate to physiotherapist.
---
```

Required sections, in order:

1. **Overview** — one paragraph, why this skill exists.
2. **When to Use** — positive triggers, negative triggers, audience scaling
   (beginner / intermediate / advanced, road / trail).
3. **Process** — numbered executable steps with checkpoints.
4. **Techniques & Patterns** — protocols as tables (ACWR thresholds, pace
   conversion, taper volume reduction curves).
5. **Common Rationalizations** — 2-column table (excuse → rebuttal) with at
   least 3 rows.
6. **Red Flags** — observable signals that something is wrong.
7. **Verification** — measurable exit criteria (what "done" looks like).

Length target: under ~250 lines. If you need more, split into a skill + a
`references/*.md` file.

## Adding a specialist agent

Agents live in `agents/*.md`. Each has frontmatter (`name`, `description`,
optional `tools`), a persona definition, a process, and an output format.
See `agents/head-coach.md` for the template.

## Adding a slash command

Slash commands live in `.claude/commands/*.md` and are short — they set the
user intent and hand off to the appropriate skill(s). See
`.claude/commands/plan.md` for the template.

## Constraints

- Do not repeat content across skills. Cross-link via relative paths.
- Do not write generic best-practice prose. Every paragraph should be
  executable by the agent.
- Do not invent metrics, studies, or numbers. When citing research-backed
  protocols, prefer well-established ones.
- Honesty over optimism — encourage red flag escalation, not reassurance.

## Commit style

Atomic commits, imperative mood: `Add taper-and-peaking skill`,
`Fix broken relative link in periodization reference`.

## License

All contributions are licensed under [MIT](LICENSE).
