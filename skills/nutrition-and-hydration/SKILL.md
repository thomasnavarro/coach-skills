---
name: nutrition-and-hydration
description: Use when designing daily fueling, race-day fueling, gut training, or screening for RED-S. Applies to all runners. For complex cases (disordered eating, chronic under-fueling, metabolic issues), delegate to the sports-nutritionist agent and refer to a registered dietitian and physician.
---

## Overview

Under-fueled running is slow running. Chronically under-fueled running is
broken-bone running. This skill prescribes daily carbs/protein/fats scaled
to training, in-race fueling with gut training, hydration targets, and
RED-S screening. It defers hard cases to clinicians — you are not a
dietitian.

## When to Use

Positive triggers:
- Daily fueling setup during intake or a new phase.
- Race-day fueling plan for any race ≥ 75 min.
- Gut training for longer races.
- Signs of under-fueling (chronic fatigue, poor adaptation, missed cycles,
  stress fracture history).

Skip when:
- Active eating-disorder diagnosis — defer to clinical team, coordinate
  with the treating dietitian.
- Medical conditions (diabetes, GI disease) where training nutrition
  interacts — defer to specialist physician.

Audience scaling:
- **Beginner** — focus on the pre-/mid-/post-run window; fueling habits;
  hydration cues.
- **Intermediate** — daily periodized intake, gels/drink mix.
- **Advanced** — full gut training, sodium per sweat test, multiple
  transporter carb sources, caffeine protocols.

## Process

1. **Pull baseline** from `ATHLETE.md`: weight, restrictions, allergies,
   tolerance, caffeine sensitivity, RED-S screening status.
2. **Compute daily macros** from training-day intensity using
   [`fueling-and-hydration-tables.md`](../../references/fueling-and-hydration-tables.md).
3. **Prescribe the pre / during / post structure** for the type of session
   ahead:
   - Pre: 1–1.5 g/kg carbs 1–3 h before.
   - During: based on duration (see reference).
   - Post: 1.0–1.2 g/kg carbs + 0.3 g/kg protein within 60 min.
4. **Gut-train for race fueling**. 8–12 week progression, +10–15 g/h every
   2 weeks. Use the exact products planned for race day.
5. **Hydration plan**. Run the sweat-rate test (once per season). Set
   fluid target = 80 % of sweat loss. Adjust for heat / humidity /
   altitude via `environmental-adaptation`.
6. **Sodium plan**. Categorize sweat (light/average/heavy) from salt crust
   visible on clothing; cross-check with cramping history.
7. **Caffeine plan** if used. 3–6 mg/kg 45–60 min before quality sessions /
   races. Cap at 9 mg/kg/day.
8. **Screen RED-S** every 6 months and whenever red flags arise.
9. **Persist** — write a short fueling template into the plan file so it
   isn't re-derived each session.

## Techniques & Patterns

### Daily fueling cheat table (reference lives in `fueling-and-hydration-tables.md`)

| Training day | g carbs/kg | Protein | Notes |
|--------------|-----------|---------|-------|
| Rest / recovery | 3–5 | 1.6 g/kg total | Don't "carb-deplete" into Z4 next day |
| Easy aerobic < 60 min | 5–7 | 1.6 g/kg | Normal plate |
| Moderate 60–120 min | 6–8 | 1.6–1.8 g/kg | Carbs around session |
| Hard / long 2–3 h | 8–10 | 1.6–1.8 g/kg | Pre-load + in-session + refuel |
| Ultra > 4 h | 10–12 | 1.8 g/kg | Frequent meals |

### In-race carb targets

| Duration | g carbs/h |
|----------|-----------|
| < 45 min | 0 (or mouth rinse) |
| 45–75 min | 20–30 |
| 1–2.5 h | 30–60 |
| 2.5–3.5 h | 60–90 (needs glucose:fructose 2:1) |
| > 3.5 h | 60–90 + 100–200 kcal solid/h |

### Gut training progression

| Week | Target g/h on long runs |
|------|-------------------------|
| 1–2 | 30 |
| 3–4 | 45 |
| 5–6 | 60 |
| 7–8 | 75 |
| 9–10 | 90 (if tolerated) |

Use the exact products planned for race day. Brief GI discomfort in weeks
1–2 is expected.

### Hydration — sweat-rate test

