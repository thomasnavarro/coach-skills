---
name: athlete-profiling
description: Use when onboarding a new athlete, when ATHLETE.md is missing, or when a major life change (new injury, new goal, relocation, pregnancy, return from >4-week break) invalidates prior intake. Applies to all runners. Skip when ATHLETE.md exists and no structural data has changed — use fitness-assessment-and-zones instead for routine zone refresh.
---

## Overview

You cannot coach someone you don't know. This skill runs the intake
questionnaire that produces `ATHLETE.md` — the single source of truth every
other skill reads. Completeness beats speed: an incomplete profile produces
bad plans.

## When to Use

Positive triggers:
- First session with an athlete; no `ATHLETE.md` found.
- User says "I'm new", "I want to start", or provides sparse context.
- Major change: new injury, new goal race, relocation (climate/altitude),
  pregnancy, >4-week break.
- `ATHLETE.md` is older than 6 months and structural fields (goal, weight,
  constraints) are stale.

Skip when:
- `ATHLETE.md` is current and the athlete only wants zone updates — use
  `fitness-assessment-and-zones`.
- The athlete is reporting acute pain — delegate to `physiotherapist`
  first, intake later.

Audience scaling:
- **Beginner** — reduce the questionnaire to the minimum (demographics,
  training history, goal, constraints, lifestyle). Defer zones until they've
  run consistently 4 weeks.
- **Intermediate/Advanced** — full questionnaire including zones from a
  recent race, HRV baseline, power meter.

## Process

1. **Check for an existing `ATHLETE.md`** at the three standard locations
   (`./`, `~/.local/share/coach-skills/`, `~/`). If one exists, load it and
   surface the last-updated date. Checkpoint: you know whether this is a new
   intake or an update.
2. **Ask questions in 7 blocks, not all at once.** Block per message keeps
   the conversation scannable:
   1. Demographics — name, age, sex, height, weight, location/altitude, climate.
   2. Training background — years running, consistent years, sport history,
      typical + peak weekly volume.
   3. Current phase & last race — where are they in the training year.
   4. Goals — A / B / C races, dates, targets.
   5. Physical constraints — injury history, active niggles, mobility
      limits, medical conditions, medications.
   6. Lifestyle — sleep, work, commute, training time-of-day, stress, alcohol.
   7. Nutrition & equipment — preferences, restrictions, fuel tolerance,
      shoes, watch, HR source, power meter.
3. **Screen for red flags** as you go:
   - RED-S markers (see `nutrition-and-hydration` and
     [`common-running-injuries.md`](../../references/common-running-injuries.md)).
   - Active pain > 3/10, sharp or >72 h old → delegate to `physiotherapist`.
   - Cardiac symptoms on exertion (chest pain, syncope, palpitations) →
     stop, refer to physician.
4. **Defer zones to `fitness-assessment-and-zones`.** Record estimates if
   needed but mark them "estimated" and schedule a field test in week 2–3.
5. **Write `ATHLETE.md`** using the template at
   [`references/athlete-profile-template.md`](../../references/athlete-profile-template.md).
   Location: `./ATHLETE.md` by default; ask if the athlete wants a different
   path.
6. **Read it back to the athlete** in a compact summary (≤ 10 lines). Ask
   for corrections before proceeding.
7. **Hand off.** Point the athlete at the next step based on their intent:
   - No goal yet → `goal-setting-and-race-targeting`.
   - Goal known, no plan → `periodization-and-macrocycle`.
   - Zones missing → `fitness-assessment-and-zones`.

## Techniques & Patterns

### Compact intake (beginner, ≤ 8 questions)

Use when a beginner is overwhelmed:

1. Age, sex, height, weight.
2. How many times per week you currently move your body, and what.
3. Any current pain or recent injury?
4. What's your goal — finish a distance, get fitter, lose weight, race?
5. How many hours/week can you realistically train?
6. When do you prefer to train?
7. Any dietary restrictions or medical conditions I should know?
8. Shoes — what do you run in?

Defer zones to after 4 weeks of consistent running.

### Reading sparse context into the right questions

If the athlete volunteered "I want to run UTMB next year", don't start at
demographics — open with: "Let's size that. What's your longest run ever,
your longest race ever, and how much vert you've done in a single outing?"
Then loop back to structural fields.

### When to refuse / escalate before intake completes

- Chest pain, dizziness, syncope during exercise in last 12 months → stop
  intake, refer to physician before any training prescription.
- Eating-disorder active treatment / recent diagnosis → delegate to
  `sports-nutritionist` and require clearance from the treating clinician.
- Pregnancy past first trimester → recommend coordination with the
  athlete's obstetric provider; defer detailed prescription.

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "They just want a plan, skip intake" | Every plan is a function of age, history, constraints. Without them you're guessing and raising injury risk. |
| "I'll fill zones now from their recent Strava" | Zones from cherry-picked Strava runs are noise. Record estimates, flag them, book a field test. |
| "I can skip RED-S questions, they look fine" | RED-S is invisible by design. Not asking is not protecting the athlete. |
| "No need to persist — I'll remember" | The next session loses the memory. `ATHLETE.md` is the memory. Write it. |
| "They answered vaguely, good enough" | Vague answers compound into vague plans. Re-ask with specifics: "How many days/week in the last month?" |

## Red Flags

- Refusing to state weight, recent weight loss, or eating patterns — possible
  disordered eating, see RED-S screening.
- Reporting pain they've "pushed through for months".
- Cardiac warning symptoms on exertion.
- Training volume that jumped > 40% in the last 4 weeks — Gabbett injury
  risk zone.
- Goal race dates that don't leave enough weeks for a safe build (see
  [`race-distance-profiles.md`](../../references/race-distance-profiles.md)).
- Athlete unable to name a single recovery day in a typical week.

## Verification

- `ATHLETE.md` exists at a known path and contains every section of the
  template.
- Every zone is either measured (with source + date) or explicitly marked
  estimated.
- No red flag is open without a documented action (referral, deferral).
- The athlete has read back the summary and confirmed.
- Next skill is named explicitly and either queued or invoked.
