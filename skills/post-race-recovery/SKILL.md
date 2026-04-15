---
name: post-race-recovery
description: Use when guiding the return to training after an A-race or hard B-race (1–8 weeks), protecting against post-race injuries and illness, and debriefing the race for learning. Applies to all runners. Skip after C-races — normal microcycle resumes within 48 h.
---

## Overview

Most runners lose their next season by rushing back from the previous one.
Post-race tissue damage, immune suppression and mental fatigue require an
enforced recovery block. This skill defines the block by race distance,
runs the race debrief, and hands off to the next macrocycle only when
markers are clean.

## When to Use

Positive triggers:
- Athlete just finished an A or hard B race.
- `/debrief` invoked on a race instead of a training session.
- Race-week window closes; athlete asks "what now".

Skip when:
- C-race — resume microcycle within 48 h.
- DNF due to injury — route through `injury-prevention-and-rtr`.

Audience scaling:
- **Beginner** — longer enforced recovery; celebration framing.
- **Intermediate** — standard recovery matrix below.
- **Advanced** — faster return but with disciplined markers.

## Process

1. **First 48 h**: hydrate, refuel, sleep, no running.
2. **Debrief the race** at T+24–72 h while memory is fresh (see template).
3. **Set the recovery block length** by race distance (see matrix).
4. **Schedule the reverse-taper**: walking → easy cross-training → short
   jogs → short easy runs.
5. **Gate re-introduction of quality** on marker checks: HRV / RHR / RPE
   recovered; no niggles surviving into week 2.
6. **Extract 2–3 learnings** for the next plan.
7. **Handoff**: if a new A-race is already on the calendar, cue
   `goal-setting-and-race-targeting` to verify timeline; otherwise a 4–6
   week base block via `periodization-and-macrocycle`.

## Techniques & Patterns

### Enforced recovery by race

| Race | No-run days | Reverse-taper | Return-quality gate | Next A-race min-gap |
|------|-------------|---------------|----------------------|---------------------|
| 5 k | 1–2 | 5 days walk/jog | Day 7 | 4 weeks |
| 10 k | 2–3 | 7 days | Day 10 | 5–6 weeks |
| HM | 3–5 | 10 days | Day 14 | 8 weeks |
| Marathon | 5–7 | 14 days | Day 21 | 12 weeks |
| 50 km | 7–10 | 14 days | Day 21 | 10 weeks |
| 100 km / 100 mi | 14 | 21 days | Day 28+ | 16 weeks |
| UTMB-style | 21 | 28 days | Day 35+ | 20 weeks |

"Return-quality gate" = earliest day at which quality can be
re-introduced **if markers are clean**.

### Reverse-taper template (marathon example)

```
T+0: Race; walk 10 min, rehydrate, eat.
T+1–2: Walk 20–40 min only; sleep, hydrate, eat to appetite.
T+3–5: Light cross-training (bike easy 30 min) if desired; short walks.
T+6: First short jog 20 min Z1; abort at any discomfort.
T+7–10: 20–35 min Z1–Z2 runs, every other day.
T+11–14: 40–60 min Z2 runs, 3–4 per week; strides optional day 14.
T+15–21: Continue easy runs; one 60–75 min Z2 long run.
T+21: First quality — if markers clean (HRV within 5 % baseline, RHR
      back to baseline, no niggles, mood positive).
```

### Marker checks before quality

All must be true:

- HRV 7-day average within ±5 % of 30-day baseline.
- RHR within 3 bpm of baseline.
- No niggle present > 2 minutes into the run for 3 consecutive runs.
- Sleep averaged ≥ 7 h for the last 3 nights.
- Appetite back to normal; post-race weight rebound complete.

If any fail: extend recovery 3–7 days, retest.

### Post-race immunity window

First 3–5 days after an endurance race, URTI (upper-respiratory tract
infection) risk is elevated. Precautions:

- Avoid crowded indoor events.
- Extra vitamin C / zinc not proven; sleep is proven.
- Watch for sore throat / fever — if symptoms, full rest 48 h past last
  symptom.
- Travel home fast; long post-race travel under-fueled is a classic
  illness trigger.

### Race debrief template

```markdown
# Race debrief — <name>, YYYY-MM-DD

## Result
- Distance / D+ / conditions
- Time / place / ranking %
- Goal (A/B/C) achieved? Y/N

## Pacing
- Planned vs executed splits
- Where did it deviate? Why?

## Fueling
- Planned g/h vs actual
- GI issues? Aid-station misses?

## Physical
- What hurt and when?
- What felt strong?

## Mental
- Best moment / hardest moment
- Mental cue effectiveness

## Equipment
- What worked, what didn't

## Top 3 learnings
1.
2.
3.

## Next phase
- Enforced recovery until YYYY-MM-DD
- Next A-race (if any)
- First training block focus
```

### What to resist in the first 2 weeks

| Temptation | Why to resist |
|------------|---------------|
| "I feel fine, start quality early" | Muscle damage markers (CK) stay elevated 7–14 days post-marathon. Running quality early = micro-injury. |
| Signing up for revenge race | Recovery decisions should come after the emotional surge. Wait 10 days. |
| Changing shoes / gear radically | Mixed signals with recovery; wait for next base phase. |
| Diet overhaul / weight cut | Immune system and tissue repair need calories. Wait 4+ weeks. |
| Social drinking binge | 48 h alcohol-free minimum; ideally 7 days. |

### Post-ultra specifics

- Feet: inspect daily for 7 days; blister / nail care; shoes off as much
  as possible.
- Leg swelling: walking + elevation; DVT warning signs (unilateral calf
  pain, warmth, redness) → urgent physician.
- GI: normalize within 72 h; if not, clinician.
- Sleep may be disturbed for 3–5 nights; accept it.
- Mood: post-race blues common at day 5–10; plan a non-running activity.

### Bone/stress-injury screen

For any athlete finishing a marathon+ who had niggles in the build:
screen at T+7–14 with a single-leg hop and point-tenderness palpation of
tibia/fibula/metatarsals. Any positive → refer for imaging before quality
returns.

## Common Rationalizations

| Excuse | Rebuttal |
|---|---|
| "One easy run T+1 doesn't hurt" | Muscle damage is real for days; running when sore extends it. Walk is enough. |
| "I'll do doubles to catch up" | You did not "lose" anything; you spent a season's fitness into one day. Absorb and rebuild. |
| "Skip the debrief, I remember" | You won't at T+3 weeks. Write it within 72 h. |
| "Another race in 3 weeks" | That was a C-race by definition — no taper, no expectation. Re-label explicitly. |
| "My running partner bounced back" | Individual recovery varies 2–3x. Use markers, not social proof. |

## Red Flags

- Pain lingering > 14 days post-race — refer.
- URTI symptoms not resolving in 10 days.
- Calf swelling, unilateral, warm — DVT workup, urgent.
- Blood in urine / stool — medical referral.
- Mood drop > 2 weeks ("post-race blues" persisting) — consider mental
  training skill + therapist referral.
- RHR still +7 bpm at T+14 days — extend recovery, investigate illness.
- Refusing to take the enforced recovery block → coaching conversation.

## Verification

- Race debrief written (`debriefs/race-<name>-YYYY-MM-DD.md`).
- Enforced recovery block dates set per distance matrix.
- Reverse-taper in the calendar.
- Marker-check list scheduled at return-quality gate.
- Top-3 learnings extracted.
- Next-phase decision made (new goal or base block).
