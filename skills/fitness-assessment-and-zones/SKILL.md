---
name: fitness-assessment-and-zones
description: Use when establishing or refreshing training zones, after a field test, after a race, or every 6–8 weeks during a build phase. Produces HR, pace, and RPE zones written to ATHLETE.md. Applies to all runners. Skip when the athlete is injured or in a return-to-run phase — defer testing until cleared.
---

## Overview

Training zones are the contract between prescription and execution. Stale
zones turn "easy runs" into tempo runs and erase adaptation. This skill
prescribes the right test for the athlete, converts results into the
5-zone model, and writes them to `ATHLETE.md`.

## When to Use

Positive triggers:
- Zones missing from `ATHLETE.md` or older than 8 weeks in a build phase.
- Athlete just raced → rebuild VDOT from the result.
- RHR baseline shifted > 5 bpm, or perceived effort at a given pace drifted
  > 5 %.
- End of a training block, start of a new mesocycle.

Skip when:
- Injury, illness in the last 10 days, or RTR phase (pain >2/10, not cleared).
- Less than 72 h rest since last hard session.
- Less than 4 weeks of consistent running (beginners — use RPE only).

Audience scaling:
- **Beginner** — use RPE + talk test only. No field test until ≥ 8 weeks
  of consistent aerobic running.
- **Intermediate** — one field test (see below); anchor on pace or HR.
- **Advanced** — combine a race + a field test; optionally lactate test or
  running power CP test.

## Process

1. **Pick the test** from the matrix below based on the athlete's phase,
   time available, and terrain.
2. **Prescribe the warm-up** — 15–20 min easy, 4 × 100 m strides, 3 min rest.
   The warm-up is part of the test, skipping it invalidates it.
3. **Execute the test.** Record average HR for the quantified portion, total
   distance, average pace, and final 1-min HR. For multi-piece tests record
   each piece.
4. **Compute zones**:
   - HR: Karvonen method using HRmax and HRrest from the test (see
     [`training-zones.md`](../../references/training-zones.md)).
   - Pace: Derive VDOT from race/test result; read Jack Daniels tables.
   - RPE: always anchor to the talk test — 1–10 Borg CR10.
5. **Cross-check** — Z2 pace must pass the talk test (full sentences). Z4
   pace must match ~85–88 % HRmax in Karvonen. If they don't agree,
   investigate (fueling, sleep, new shoes, HR strap artifact) before
   trusting the numbers.
6. **Write to `ATHLETE.md`** under `## Zones (updated YYYY-MM-DD from
   <source>)`. Overwrite; do not duplicate.
7. **Schedule the next test** — 6–8 weeks into the next block, or after the
   next race.

## Techniques & Patterns

### Test selection matrix

| Goal / phase | Recommended test | Duration | Output |
|--------------|------------------|----------|--------|
| Beginner, first zones | Talk-test run at multiple efforts | 30 min total | RPE + HR ranges |
| Intermediate base | 30 min all-out time trial | ~45 min w/ warmup | LTHR (avg HR last 20 min), threshold pace |
| Intermediate build | 5 km or 10 km race | ~30–60 min | VDOT + all Daniels zones |
| Advanced | Double test: 3-min all-out + 9-min all-out (separated 30 min) | 90 min | CP (power), vVO2max, HRmax |
| Ultra / trail specific | Hilly 10 km TT on race terrain | 45–60 min | Terrain-adjusted zones |

### 30-minute time trial (gold standard for LTHR)

1. Warm up 15–20 min easy + 4 × 100 m strides.
2. Run 30 min as fast as sustainable (not a sprint start).
3. Hit the lap button at 10 min.
4. LTHR = average HR of last 20 min.
5. Threshold pace = average pace of last 20 min.
6. Cool down 10–15 min easy.

Do on flat, calm conditions. Avoid competing for a segment — pacing
matters more than absolute number.

### Karvonen HR zones

```
HRR = HRmax - HRrest
Z1 HR = HRrest + HRR × 0.50 … 0.60
Z2 HR = HRrest + HRR × 0.60 … 0.70
Z3 HR = HRrest + HRR × 0.70 … 0.80
Z4 HR = HRrest + HRR × 0.80 … 0.90
Z5 HR = HRrest + HRR × 0.90 … 1.00
```

Alternatively, anchor on LTHR (best predictor):

```
Z1: <81% LTHR         Z2: 81–89% LTHR
Z3: 90–95% LTHR       Z4: 96–103% LTHR
Z5: >103% LTHR
```

### VDOT from a race

Use the table in
[`race-distance-profiles.md`](../../references/race-distance-profiles.md).
Pick the fastest recent race (≥ 3 km, within 8 weeks). VDOT maps to E / M /
T / I / R paces directly.

### Trail-specific adjustment

On technical or hilly terrain, HR is the primary anchor (pace is unreliable).
Write trail zones as HR ranges + vertical speed benchmarks:

- Z2 uphill vertical speed: 600–800 m/h.
- Z3 uphill vertical speed: 800–1000 m/h.
- Descent target HR: Z2–Z3 regardless of pace.

### Common test failures

| Symptom | Likely cause |
|---------|--------------|
| Final HR <85 % predicted HRmax | Paced too conservatively, invalid test |
| Cannot sustain past 15 min | Under-fueled / started too hard / ill |
| HR spikes uncoupled from effort | HR strap artifact, dehydration |
| Post-test soreness >48 h | Insufficient base — defer testing |

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "Their Strava HR will do" | Strava averages are contaminated by hills, stops, sensor drift. Do a clean test. |
| "We did a test 3 months ago" | Fitness shifts > 5% in 6 weeks of work. Re-test every block. |
| "Beginners don't need zones" | They need zones expressed as RPE + talk test — not numbers. But they still need limits so they don't run every day in no-man's Z3. |
| "Field tests are miserable" | They're cheaper than six weeks of wrong-paced training. Book one, not many. |
| "We'll anchor on %HRmax only" | %HRmax ignores resting HR; fitness gains won't show. Use Karvonen or LTHR. |

## Red Flags

- HRmax from test exceeds 220 − age by > 15 bpm → verify strap; recheck.
- LTHR lower than prior baseline by > 5 bpm without matching pace drop →
  suspect fatigue / illness / under-fueling.
- RPE 8 at Z2-calculated pace → zones are wrong or athlete is depleted.
- Athlete refuses to do a field test repeatedly → investigate under-fueling,
  motivation, or injury fear.
- Test on a day with sleep <6 h, resting HR elevated, or >25 °C — postpone.

## Verification

- `ATHLETE.md` zone block is updated with date and source (e.g. "updated
  2026-04-15 from 30-min TT").
- HR zones via Karvonen and pace zones via VDOT both present and coherent
  (Z2 pace passes talk test in HR Z2).
- Next test date scheduled (6–8 weeks out, or post next race).
- Trail zones added if the athlete's goal race includes significant vert.
- Any zone that is an estimate (no test done) is flagged as such.
