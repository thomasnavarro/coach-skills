---
name: race-day-execution
description: Use when producing the race-day playbook in the final 72 h before a race — pacing plan, fueling plan, warm-up protocol, gear list, mental cues, and contingency rules. Applies to all runners. Skip for C-races — treat as a training session with race-day logistics.
---

## Overview

The race is lost on split 1 more often than it's won on split 42. This
skill produces the race-day playbook: pacing by terrain and HR, fueling
schedule at aid stations, kit list, warm-up protocol, mental cues and
contingencies. Everything should be written before the start so nothing
gets decided while oxygen-debt.

## When to Use

Positive triggers:
- A-race or B-race within 72 h.
- `/race` command invoked.
- Post-taper hand-off from `taper-and-peaking`.

Skip when:
- C-race — run it as a training day; pacing and fueling stay plan-standard.
- Athlete injured or ill — route to `goal-setting-and-race-targeting` for
  a defer / downgrade decision.

Audience scaling:
- **Beginner** — conservative pacing, finish mindset, simple gel count.
- **Intermediate** — target time with splits, practiced fueling schedule.
- **Advanced** — detailed splits, power/HR anchor, contingency tiers.

## Process

1. **Confirm the goal** — restate the target (finish / time / place) from
   `goal-setting-and-race-targeting`. Tier = A or B.
2. **Course recon** — distance, D+, terrain, aid-station locations,
   cutoffs, weather forecast, start altitude.
3. **Build the pacing plan** (see patterns): target pace or HR per km /
   checkpoint; consider terrain and wind.
4. **Build the fueling plan** — dose from
   [`fueling-and-hydration-tables.md`](../../references/fueling-and-hydration-tables.md);
   exact items, timing, location.
5. **Gear list** — race kit, drop bags, mandatory kit (trail — see
   [`trail-gear-checklist.md`](../../references/trail-gear-checklist.md)).
6. **Pre-race routine** — T-24 h through the start line, minute-level for
   T-90 min onward.
7. **Warm-up** — distance-specific protocol.
8. **Mental cues** — 3 anchors (pre-race, early race, mid-race low).
9. **Contingency rules** — heat, wind, cramps, GI, pace off, injury.
10. **Write `plans/race-<name>-YYYY-MM-DD.md`** and review with the
    athlete. Hand off to `post-race-recovery` for T+1.

## Techniques & Patterns

### Pacing strategies

| Distance | Default strategy |
|----------|------------------|
| 5 k | Even split / slight negative. First km no faster than goal pace. |
| 10 k | Even split. Target km 1 at goal pace +2–3 s/km. |
| HM | Even split, negative last 5 km if possible. |
| Marathon | Even split; do not bank time. Hit halfway 30–60 s slower than projected. |
| 50 km | Time + HR anchor; run by HR first half, pace second half. |
| 100 km | HR cap first 50 km; eat to race clock, not feel. |
| UTMB | Power-hike all grades > 15 % early; run descents within tolerance; HR cap Z2 first half. |

### Negative-split rule

For every race > 10 km: first half should be 1–3 % slower than second
half by plan. Most blow-ups are first-half optimism.

### Pacing by HR (trail / ultra)

- First 25 %: Z1–Z2 low-end; "conversational".
- 25–50 %: settle at Z2; RPE 4–5.
- 50–75 %: Z2–Z3 if feeling good.
- 75–100 %: let HR rise as it will; push within form.

### Fueling schedule (marathon template)

```
T-3h: 1.5–2 g/kg carbs breakfast.
T-60min: 200 ml sports drink + ½ gel.
T-30min: small sip.
T-15min: caffeine if using (3–6 mg/kg).
km 8: gel + water (25 g carbs)
km 16: gel + sports drink (25 + 15 = 40 g)
km 24: gel + water (25 g)
km 32: gel + sports drink + caffeine gel (25 + 15 = 40 g + caffeine)
km 38: gel if stomach OK; otherwise sip sports drink.
Target: ~60 g/h, rising to 75 g/h in final hour if trained.
```

### Aid-station routine (ultras)

1. 300 m out: plan aloud — refill X, eat Y, grab Z.
2. In: hand flasks first, drink while filling.
3. Solids 100–200 kcal salty + sweet.
4. Gear check — shell / headlamp if conditions shifting.
5. Out in 90 s (minor) / 4–6 min (major/drop bag).

### Warm-up protocol

