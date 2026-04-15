# Training Zones Reference

Canonical tables for heart-rate, pace, RPE, and running-power zones used by
all `coach-skills` workflows. When a skill cites "Z2" or "threshold", it
means the definitions below.

## The 5-zone model

`coach-skills` uses the widely-adopted Seiler / Coggan 5-zone model. It is
intentionally simple; more granular models (7-zone Friel, 3-zone polarized)
are variants of the same physiology.

| Zone | Name              | Intent               | %HRmax  | %LTHR   | RPE  | Talk test                |
|------|-------------------|----------------------|---------|---------|------|--------------------------|
| 1    | Active recovery   | Regeneration         | 50–60   | <81     | 1–2  | Full conversation         |
| 2    | Endurance / easy  | Aerobic base         | 60–70   | 81–89   | 3–4  | Full sentences            |
| 3    | Tempo / steady    | Aerobic power        | 70–80   | 90–95   | 5–6  | Short sentences           |
| 4    | Threshold         | Lactate threshold    | 80–88   | 96–103  | 7–8  | Few words                 |
| 5    | VO2max / interval | Top-end aerobic       | 88–95+  | >103    | 9–10 | Single words / unable     |

LTHR = lactate-threshold heart rate. Estimate with a 30-minute all-out time
trial: LTHR ≈ average HR of the final 20 minutes.

## Heart-rate — Karvonen (HRR) method (preferred)

Karvonen accounts for resting heart rate and tracks fitness changes better
than %HRmax.

```
HRR = HRmax - HRrest
ZoneHR = HRrest + HRR × zone%
```

| Zone | HRR %  |
|------|--------|
| 1    | 50–60  |
| 2    | 60–70  |
| 3    | 70–80  |
| 4    | 80–90  |
| 5    | 90–100 |

HRmax estimation: **HRmax ≈ 208 − 0.7 × age** (Tanaka 2001). Field test
(maximal effort 5-min + 3-min after warm-up) is more accurate when feasible.

## Pace zones — Jack Daniels VDOT

Provide the athlete's most recent race time → look up VDOT →  derive training
paces. See `race-distance-profiles.md` for race-time → VDOT conversions.

| Pace zone | Intent                 | % VO2max | % vVO2max |
|-----------|------------------------|----------|-----------|
| E (easy)  | Aerobic base           | 59–74    | 55–70     |
| M (marathon) | Marathon specific   | 75–84    | 73–84     |
| T (threshold / tempo) | Lactate clearance | 83–88  | 82–90     |
| I (interval / VO2max) | VO2max stimulus   | 95–100 | 95–100    |
| R (repetition)       | Speed / economy    | —       | 105–120   |

Interval work durations:

| Zone | Single rep duration | Session total at zone |
|------|---------------------|-----------------------|
| T    | 5–20 min            | 20–40 min             |
| I    | 3–5 min             | 6–12 min              |
| R    | 30–90 s             | 3–6 min               |

## RPE — Borg CR10

Use when no HR / pace data is available, and always as a sanity check.
Cited in all skills as "RPE X" referring to this scale.

| RPE | Feel |
|-----|------|
| 0   | Nothing |
| 1–2 | Very easy (can sing) |
| 3–4 | Easy (full conversation) |
| 5–6 | Moderate / comfortably hard |
| 7–8 | Hard (few words) |
| 9   | Very hard (single words) |
| 10  | Maximal |

## Running power — zones (Stryd model)

Only relevant for athletes with a power meter. Anchor on critical power (CP),
measured from a 3-min + 9-min test or equivalent.

| Zone | % CP    | Equivalent |
|------|---------|------------|
| 1    | <80     | Z1–Z2 HR   |
| 2    | 80–90   | Z2         |
| 3    | 90–100  | Z3         |
| 4    | 100–105 | Z4         |
| 5    | >105    | Z5         |

## Zone recalculation cadence

- After any field test or race.
- Every 6–8 weeks during a build phase.
- Whenever RHR shifts > 5 bpm sustained or perceived effort at a given pace
  drifts > 5%.

## Writing zones to `ATHLETE.md`

Store as an explicit block so every skill reads the same source of truth:

```markdown
## Zones (updated 2026-04-15)
- HRmax: 188 bpm (field test)
- HRrest: 48 bpm
- LTHR: 170 bpm (30-min TT)
- VDOT: 52 (from 10 km in 41:15)
- Pace Z1/E: 5:20–5:55 /km
- Pace Z2: 5:05–5:20 /km
- Pace Z3 / M: 4:40–4:50 /km
- Pace Z4 / T: 4:15–4:25 /km
- Pace Z5 / I: 3:45–3:55 /km
```
