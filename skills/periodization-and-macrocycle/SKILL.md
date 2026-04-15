---
name: periodization-and-macrocycle
description: Use when an A-race is set and you need to design the full build from today to race day. Produces a dated macrocycle with base / build / peak / taper phases and weekly volume targets. Applies to all runners. Skip when the athlete has no target race — use a generic 12-week aerobic base block instead.
---

## Overview

The macrocycle is the skeleton of the plan: phases, weekly volume curve, and
distribution of intensity across the build. Get the skeleton wrong and every
weekly plan inherits the mistake. This skill produces a dated macrocycle
file that `weekly-microcycle-design` fills in.

## When to Use

Positive triggers:
- A-race date is fixed and feasible (see `goal-setting-and-race-targeting`).
- Current macrocycle expired (race done, transition complete).
- Athlete is returning from > 6-week break and needs a rebuilt macrocycle.

Skip when:
- No A-race — build a 12-week open-ended aerobic base instead, flagged as
  "base block, no A-race".
- Athlete in `injury-prevention-and-rtr` — finish RTR first.

Audience scaling:
- **Beginner** — linear periodization, longer base, more recovery weeks.
- **Intermediate** — pyramidal distribution, standard 3:1 build/recover
  weekly pattern.
- **Advanced** — polarized 80/20, optional block periodization, tighter
  peak specificity.

## Process

1. **Confirm inputs.** Pull from `ATHLETE.md`: A-race date + distance + D+,
   current weekly volume average (last 12 weeks), peak weekly volume ever,
   zones, constraints.
2. **Pick the periodization model** using the table in
   [`periodization-models.md`](../../references/periodization-models.md).
   Document the choice and why.
3. **Compute weeks-to-race** = (race date − today) in weeks. Map to phase
   durations from the phase-budget table below.
4. **Set the peak weekly volume target**. Rule: peak ≤ current 12-week
   average × 1.4, and ≤ athlete's historical peak × 1.1. Bound by race
   minimums (see `race-distance-profiles.md`).
5. **Build the weekly volume curve**:
   - Start at current average.
   - +5–10 % per week for 3 weeks, then −25 % on week 4 (down week).
   - Never stack a volume jump and an intensity jump in the same week.
   - Peak 2–3 weeks before taper start.
   - Taper curve defined by `taper-and-peaking`.
6. **Distribute intensity** across phases:
   - Base: 90 / 10 / 0 (Z1-2 / Z3 / Z4-5).
   - Build: 80 / 10 / 10 (pyramidal) OR 80 / 0 / 20 (polarized).
   - Peak: 75 / 5 / 20.
   - Taper: 85 / 0 / 15 — drop volume, keep intensity sharp.
7. **Schedule B and C races** into the macrocycle (from
   `goal-setting-and-race-targeting`). Each B = −3 days volume, C = no
   adjustment beyond removing one quality session.
8. **Write `plans/<race-name>-YYYY-MM-DD.md`** with the macrocycle summary
   (see template below).
9. **Hand off to `weekly-microcycle-design`** starting with the current week.

## Techniques & Patterns

### Phase budget (weeks) — as a function of distance and weeks available

| Distance | Base | Build | Peak | Taper | Total min |
|----------|------|-------|------|-------|-----------|
| 5 km     | 3    | 4     | 1    | 1     | 9  |
| 10 km    | 4    | 5     | 1    | 1     | 11 |
| HM       | 5    | 6     | 2    | 2     | 15 |
| Marathon | 6    | 7     | 2    | 3     | 18 |
| 50 km    | 8    | 8     | 2    | 3     | 21 |
| 100 km   | 10   | 10    | 3    | 3     | 26 |
| UTMB     | 16   | 16    | 3    | 3     | 38 |

Extra weeks → pad the base. Fewer weeks than minimum → renegotiate the goal,
don't cut the taper.

### Weekly volume curve pattern (3:1 build/recover)

