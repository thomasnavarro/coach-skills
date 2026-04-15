---
description: Onboard a new athlete — produce or refresh ATHLETE.md via the intake questionnaire.
---

Run the [`athlete-profiling`](../../skills/athlete-profiling/SKILL.md)
skill, followed by [`fitness-assessment-and-zones`](../../skills/fitness-assessment-and-zones/SKILL.md)
if zones are missing or stale.

Before starting, check for an existing `ATHLETE.md` at:

1. `./ATHLETE.md`
2. `~/.local/share/coach-skills/ATHLETE.md`
3. `~/ATHLETE.md`

If one exists, load it and run an **update intake** — only re-ask fields
whose last-updated date is older than 6 months or whose value has
changed. Otherwise run the **full intake** using the template at
[`references/athlete-profile-template.md`](../../references/athlete-profile-template.md).

Deliverables:

- `ATHLETE.md` written and confirmed with the athlete.
- Zones either measured (with field-test source) or explicitly flagged
  as estimated, with a follow-up test scheduled.
- Named hand-off to the next skill based on intent (`/plan`,
  `/workout`, or a base-block if no race goal).
