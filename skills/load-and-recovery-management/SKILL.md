---
name: load-and-recovery-management
description: Use when reviewing weekly load, deciding whether to push or recover, or when the athlete reports fatigue. Computes ACWR, interprets HRV/RHR trends, and adjusts the next block. Applies to all runners. Skip when the athlete has acute pain — delegate to physiotherapist.
---

## Overview

Training is the dose; recovery is the adaptation. Mismanaging load is the
fastest way to injury and plateau. This skill brings objective load
metrics (ACWR, TSB when available, HRV, RHR) and subjective inputs (sleep,
stress, RPE) into one daily decision: push, hold, or back off.

## When to Use

Positive triggers:
- Weekly check-in or any scheduled review.
- Athlete reports fatigue, poor sleep, loss of motivation.
- Before prescribing a quality session.
- After a planned progression week, before the next block.
- Race-day readiness check (with `race-day-execution`).

Skip when:
- Acute injury or illness — delegate to `physiotherapist`, rest until
  cleared.

Audience scaling:
- **Beginner** — subjective metrics only (sleep, RPE, soreness 1–10).
- **Intermediate** — add RHR trend + weekly volume/intensity.
- **Advanced** — full ACWR + HRV + TSB + subjective.

## Process

1. **Gather inputs** from the past 28 days:
   - Completed sessions (distance, duration, zone mix).
   - Morning RHR (last 7 vs prior 21-day average).
   - HRV (last 7 vs 30-day rolling baseline).
   - Sleep (last 7 nights).
   - Subjective wellness 1–10 (sleep, soreness, mood, energy).
2. **Compute acute:chronic workload ratio (ACWR)**:
   - Acute = last 7-day training load.
   - Chronic = last 28-day rolling average training load.
   - Ratio = acute / chronic.
   - Use session RPE × duration (sRPE) as the load metric if no power/TSS
     available.
3. **Interpret** against the ACWR table below.
4. **Check subjective markers** — 2+ negative markers override the
   objective green.
5. **Decide** for the next 3–7 days: green / yellow / red (table).
6. **Update the microcycle** accordingly. Changes propagate to
   `weekly-microcycle-design` and `workout-prescription`.
7. **Log** the decision and its triggers in a check-in entry.

## Techniques & Patterns

### ACWR zones (Gabbett 2016)

| ACWR | Zone | Action |
|------|------|--------|
| < 0.8 | Undertrained | Ramp cautiously; expect detraining if sustained > 2 weeks |
| 0.8–1.3 | **Sweet spot** | Proceed as planned |
| 1.3–1.5 | Danger | Reduce next week 10–20 %; no new stressors |
| > 1.5 | High injury risk | Cut 30 %, no quality, reassess in 5 days |

ACWR with sRPE:
```
sRPE session = duration (min) × RPE (0–10)
7-day load = sum of sRPEs last 7 days
28-day load = (sum last 28 days) / 4
ACWR = 7-day / 28-day
```

### HRV interpretation (7-day rolling average vs 30-day baseline)

| 7-day trend | Meaning | Action |
|-------------|---------|--------|
| Within ±5 % of baseline | Adapted | Proceed |
| −5 to −10 % | Accumulating | Swap next quality for Z2; watch |
| < −10 % for ≥ 3 days | Overreaching or illness | Rest / easy only for 48–72 h |
| > +10 % sustained | Under-trained or supercompensating | If after taper: good. If mid-build: ramp |

Individual variation is large — only compare an athlete to their own
baseline, never across athletes.

### RHR interpretation (7-day avg vs prior 21-day avg)

| ΔRHR | Meaning | Action |
|------|---------|--------|
| −3 to +3 bpm | Normal | Proceed |
| +4 to +7 bpm | Accumulated stress | Downgrade next quality |
| > +7 bpm for ≥ 2 days | Overreach / illness | Rest 48 h; investigate |
| Sudden +15+ bpm | Likely illness onset | Rest; monitor; refer if symptoms |

### Subjective wellness 1–10 matrix

Collect four 1–10 scores each morning: sleep quality, muscle soreness,
energy, mood. Sum 4–40.

| Sum | Interpretation |
|-----|----------------|
| 32–40 | Ready |
| 25–31 | Proceed but watch |
| 18–24 | Downgrade one session |
| < 18 | Rest, reassess 24 h |

### Decision table (pull objective + subjective)

| ACWR | HRV | RHR | Subjective | Decision |
|------|-----|-----|------------|----------|
| 0.8–1.3 | ≥ baseline | ≤ baseline | ≥ 25 | Green — proceed |
| 0.8–1.3 | < baseline or RHR > +5 or subjective < 25 | — | — | Yellow — downgrade |
| > 1.3 or < 0.8 | — | — | — | Yellow to red — see ACWR table |
| ≥ 1.5 | — | — | — | Red — reduce 30 %+ |
| Any | < −10 % ≥ 3 days or RHR +7 ≥ 2 days | — | — | Red — rest / easy only |

### Load progression rules (reminder)

- +5–10 % weekly, down week every 3–4 weeks.
- Never increase volume and intensity in the same week.
- A travel week counts as a stressor — treat as a down week.
- New job, new baby, big life event → maintain, don't build.

### Supercompensation window

After a deliberate overreach block (e.g. training camp), plan 5–10 days of
reduced load. Fitness rebounds above prior baseline ~10 days after the
block. Use to set up peak phases, not to self-validate overtraining.

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "One hard day on top of fatigue is fine" | Two consecutive red-zone ACWR days triples injury risk (Gabbett 2016). Not fine. |
| "HRV is just noise" | Individual baseline trended over 30 days predicts illness and overreach reliably. It's noisy at the daily level — use 7-day averages. |
| "I feel fine, data is wrong" | 2 objective signals + 1 subjective override single-data-point optimism. Bias toward safety. |
| "We can catch up next week" | Lost adaptation from sickness or overtraining doesn't catch up. Absorb the loss. |
| "Tapering is just lower volume" | Tapering is a precise protocol — see `taper-and-peaking`. Don't freestyle. |

## Red Flags

- RHR up > 7 bpm for ≥ 2 days alongside HRV drop.
- 3+ consecutive nights sleep < 6 h.
- ACWR > 1.5.
- Persistent mood drop, loss of training desire, weight loss, disturbed
  sleep — screen for overtraining syndrome; involve clinician.
- Recurrent minor injuries — load is too high regardless of numbers.
- Female athlete with missed cycles + elevated RHR — RED-S screening (see
  `nutrition-and-hydration`).

## Verification

- ACWR computed and logged.
- HRV and RHR 7-day trend documented.
- Subjective wellness logged.
- Decision (green/yellow/red) written in the check-in entry with
  rationale.
- Microcycle updated if decision ≠ green.
- Next check-in date scheduled (weekly during build, every 3 days in peak).
