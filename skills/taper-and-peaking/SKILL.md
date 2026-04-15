---
name: taper-and-peaking
description: Use when an A-race is 1–4 weeks away and it's time to shed fatigue while preserving fitness. Produces a dated taper plan with volume curve, intensity maintenance, and lifestyle rules. Applies to all runners. Skip when the race is a B or C tier — they get a 3–5 day mini-taper managed in the microcycle.
---

## Overview

Taper is the moment fitness becomes performance. The mistake is usually
too much volume for too long, or over-reducing intensity (which detrains
fast). Evidence says: cut volume 40–60 %, preserve intensity, maintain
frequency. Duration scales with distance. Stick to the protocol; do not
freestyle.

## When to Use

Positive triggers:
- A-race within 3 weeks for 5 k / 10 k, 3 weeks for HM / marathon, 3 weeks
  for ultra.
- Athlete asks "how do I taper".
- `/taper` slash command invoked.

Skip when:
- B-race → 3–5 day mini-taper (handled inline by `weekly-microcycle-design`).
- C-race → no taper.
- Athlete reports injury — `injury-prevention-and-rtr` supersedes the
  taper; revisit goal via `goal-setting-and-race-targeting`.

Audience scaling:
- **Beginner** — longer, more conservative taper (extra week); sleep
  banking.
- **Intermediate** — standard taper curve below.
- **Advanced** — shorter taper for short-distance races (5 k / 10 k may
  taper 7–10 days only).

## Process

1. **Confirm race date and distance** — anchor the taper start point.
2. **Pick the taper length** from the distance table.
3. **Draw the volume curve** — 60 / 70 / 80 or similar reduction
   percentages; see patterns.
4. **Preserve intensity**: keep Z4–Z5 touches at race pace, reduce
   duration not effort.
5. **Keep frequency** — same number of sessions/week, each shorter.
6. **Apply lifestyle protocol**: sleep bank, nutrition normalized, no new
   stimuli (shoes, surfaces, foods, races).
7. **Last 5 days** — dial in race logistics, kit, fueling rehearsal; one
   "opener" run 2–4 days before race.
8. **Write `plans/taper-<race>-YYYY-MM-DD.md`** with day-by-day entries.
9. **Hand off to `race-day-execution`** at T-3 days.

## Techniques & Patterns

### Taper length by distance

| Race | Taper length |
|------|--------------|
| 5 km | 7 days |
| 10 km | 7–10 days |
| HM | 10–14 days |
| Marathon | 14–21 days |
| 50 km | 14–21 days |
| 100 km / 100 mi | 21 days |
| UTMB-style | 21 days (with 1 vert day preserved to T-10) |

### Volume curve (weeks before race, % of peak build week)

| Race | Week -3 | Week -2 | Week -1 | Race week |
|------|---------|---------|---------|-----------|
| 5 k / 10 k | 100 % | 100 % | 60 % | race (40 %) |
| HM | 100 % | 70 % | 50 % | race (30 %) |
| Marathon | 85 % | 65 % | 45 % | race (25 %) |
| 50 km | 85 % | 65 % | 45 % | race (25 %) |
| 100 km + | 80 % | 60 % | 40 % | race (20 %) |
| UTMB | 80 % | 60 % | 40 % | race (20 %) |

### Intensity during taper

Rule: keep quality, shorten it.

| Session | Example taper version |
|---------|----------------------|
| Threshold (Z4) | 3 × 5 min Z4 / 2 min jog (was 5 × 8) |
| VO2max (Z5) | 4 × 2 min Z5 / 2 min jog (was 6 × 3) |
| R / strides | 6 × 20 s strides pre easy run (always retained) |
| Long run | 60–70 % of peak long run; no quality inside |
| Marathon-pace | 2 × 10 min M-pace inside a 70 min run (week -1) |

### Race-week day-by-day (marathon example)

```
T-7: 60 min Z2 + 6 strides
T-6: Rest or 30 min Z1 walk-jog
T-5: 40 min with 3 × 5 min M-pace
T-4: 30 min Z2 + 6 strides
T-3: Rest or 20 min walk
T-2: 20 min with 4 × 30 s at M-pace (shake-out)
T-1: Rest; travel day or arrival; 10 min easy walk
T-0: Race
```

### Lifestyle rules during taper

- **Sleep**: +30–60 min/night vs baseline (sleep bank).
- **Nutrition**: normal until T-3; carb-load from T-3 (8–10 g/kg/day).
- **Alcohol**: 0 drinks.
- **No new stimuli**: no new shoes (shoes must have 80+ km), no new foods,
  no travel to novel altitudes, no new strength loads, no massage >
  medium intensity.
- **Move gently**: walking is good; stillness for 3+ days isn't required
  and can aggravate sleep.
- **Minimize standing**: long tourist walks the day before are a classic
  race-blowing mistake.

### Taper niggles / "phantom pains"

They are near-universal and usually disappear in the warm-up. Do not
chase them with physio sessions in the final 72 h unless clearly
mechanical.

### Peaking without racing (e.g. time trial)

Same volume curve and intensity strategy; compress to 7–10 days if the
effort is sub-race.

### Short-distance sharpening (5 k / 10 k)

In the final 2 weeks, retain 2 quality sessions with R pace touches
(4–6 × 30 s) to keep neuromuscular sharpness. Avoid Z3 work — it dulls
top-end.

### Ultra taper specifics

- Preserve one vert day until T-10 for 100 km / UTMB.
- Practice cup-less aid stations, pole deployment, kit-on-the-run during
  the final shake-out.
- Night-run rehearsal at T-14 if race has night sections.

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "I feel sluggish, one more hard workout" | Taper sluggishness is normal; hard effort in the final 10 days erodes supercompensation. |
| "Cut intensity too, it's risky" | Cutting intensity detrains VO2max in days. Keep sharp, keep short. |
| "I lost fitness, add 10 km to long run" | Piling volume into taper never recovers the fitness and adds fatigue. Trust the curve. |
| "Taper = doing nothing" | Frequency stays; volume drops. Doing nothing causes stiffness and sleep issues. |
| "I'll walk around the race expo all day" | Long standing / walking drains glycogen and swells feet. 20–30 min visits max. |

## Red Flags

- Ignoring prescribed rest days "to feel something".
- New gear or shoe bought within 4 weeks of race day.
- Heavy strength session within 7 days of race.
- Life stressors unmanaged in taper week (sleep < 6 h, high anxiety).
- Illness symptoms appearing — 24 h rest, decide T-0 or defer.
- Weight drop > 1 kg during taper — likely glycogen depletion, correct
  carb intake.
- Athlete racing a B-race during taper — hard no.

## Verification

- `plans/taper-<race>-YYYY-MM-DD.md` file written with daily entries.
- Volume curve matches the prescribed percentages.
- At least one M-pace or race-pace touch in each of weeks -2 and -1.
- Frequency held at athlete's build-phase frequency.
- Lifestyle rules explicit (sleep, alcohol, no-new-stimuli).
- Hand-off to `race-day-execution` scheduled at T-3.