```
Week 1: +5%   (build)
Week 2: +10%  (build)
Week 3: +15%  (build)
Week 4: -25%  (recover)     ← non-negotiable
Week 5: +10% from W4 baseline (new block)
...
```

Advanced athletes can extend to 3-up / 1-down with smaller increases; masters
should use 2-up / 1-down.

### Intensity distribution target by phase

| Phase | Z1–Z2 | Z3 | Z4–Z5 | Long run % of total |
|-------|-------|----|-------|---------------------|
| Base  | 90 | 10 | 0  | 25–30 |
| Build (pyramidal) | 80 | 10 | 10 | 28–33 |
| Build (polarized) | 80 | 0  | 20 | 25–30 |
| Peak  | 75 | 5  | 20 | 25–35 (includes race-specific) |
| Taper | 85 | 0  | 15 | 15–20 |

### Peak-week guardrails (volume)

| Race | Peak week total | Peak long run |
|------|-----------------|---------------|
| 5 km | 60–100 km | 18–22 km |
| 10 km | 70–110 km | 20–25 km |
| HM | 80–120 km | 22–28 km |
| Marathon | 90–140 km | 32–35 km (or 2h45–3h15 for slower runners) |
| 50 km | 100–160 km | 35–42 km or 4 h |
| 100 km | 120–200 km | 50–60 km single longest, back-to-back weekends |
| UTMB | 15–25 h/wk with 1500–3000 m D+ long days | 6–8 h with 2000+ m D+ |

Do not exceed historical peak × 1.1 without ≥ 2 seasons of clean injury
history.

### Macrocycle file template

```markdown
# Macrocycle — <Race name> — YYYY-MM-DD
Generated YYYY-MM-DD. Anchored on race YYYY-MM-DD (T-<n> weeks).

## Inputs
- Current weekly average: <n> km/week (last 12 weeks)
- Historical peak: <n> km/week
- A-race demand: <distance>, <D+>, <target time>
- Periodization model: <chosen model + why>

## Phase plan
| Phase | Weeks | Dates | Peak vol (km) | Key emphasis |
|-------|-------|-------|---------------|--------------|
| Base  | N | YYYY-MM-DD → YYYY-MM-DD | X | Aerobic volume, form, strength |
| Build | N | ... | X | Threshold, race-specific long runs |
| Peak  | N | ... | X | Race-pace specificity |
| Taper | N | ... | X | See taper-and-peaking |

## Weekly volume curve (km)
W1: 40 | W2: 42 | W3: 45 | W4: 34 (down) | W5: 47 | ...

## B / C races in plan
- <Event name>, YYYY-MM-DD, Tier B, −3d volume, no taper
- ...

## Next step
Hand off to weekly-microcycle-design starting week of YYYY-MM-DD.
```

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "Skip base, athlete is bored" | Base volume is the ceiling of the build. Skipping it caps fitness and raises injury risk. |
| "They missed a down week, push through" | Missing a down week lowers adaptation. Insert one immediately, even if it delays peak. |
| "Polarized for everyone" | Polarized benefits advanced athletes most; intermediates do better on pyramidal. |
| "Peak = race week" | Peak precedes taper. Race week is taper, not peak. |
| "More is better" | Past historical peak × 1.1, injury risk jumps faster than fitness. |

## Red Flags

- Total weeks in plan < minimum for distance → revisit
  `goal-setting-and-race-targeting`.
- Weekly increase > 15 % at any point (Gabbett 2016 spike risk).
- No down week in any 4-week span.
- Peak week volume > historical peak × 1.1.
- B-race within 2 weeks of A-race.
- Long run > 35 % of weekly volume for beginners.
- Intensity mix drifting into Z3 "grey zone" beyond 15 % of weekly time.

## Verification

- `plans/<race>-YYYY-MM-DD.md` file written and readable.
- Every week from today to race day has an allocated volume number.
- Every 3–4 week span contains one down week.
- Peak week falls 2–3 weeks before the race (not in race week).
- Intensity distribution matches the chosen model's targets.
- Hand-off to `weekly-microcycle-design` logged with this week's anchor.
