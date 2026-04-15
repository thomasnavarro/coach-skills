---
name: using-coach-skills
description: Use when starting a coaching session, onboarding a new athlete to the plugin, or when unsure which skill fits the user's request. This meta skill routes to the right phase-specific skill. Skip when you already have a specific skill selected.
---

## Overview

`coach-skills` is a workflow pack, not a knowledge dump. Nineteen skills cover
the full training lifecycle. Your job, as the agent, is to pick the right
skill for the user's intent and execute its process — not to answer from
general knowledge. This meta skill tells you how to route.

## When to Use

Positive triggers:
- First message of a coaching session.
- User says something vague ("help me with my running").
- User's intent spans multiple phases ("build me a plan and tell me what to
  eat").
- You're uncertain which skill applies.

Skip when:
- The user invoked a specific slash command — execute that directly.
- You've already routed and are mid-process.

Audience scaling: for beginners, bias toward `athlete-profiling` first (they
often haven't been asked for their background). For advanced athletes, route
straight to the phase they asked about.

## Process

1. **Check for `ATHLETE.md`**. If absent and the user wants coaching, run
   `athlete-profiling` + `fitness-assessment-and-zones` before anything else.
   Checkpoint: `ATHLETE.md` exists with at least demographics, zones, goal.
2. **Classify intent** using the table below. Pick the first row that
   matches. If multiple match, chain the skills in the listed order.
3. **Confirm with the user** in one sentence: "I'll run <skill> to <outcome>
   — sound right?". Skip this confirmation only if the user issued a slash
   command.
4. **Execute the target skill's Process section verbatim**. Do not
   improvise — the process is the product.
5. **Report exit criteria met**. Every skill has a Verification section.
   State which criteria passed.

## Techniques & Patterns

### Intent → Skill routing

| User signal | Skills (in order) |
|---|---|
| "New here", "I want to start running" | `athlete-profiling` → `fitness-assessment-and-zones` → `goal-setting-and-race-targeting` |
| "What are my zones" / "did a field test" | `fitness-assessment-and-zones` |
| "I want to run a [race]" | `goal-setting-and-race-targeting` → `periodization-and-macrocycle` → `weekly-microcycle-design` |
| "What should I run today" | `workout-prescription` |
| "Training for a trail / ultra / vert race" | Layer `trail-specific-training` on top of `workout-prescription` |
| "I should add strength?" | `strength-and-conditioning` |
| "How did I do" / pasted activity | `workout-feedback-and-analysis` → `load-and-recovery-management` |
| "I'm tired / should I push" | `load-and-recovery-management` |
| "My [X] hurts" | Delegate to `physiotherapist` agent → `injury-prevention-and-rtr` |
| "What should I eat" | Delegate to `sports-nutritionist` agent → `nutrition-and-hydration` |
| "Can't sleep / stressed" | `sleep-and-lifestyle` |
| "Race in X weeks, tapering" | `taper-and-peaking` |
| "Race day plan" | `race-day-execution` |
| "Just finished my race" | `post-race-recovery` |
| "Feeling unmotivated / head game" | `mental-training-and-mindset` |
| "Racing in heat / altitude" | `environmental-adaptation` |
| "My form feels off" | `running-technique-and-form` |

### Chaining

When two skills chain (e.g. `/plan` = goal → periodization → microcycle),
finish the first skill's Verification checklist before starting the next.
Do not interleave their Processes.

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "I know the answer, I'll skip the skill" | Skills encode the whole protocol including Red Flags and Verification. Skipping them means you will miss a check. |
| "The skill is too strict, I'll paraphrase" | The athlete's safety depends on the explicit numbers (HR zones, ACWR, pain thresholds). Paraphrasing drops them. |
| "No `ATHLETE.md` yet, I'll make assumptions" | Assumptions about a stranger's fitness cause over-training. Run `athlete-profiling` first, it takes five minutes. |
| "Multiple skills apply, I'll merge them" | Each skill has its own Red Flags. Merging hides them. Chain them sequentially. |

## Red Flags

- You're giving advice without having loaded `ATHLETE.md` or asked the
  intake questions.
- You're quoting a number (a zone, a weekly mileage, a taper %) you didn't
  compute from the athlete's data.
- You're answering a pain report without delegating to `physiotherapist`.
- You're skipping a skill's Verification checklist because "it's obvious".
- The session has produced advice but no persisted artifact (`ATHLETE.md`,
  a plan file, a debrief file).

## Verification

Before ending your turn:

- `ATHLETE.md` exists and reflects any updates from this session.
- You can state the name of the skill you ran (or chain of skills).
- The Verification checklist of the skill(s) you ran is satisfied.
- Any artifact the skill was supposed to produce (plan, debrief, zone
  recalculation) is written to disk, not just shown in chat.