1. Weigh naked pre-run.
2. Run 60 min at Z2 with known ambient temp.
3. Track fluid intake in ml.
4. Weigh naked post-run, towel dried.
5. Sweat rate (L/h) = (ΔWeight kg + fluid L) / duration h.
6. Target intake: 80 % of sweat rate.

Typical range: 0.5–1.5 L/h. Repeat each season and in new climates.

### Sodium plan

| Sweat category | mg Na/h target | Practical products |
|----------------|-----------------|---------------------|
| Light (<500 mg/L) | 200–400 | Standard sports drink |
| Average (500–1000) | 400–700 | Electrolyte tab or stronger drink |
| Heavy (>1000) | 700–1500 | Dedicated electrolyte concentrate |

Heavy sweaters: pre-load 500–1000 mg Na over 2 h before hot races.

### Caffeine protocol

- Dose: 3–6 mg/kg 45–60 min pre-quality or race.
- In ultras: 1–2 mg/kg every 3–4 h, timed before low points.
- Cap: 9 mg/kg/day; day off before race optional (evidence mixed).
- Test caffeine in training — some athletes GI-distress or sleep-disrupt.

### Race-day template

```markdown
## Fueling — <race, YYYY-MM-DD>

### Day before
- Carbs: 8–10 g/kg
- Hydrate to pale-yellow urine
- Avoid novel foods
- Final meal: 3 h before dinner, carb-rich, low fiber

### Race morning
- T-3 h: 1.5–2 g/kg carbs (oats/bagel/white rice)
- T-60 min: 200 ml sports drink + half a gel (practiced)
- T-30 min: small sip, stay hydrated
- T-15 min: caffeine if using (3–6 mg/kg)

### During race (target: <g/h>)
- km X: gel + water
- km Y: gel + sports drink (2:1 glucose:fructose)
- ...

### Post race (first 60 min)
- 1.2 g/kg carbs + 0.3 g/kg protein
- Fluid 1.2–1.5 L per kg lost
- Sodium per cramping history
```

### Recovery "3 R"

- **Rehydrate**: 1.2–1.5 L per kg lost (weigh pre/post).
- **Refuel**: 1.0–1.2 g carbs/kg/h for first 2 h.
- **Rebuild**: 0.3–0.4 g protein/kg.

### RED-S screening

Two or more "yes" answers → escalate.

1. Amenorrhea / oligomenorrhea (females) in last 12 months?
2. Unintentional weight loss in 6 months?
3. Morning RHR below expected baseline?
4. Declining performance despite consistent training?
5. Chronic low mood / poor sleep?
6. ≥ 3 missed fueling windows per week around sessions?
7. History of stress fracture or recurrent injury?

Escalation = `sports-nutritionist` + refer to physician / registered
dietitian. Do **not** prescribe any caloric deficit while screening open.

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "I'll fuel more on race day than training" | Gut carb tolerance is trained. Day-of it's your ceiling, not higher. |
| "Carbs make me slow" | Carbs periodize: high on hard/long days, moderate on easy. Chronic low-carb blunts quality. |
| "Cutting weight for the race" | Deficits in the 4 weeks pre-race raise injury and impair glycogen storage. Fix body composition in base phase, not build. |
| "I feel fine without gels under 2 h" | You don't need them under ~75 min. Between 75 min and 2 h, 30 g/h improves outcomes measurably. |
| "One missed breakfast is nothing" | Over months, chronic under-fueling drives RED-S. Pattern matters. |

## Red Flags

- Missed cycles (females), unintentional weight loss, chronic fatigue —
  RED-S escalation.
- GI distress at < 45 g/h after 4+ weeks of gut training — switch product
  (glucose:fructose ratio, hydrogel), investigate fiber/FODMAP intake
  pre-session.
- Muscle cramps despite sodium: possible fatigue-driven, not sodium-driven;
  review pacing and fueling.
- Caffeine > 9 mg/kg/day, insomnia, palpitations — cycle off.
- Athlete "forgot to eat" after a long run — log it; if pattern, escalate.

## Verification

- Daily macros written to the athlete's plan for the current phase.
- Race-day fueling template in the plan file.
- Gut training schedule logged.
- Sweat-rate test result in `ATHLETE.md`.
- Sodium category set.
- RED-S screening dated in `ATHLETE.md`.
- Caffeine plan (if used) documented with doses and timing.
