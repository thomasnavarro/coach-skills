---
name: weekly-microcycle-design
description: Use when filling in a week's worth of sessions from the macrocycle, or reshaping a week after a missed session or change of availability. Produces 7 dated day entries with session type, zone, duration, and warm-up/cool-down. Applies to all runners. Skip when the athlete is on a rest week by prescription — produce a restorative micro only.
---

## Overview

The microcycle is where the macrocycle meets the athlete's life. A good
week front-loads recovery, respects 48 h between quality sessions, and
leaves room for adjustment. This skill produces the week; `workout-prescription`
fills in session details.

## When to Use

Positive triggers:
- Start of a new training week.
- Missed session → reshape the rest of the week.
- Availability change (travel, family, work).

Skip when:
- Athlete is in a prescribed rest week — produce a restorative micro only
  (walking, mobility, light cross-training).
- Acute injury — delegate to `physiotherapist` + `injury-prevention-and-rtr`.

Audience scaling:
- **Beginner** — 3–4 sessions/week; 1 quality session at most; cross-training
  day.
- **Intermediate** — 4–6 sessions; 2 quality sessions (1 interval + 1 long
  run, or 1 tempo + 1 long run).
- **Advanced** — 5–7 sessions; up to 3 quality sessions (threshold +
  intervals + long run with quality inside).

## Process

1. **Read this week's target** from the macrocycle file: phase, weekly
   volume target, intensity mix, long-run target.
2. **Confirm this week's availability** from the athlete. Ask for:
   - Days unavailable / reduced.
   - Travel or altitude change.
   - Sleep/stress/nutrition state (RPE of life 1–10).
   - Any niggles since last week.
3. **Lay down the fixed anchors first**:
   - Long run day (usually Saturday or Sunday).
   - Quality session days (48 h spacing minimum).
   - Complete recovery day (usually day after long run).
4. **Fill the easy runs** into remaining days. Z1–Z2 only. Cap at 70 % of
   the longest easy day to avoid the "medium hard every day" trap.
5. **Enforce guardrails** (see below). If a rule is violated, redistribute
   before finalizing.
6. **Apply adjustments**:
   - Life RPE ≥ 7 → drop one quality session, replace with Z2.
   - Poor sleep 2+ nights in a row → move quality later in week.
   - Niggle flagged → downgrade the stressing session type (e.g. no
     intervals if anterior knee flare).
7. **Hand off each day to `workout-prescription`** for session detail.
   Layer `trail-specific-training` on days that include vert or technical
   terrain if the athlete targets a trail race.
8. **Write the week** as a dated entry in `plans/<race>-YYYY-MM-DD.md`
   under a `## Week of YYYY-MM-DD` heading.

## Techniques & Patterns

### Canonical week templates

#### 4-day intermediate build (HM/M, pyramidal)

| Day | Session | Zone | Duration |
|-----|---------|------|----------|
| Mon | Rest or mobility | — | — |
| Tue | Threshold intervals | Z4 | 10 min WU + 4×8' Z4 r 2' + 10 min CD |
| Wed | Easy + strides | Z2 + 6×20" strides | 45–55 min |
| Thu | Easy | Z2 | 45 min |
| Fri | Rest | — | — |
| Sat | Long run (with race-pace segments in build) | Z2 ± Z3 | 90–150 min |
| Sun | Recovery run OR cross-train | Z1 | 30–45 min |

#### 5-day polarized advanced (marathon build)

| Day | Session |
|-----|---------|
| Mon | Easy Z2 + strides |
| Tue | VO2max intervals (Z5) |
| Wed | Easy Z2 |
| Thu | Threshold intervals (Z4) |
| Fri | Rest |
| Sat | Long Z2 w/ marathon-pace segments |
| Sun | Easy Z2 |

#### 6-day trail/ultra build

| Day | Session |
|-----|---------|
| Mon | Strength + mobility (see `strength-and-conditioning`) |
| Tue | Vertical intervals (hill reps or gym) |
| Wed | Easy Z2, flat |
| Thu | Threshold or tempo on rolling terrain |
| Fri | Rest or short shake-out |
| Sat | Long trail run (vert specific) |
| Sun | Back-to-back long run (shorter, aerobic) |

### Guardrails

1. **48 h between quality sessions** — two hard days apart.
2. **Long run ≤ 30 % weekly volume** beginner; ≤ 25 % intermediate; ≤ 20 %
   advanced high-volume.
3. **No quality session in the 48 h pre long run**, except a short
   race-pace tune-up.
4. **Minimum one full rest day** (or walking only) per week.
5. **Strides before the first hard day** each week primes neuromuscular
   system without fatigue cost.
6. **Weekly Z3 time ≤ 15 %** for pyramidal, ≤ 5 % for polarized.

### Adjustments to the plan

| Situation | Adjustment |
|---|---|
| Life RPE 8+, sleep <6 h | Swap 1 quality session for Z2; reduce total volume 20 %. |
| Missed long run | Shift one day; don't "make it up" elsewhere. If shift impossible, absorb the loss and keep the week's structure. |
| Missed intervals | Skip, don't double up. Add strides to next Z2 day. |
| Travel day | Z2 or rest; not quality. |
| Heat wave | Move quality to dawn; reduce intensity targets 3–5 % (see `environmental-adaptation`). |
| Altitude (>1500 m) | Week 1 at altitude: −20 % volume, −10 % intensity. See `environmental-adaptation`. |
| Race in the week (B/C) | See race-specific playbook below. |

### Race-in-week playbook

| Race tier | Pre-race | Post-race | Net volume effect |
|-----------|----------|-----------|-------------------|
| C | Easy day before + race day + easy day after | Resume plan day 2 post-race | Near-neutral |
| B | 3 easy days before + race + 2 easy days after + 1 Z2 | Resume quality day 5 | -15 % week |
| A | Full taper (separate skill) | See `post-race-recovery` | Taper + recovery block |

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "Stack quality on consecutive days, it's efficient" | 48 h is a physiology window, not a preference. Stacking drops adaptation and raises injury. |
| "Long run + intervals same day saves time" | Combined quality days exist but cost 72 h recovery; use sparingly, not weekly. |
| "Skip rest day, athlete wants to run" | Running every day without a recovery slot drops adaptation. The rest day *is* training. |
| "Move Monday's run to Sunday for convenience" | Fine — but mind the new quality spacing and long-run adjacency. |
| "They skipped the long run, double next week" | Jumps > 15 % are Gabbett spikes. Absorb the loss. |

## Red Flags

- Two quality sessions within 36 h.
- Athlete reports resting HR +7 bpm or HRV below baseline 2+ days straight —
  replace quality with Z2 until recovered (see
  `load-and-recovery-management`).
- Week volume jumped > 15 % vs planned without macrocycle trigger.
- Three+ consecutive weeks with no rest day.
- Long run scheduled within 48 h of a race.
- Athlete is adding unprogrammed sessions on "rest" days — address explicitly.

## Verification

- 7 dated entries in `plans/<race>-YYYY-MM-DD.md` under `## Week of
  YYYY-MM-DD`.
- Sum of durations within ±10 % of macrocycle weekly target.
- Quality sessions spaced ≥ 48 h.
- Long run placed, duration matches macrocycle long-run target.
- At least one full rest or walking-only day.
- Adjustments for life RPE / niggles documented in the week notes.
