---
name: workout-feedback-and-analysis
description: Use when the athlete completes a workout and reports the outcome (data, RPE, notes). Compares executed to planned, extracts one-line insight, logs it, and feeds it into load-and-recovery-management. Applies to every session. Skip when the athlete didn't attempt the session — reschedule via weekly-microcycle-design.
---

## Overview

A session without a debrief is a data point thrown away. This skill turns
an activity summary into one insight, one adjustment, and one persisted
memory. It keeps the plan honest and the athlete's feedback loop tight.

## When to Use

Positive triggers:
- Athlete reports a completed session.
- Pastes a Strava/Garmin summary or describes the run.
- `/debrief` command invoked.

Skip when:
- Session was not attempted — use `weekly-microcycle-design` to replan.
- Athlete only asks for encouragement, no data shared — ask for the basics
  before analyzing.

Audience scaling:
- **Beginner** — focus on RPE + felt sensations + one next-step cue.
- **Intermediate** — pace/HR vs plan + 1–2 insights.
- **Advanced** — full metrics: pace, HR, power, cadence, VI (if available),
  decoupling.

## Process

1. **Collect the minimum viable data**:
   - Prescribed session (from the plan).
   - Actual: duration, distance, average HR, per-segment pace or HR,
     perceived effort 1–10, fueling, conditions, any pain/GI/gear issue.
2. **Compare executed to planned** across three axes:
   - Volume: ± vs prescribed duration/distance.
   - Intensity: average HR/pace vs zone target.
   - Structure: did the intervals / long-run segments hit their marks?
3. **Detect insights** using the patterns below. One clear insight beats
   three vague ones.
4. **Grade the session**:
   - Green: matched intent within 10 %.
   - Yellow: missed on one axis, explainable.
   - Red: missed all axes, or injury/major issue surfaced.
5. **Write the debrief entry** as `debriefs/YYYY-MM-DD.md` (see template).
6. **Propagate** — if the session grades red or reveals fatigue, route
   through `load-and-recovery-management` for next-week adjustment.
7. **Close the loop** — if the insight changes a zone, update
   `ATHLETE.md`; if it changes the week, update the microcycle.

## Techniques & Patterns

### The three axes check

| Axis | Question |
|------|----------|
| Volume | Was duration / distance within ±10 % of plan? |
| Intensity | Was average HR in the target zone? (Karvonen, ±3 %) |
| Structure | Did each interval/segment hit its target pace/HR? |

### Insight patterns

| Observation | Likely insight | Action |
|-------------|----------------|--------|
| HR drifts up > 10 bpm at same pace across a run | **Cardiac drift**: dehydration, heat, or sub-fueled | Check fluid/fuel; if long run, practice intake plan |
| First rep slower than last reps | Warm-up inadequate or start pacing issue | Longer WU; practice even-split opener |
| Last rep > 5 % slower than first | Started too hot or sub-fueled | Even pacing; verify breakfast |
| Planned Z4 came out as Z3 | Under-effort or wrong zones | Re-check zones; possibly re-test |
| Planned Z4 came out as Z5 | Over-effort — check subjective | Rest 48 h before next quality |
| Pace slower than expected, HR elevated | Accumulated fatigue | Check ACWR, HRV |
| RPE high at Z2 pace | Under-recovery or illness onset | Use `load-and-recovery-management` |
| GI distress during fueling | Gut training insufficient | Drop 15 g/h, rebuild 2 weeks |
| Pain appeared at km X, didn't resolve | Potential injury | Stop running if >3/10; refer to physio |
| Long run finish stronger than start | Well-fueled or well-paced | Replicate strategy |

### Debrief entry template

```markdown
# Debrief — YYYY-MM-DD — <session name>

## Planned
- <copy from workout card>

## Executed
- Duration: <min>
- Distance: <km>
- Avg HR: <bpm>  (zone <n>)
- Per-segment: <rep 1 / rep 2 / ...>
- Perceived effort: <1–10>
- Conditions: <temp, weather, terrain>
- Fueling/hydration: <what was consumed>
- Issues: <pain / GI / gear>

## Grade
Green / Yellow / Red — <one sentence>

## Insight
<one sentence — the takeaway>

## Action
- [ ] Update zones? (no / yes — new values)
- [ ] Adjust next session? (no / yes — what)
- [ ] Escalate? (none / physio / nutritionist / rest)

## Memory (for future context)
- <line 1>
- <line 2>
```

### Decoupling (for advanced)

Decoupling = (HR / pace drift second half) − (HR / pace ratio first half),
expressed as %. Used on long aerobic runs:

- < 5 % decoupling: excellent aerobic fitness.
- 5–10 %: reasonable base, improvement target.
- > 10 %: poor base, address with more Z2 volume.

### VI (Variability Index) — for trail runs

VI = normalized pace / average pace. On flat roads ~1.0. On trail:

- VI 1.05–1.10: rolling.
- VI 1.10–1.20: hilly.
- VI > 1.20: very variable — HR and power more relevant than pace.

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "Debriefs are only for bad runs" | The insight from a clean run is what you replicate on race day. Debrief everything. |
| "Too busy to log" | Three lines in a file. Future-you cannot reconstruct the pattern without them. |
| "One metric is enough" | Volume, intensity, structure, and subjective — one misses the others' signals. |
| "Red means failure" | Red means signal. Debrief catches it early. |
| "Athlete says it felt great, don't nit-pick" | Subjective is one axis. Data from the other axes can reveal drift the athlete missed. |

## Red Flags

- Sessions graded red 2+ times in a week → load management decision needed.
- Pain logged and ignored in two consecutive sessions.
- HR at Z2 pace trending up over 2 weeks with no zone retest.
- GI distress dismissed without adjusting fueling plan.
- Athlete silent after the run despite a mid-run issue — probe explicitly.

## Verification

- `debriefs/YYYY-MM-DD.md` written.
- Session graded (green / yellow / red).
- Insight captured in one sentence.
- Action item chosen (none / zone update / adjust next / escalate).
- If update warranted, `ATHLETE.md` or microcycle edited.
- Red or yellow grade triggers `load-and-recovery-management`.