| Race distance | Warm-up |
|---------------|---------|
| 5 k | 20 min Z2 + drills + 4 × 100 m strides at race pace; 5 min before start, 2 × 30 s pickups. |
| 10 k | 20 min Z2 + 4 strides; 3 min pre-start: 2 × 20 s at race pace. |
| HM | 10–15 min Z2 + 2 strides; finish WU 5 min pre-start. |
| Marathon | 5 min Z2 + 4 strides; or none — use first km easier. |
| 50 km+ | None; first km as WU. |

### Gear list (road marathon example)

- Race singlet, shorts, socks, shoes (≥ 80 km broken in).
- Bib pinned night before.
- Watch charged.
- Anti-chafe applied; sun cream.
- Pre-race throwaway layer for cold starts.
- 4–6 gels, stashed in pockets / belt.
- Hydration vest if needed (hot races, no aid stations).
- Contingency: tape for blisters, safety pins, painkillers per race rules.

### Pre-race T-24 h timeline

| Time | Action |
|------|--------|
| T-24 h | Last shake-out 20 min at easy; organize gear; bib pinned |
| T-20 h | Dinner: familiar carbs, low fiber, low fat, small portion |
| T-16 h | Hydrate to pale urine; stop 2 h before bed |
| T-12 h | Sleep; poor sleep is normal, don't spiral |
| T-3 h | Wake; breakfast 1.5–2 g/kg carbs |
| T-60 min | Sports drink + ½ gel; bathroom; warm-up clothes on |
| T-30 min | To start line |
| T-15 min | Caffeine, final sip, warm-up (if any) |
| T-0 | Race |

### Mental cues (pick 3)

- **Pre-race** — "I've done the work. My only job is to execute."
- **Early race anxiety** — "Settle. The plan is the plan."
- **Mid-race low** — chunking: "Next aid station. Next km. Next fuel."
- **Late-race hurt** — "This is what I trained for. Form first. Breathe.
  Count steps."
- **Trigger word** — single focus word picked days before (e.g.
  "smooth", "relax").

### Contingency rules

| Situation | Action |
|-----------|--------|
| First km 5+ s fast | Back off, do not compensate by slowing later; return to goal pace. |
| First 10 km 15+ s slow | Do not chase. Hold pace; assess at halfway. |
| Cramps in legs | Shorten stride, increase cadence, sodium + sip water; walk 60 s if needed. |
| GI distress | Stop fueling 20 min, sip water only, small sip ginger/cola if available; resume light intake. |
| Heat worse than forecast | Drop pace −4 to −8 % per env. skill; drink 150 ml every km; ice in cap. |
| Headwind > 20 km/h | +3–5 %/km sector; tuck behind others where possible. |
| Injury pain > 3/10 | Slow, evaluate at next aid; if worsening → DNF. No "gutting out" genuine injury in a training race. |
| Cut-off risk (ultras) | Power-hike more, run less; shift to survival pace; eat regardless. |

### Post-finish (handoff to post-race-recovery)

- 500 ml fluid in first 15 min; rehydrate to pale urine over 4 h.
- Carb + protein within 60 min (1.2 g/kg + 0.3 g/kg).
- Walk 10 min to ease HR; light stretch only if the athlete finds it
  helpful.
- No alcohol for 24 h.
- See `post-race-recovery`.

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "I feel great, go out hard" | Everyone feels great at km 1. Discipline = plan. |
| "Skip aid stations, I have gels" | Fluid loss cannot be made up later; always drink. |
| "Warm-up wastes energy for marathon" | For marathon yes, skip. For 5 k/10 k/HM a proper WU is worth ~5 s/km. |
| "Mental cues are fluff" | Nothing works during the km 35 wall except a pre-decided script. |
| "No contingency plan needed" | Unplanned decisions under oxygen debt are bad decisions. |

## Red Flags

- Athlete improvising goal the morning of the race.
- Novel gear / food / caffeine on race morning.
- No bathroom access in T-60 min window — plan.
- Weather forecast 24 h out not matched to kit / pacing — recompute.
- Over-the-counter medication for pain in last 3 days (NSAIDs can raise
  renal / GI risk in long events).
- Mid-race pain > 3/10 at multiple checkpoints — DNF over finishing injured.
- Athlete cannot name 3 contingencies before the race.

## Verification

- `plans/race-<name>-YYYY-MM-DD.md` written with: goal, splits, fueling
  schedule, kit list, warm-up, mental cues, contingencies.
- Pacing plan consistent with zones in `ATHLETE.md` and distance demands.
- Fueling plan gut-trained (no novel products).
- Kit list verified against race mandatory list (trail).
- Pre-race T-24 h timeline confirmed with athlete.
- `post-race-recovery` queued for T+0.
