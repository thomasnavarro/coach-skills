---
name: workout-prescription
description: Use when prescribing a single session — warm-up, main set, cool-down — with zone targets, duration, and execution cues. Applies to every run and cross-training session. Skip when the athlete is on a rest day or walking-only prescription.
---

## Overview

Every session has a purpose. A "60 min easy" without zone cues becomes Z3
grey-zone work and contaminates the week. This skill turns a week-plan line
item into an executable workout card the athlete can follow without further
guidance.

## When to Use

Positive triggers:
- `weekly-microcycle-design` scheduled a session for today / tomorrow.
- Athlete asks "what am I running today?"
- Re-prescribe after a missed quality — replace with an equivalent Z2 + strides.

Skip when:
- Rest day / walking only.
- Pain > 2/10 forecast today — route through
  `load-and-recovery-management` first.

Audience scaling:
- **Beginner** — longer warm-ups (20 min), RPE-based only, fewer reps,
  more walk recovery.
- **Intermediate** — standard templates below.
- **Advanced** — tighter cues, compound workouts, race-specific tweaks.

## Process

1. **Pull the day's target** from the microcycle: session type, zone,
   duration.
2. **Confirm readiness**. Check:
   - Sleep last night (h).
   - Morning HR / HRV vs baseline.
   - Any pain, illness symptoms.
   - Life RPE 1–10.
   If any red flag: downgrade per table below before prescribing.
3. **Build the warm-up** (see patterns). Mandatory for any Z3+ session.
4. **Build the main set** from the canonical templates. Match zones to
   `ATHLETE.md` (HR, pace, RPE).
5. **Build the cool-down** — 5–15 min easy + mobility.
6. **Add execution cues**: pacing (start conservative), fueling (if > 75
   min), terrain selection, weather adjustments.
7. **Output the workout card** (see template).
8. **Flag the after-action**: what to record for `workout-feedback-and-analysis`
   (perceived effort, pace, HR, issues).

## Techniques & Patterns

### Canonical session templates

#### Easy run (Z2)

```
WU: 5 min walk/jog Z1
Main: 30–75 min Z2 (talk-test: full sentences)
CD: 5 min Z1 + 2 min walk
Cues: cadence 170–180 spm. Nasal breathing if possible. Flat to rolling.
```

#### Easy + strides

```
WU: 10 min Z2
Main: 30–50 min Z2 + 6–8 × 20 s strides at ~R pace on flat,
      90 s walk recovery after each. Not a sprint — controlled speed.
CD: 5 min Z1
Cues: strides develop neuromuscular fluency, not fatigue. Finish fresh.
```

#### Tempo (Z3–Z4 low end)

```
WU: 10–15 min Z2 + 4 × 30 s pickups
Main: 20–40 min continuous at M-to-T pace (Z3 upper / Z4 low)
CD: 10 min Z2 → Z1
Cues: "comfortably hard", 4–5 words between breaths.
```

#### Threshold intervals (Z4)

```
WU: 15 min Z2 + 4 × strides
Main: 4–6 × (6–10 min Z4 / 2 min jog recovery)  — total 20–40 min Z4
CD: 10 min Z1–Z2
Cues: first rep is a pace check; hold same pace across reps.
      HR will rise across reps at same pace (cardiac drift).
```

#### VO2max intervals (Z5)

```
WU: 20 min (Z2 building → 4 × strides → 2 × 1 min at I pace)
Main: 5–8 × (3–5 min Z5 / 3 min jog recovery) — total 15–30 min Z5
CD: 15 min Z1–Z2
Cues: even pacing; cannot negative-split Z5 work.
      If rep 4 is 5 %+ slower than rep 1, stop.
```

#### R / repetition intervals

```
WU: 20 min (Z2 + drills + 4 strides)
Main: 8–12 × (30–90 s R pace / 2–3 min jog recovery)
CD: 15 min Z1–Z2
Cues: about 5 km race pace (or faster). Crisp, relaxed, short strides forbidden
      on unstable surface.
```

#### Long run — aerobic (Z2)

```
WU: first 10 min as Z1 building to Z2
Main: 75–180 min Z2 with last 10 min drifting to Z1
CD: 5 min walk
Cues: fuel 30–60 g/h if > 75 min (gut training, see nutrition).
      Carry water > 60 min. Minimum 72 h from last quality.
```

#### Long run — with quality (race-specific)

```
WU: 15 min Z2 + strides
Main examples:
  - 90 min Z2 + 30 min Z3 M-pace (for marathon build)
  - 2 × (20 min M-pace / 10 min Z2) inside a 2 h run
  - 3 × 10 min Z4 inside the middle of a 90 min run (for HM build)
CD: 15 min Z2
Cues: race-pace segments practice fueling; treat as A-session.
```

#### Trail session — vertical reps

```
WU: 10 min flat Z2 + 4 strides
Main: 4–8 × (3–6 min uphill at Z4–Z5 power-hike or run /
           easy descent to bottom)
CD: 15 min Z2 flat
Cues: mix running and power-hiking to replicate race demand.
      Vertical speed target: <see trail-specific-training>.
```

### Downgrade table (when not ready for quality)

| Signal | Prescribed | Replace with |
|--------|------------|--------------|
| Sleep <5 h, life RPE ≥ 8 | Z4 intervals | 45 min Z2 + 6 strides |
| HRV below 30-day baseline 2+ days | Any quality | Z1–Z2 + mobility |
| Pain 2–3/10, mechanical | Long run | Pool run or bike, 50 % duration |
| HR at Z2 pace > usual by 8 bpm | Long run | Shorten 25 %, Z1–Z2 only |
| Fever, GI distress, sore throat | Any | Rest 24–48 h, revisit |

### Workout-card template

```markdown
## <Day, YYYY-MM-DD> — <Session name>
Purpose: <one sentence>
Total time: <min>

### Warm-up
- <block>
- <block>

### Main set
- <block with zone + pace/HR + reps + recovery>

### Cool-down
- <block>

### Cues
- <cue 1>
- <cue 2>

### Fueling / hydration (if > 75 min)
- <amount + timing>

### After-action (log in debrief)
- Avg HR / pace per segment
- Perceived effort 1–10
- Any pain / gear issue / fueling hiccup
```

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "Skip the warm-up for a short session" | Warm-up is non-optional for Z3+. Skipping is the #1 avoidable cause of strains. |
| "Athlete knows what easy means, just say 'easy'" | Without HR/pace range, "easy" drifts into Z3 in 70 % of runners. Always give a range. |
| "Double the reps, more is better" | Dose-response plateaus; extra reps at Z5 increase injury risk, not adaptation. |
| "Replace the cool-down with more main" | Cool-down aids clearance and downregulation; removing it lengthens recovery. |
| "Fueling only matters in races" | Gut training during long runs is how race-day fueling works. Miss it, GI risk on race day. |

## Red Flags

- Prescribing Z4/Z5 when morning HRV is below baseline.
- Prescribing a long run within 72 h of an unresolved niggle.
- Temperature / humidity triggers in `environmental-adaptation` ignored
  (> 24 °C, > 75 % RH).
- Athlete reports pain during warm-up that increases with effort — stop,
  downgrade or cancel.
- Session duration exceeds the microcycle allocation by > 15 %.

## Verification

- Workout card written with explicit warm-up / main / cool-down.
- Zones cited are pulled from `ATHLETE.md`, not invented.
- Downgrade logic applied if readiness flagged.
- After-action fields named for `workout-feedback-and-analysis`.
- Fueling specified for sessions > 75 min.
- Athlete confirms understanding (one clarifying question min if beginner).
