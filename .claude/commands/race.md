---
description: Race-day execution plan — pacing, fueling, kit, warm-up, mental cues, contingencies.
---

Run [`race-day-execution`](../../skills/race-day-execution/SKILL.md) in
chain with
[`nutrition-and-hydration`](../../skills/nutrition-and-hydration/SKILL.md)
for the fueling block, and
[`environmental-adaptation`](../../skills/environmental-adaptation/SKILL.md)
if forecast conditions fall outside mild.

If the race is trail / mountain / ultra, verify the kit against
[`references/trail-gear-checklist.md`](../../references/trail-gear-checklist.md)
and reference
[`trail-specific-training`](../../skills/trail-specific-training/SKILL.md)
for pole deployment and aid-station routine.

Inputs to confirm:

- Race course (distance, D+, terrain, aid stations, cutoffs).
- Forecast (temperature, humidity, wind, precipitation).
- Goal tier (A or B) and target time / place.

Deliverables:

- `plans/race-<name>-YYYY-MM-DD.md` with:
  - Pacing plan (splits or HR by section).
  - Fueling schedule (aid by aid).
  - Kit list (verified mandatory).
  - Warm-up protocol.
  - 3 mental cues + 1 trigger word.
  - Contingency rules (heat, wind, cramps, GI, pace off, injury).
- Pre-race T-24 h timeline.
- Hand-off to `post-race-recovery` queued for T+0.
