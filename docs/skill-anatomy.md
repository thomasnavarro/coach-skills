# Skill Anatomy

Every skill in `coach-skills` follows this exact anatomy. The structure is
copied from `addyosmani/agent-skills` and adapted to the endurance-coaching
domain.

## File location

```
skills/<kebab-case-name>/SKILL.md
```

The directory name must match the `name` field in frontmatter.

## Frontmatter

```yaml
---
name: kebab-case-name
description: Use when [trigger]. Applies to [audience]. Skip when [negative trigger].
---
```

- `name` — lowercase, hyphenated, matches the directory.
- `description` — ≤ 1024 characters, **must** start with "Use when" so the
  agent can discover the skill by intent. Include positive triggers, the
  audience it applies to, and negative triggers.

## Required sections

In this order, using `##` headings:

### 1. Overview

One paragraph. The core principle and why the skill exists. No history
lesson, no textbook.

### 2. When to Use

- **Positive triggers** — bullets.
- **Skip when** — bullets (things the skill explicitly does not cover).
- **Audience scaling** — short guidance for beginner / intermediate /
  advanced and road / trail.

### 3. Process

Numbered steps. Each step:

- Is executable — "compute X from Y" not "consider X".
- Has a checkpoint — how to know the step is done.
- Cites the reference table when one exists, via relative link.

### 4. Techniques & Patterns

Domain-specific protocols as tables. Examples:

- Pace-zone conversion tables.
- ACWR threshold table.
- Taper volume-reduction curve.
- Gel / sodium dosing by duration.

### 5. Common Rationalizations

A two-column table. At least three rows. Left column = the excuse the
athlete or the agent might use to skip the step; right column = the
fact-based rebuttal.

| Excuse | Rebuttal |
|---|---|
| "One skipped strength day won't matter" | Strength training reduces running injury risk ~50% ([Lauersen 2014](https://bjsm.bmj.com/content/48/11/871)); skipping it is not free. |

### 6. Red Flags

Observable signals, not vague feelings. Each bullet must be measurable:

- Resting HR up > 7 bpm vs 7-day average.
- Morning HRV below the 30-day rolling baseline for ≥ 3 consecutive days.
- Pain > 3/10 during or after the run.

### 7. Verification

The exit checklist. Specific and measurable:

- Zones written to `ATHLETE.md` and consistent across skills.
- Weekly volume within ± 10% of planned.
- ACWR in [0.8, 1.3].
- Taper volume curve matches the prescribed reduction.

## Supporting files

Extract to `references/*.md` when your content exceeds ~100 lines. Skills
link to references via relative paths (`../../references/training-zones.md`)
so updates stay in a single location.

## Length target

Under ~250 lines for the skill body. Longer skills are a smell — split or
move reference material out.

## Writing style

- Direct, practical. Second person ("compute", "prescribe", "check").
- Numbers over adjectives ("reduce volume 20%", not "reduce volume
  significantly").
- Cite established sources when asserting protocols (Daniels, Pfitzinger,
  Seiler, Burke). Do not invent studies.
- SI units by default (km, kg, °C).
