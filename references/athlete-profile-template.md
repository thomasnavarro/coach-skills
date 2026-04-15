# ATHLETE.md Template

Copy this into your working directory as `ATHLETE.md`. This is the **single
source of truth** for structural athlete data. Every skill reads from here.

Update it via `/intake` when demographics or zones change. Do not duplicate
this data elsewhere.

---

```markdown
# Athlete Profile — <First name>

<!-- Updated YYYY-MM-DD by /intake -->

## Demographics

- Name: <first name>
- Age: <years>
- Sex: <f/m/other>
- Height: <cm>
- Weight: <kg>   <!-- update max every 30 days, never pressure toward a number -->
- Location & elevation: <city, altitude in m>
- Climate: <temperate / hot / cold / variable>

## Training background

- Running since: <YYYY>
- Years consistent (>3 sessions/week): <n>
- Other sports history: <list>
- Typical weekly volume last 12 months: <km or hours>
- Highest sustained weekly volume ever: <km>

## Current phase

- Phase: <base / build / peak / taper / transition / return-to-run>
- Current week: <n> of <N> of <macrocycle name>
- Last race: <event — distance — date — finish time/position>

## Goals

### A-race
- Event: <name, distance, D+ if trail, date>
- Target: <finish time or placement>
- Priority: A

### B-races (prep)
- <list>

### C-races (tune-up / experience)
- <list>

## Zones (updated YYYY-MM-DD from <source: field test / race / estimate>)

- HRmax: <bpm>
- HRrest: <bpm>
- LTHR: <bpm>
- VDOT: <n> from <race — time>
- Pace Z1/E: <min:sec/km>–<min:sec/km>
- Pace Z2: <min:sec/km>–<min:sec/km>
- Pace Z3 / M: <min:sec/km>–<min:sec/km>
- Pace Z4 / T: <min:sec/km>–<min:sec/km>
- Pace Z5 / I: <min:sec/km>–<min:sec/km>
- Pace R: <min:sec/km>–<min:sec/km>
- Running power CP (if used): <W>

## Physical constraints

- Injury history: <list — year, diagnosis, status>
- Active niggles: <list>
- Mobility limits: <e.g. ankle dorsiflexion L/R>
- Foot type / shoe preference: <neutral / stability / zero-drop / max cush>
- Medical conditions relevant to training: <asthma, iron deficiency, etc.>
- Medications: <if relevant to training / racing>

## Lifestyle

- Sleep target: <h/night>, typical actual: <h/night>
- Work demands: <sedentary / on feet / shift work>
- Commute: <run-commute / walk / drive>
- Typical training time of day: <morning / lunch / evening>
- Stress level 1–10 baseline: <n>
- Alcohol: <drinks / week average>

## Nutrition

- Dietary preferences / restrictions: <vegan, gluten-free, etc.>
- Known food allergies: <list>
- In-session fuel preferences: <gels tolerated / solids / drinks>
- Caffeine sensitivity: <low / med / high>
- RED-S screening (last review YYYY-MM-DD): <ok / watch / refer>

## Equipment

- Primary shoes: <model, km on them>
- Rotation: <models>
- Trail shoes (if applicable): <model>
- GPS watch: <model>
- HR source: <chest strap / optical / both>
- Power meter: <model or none>

## Training preferences

- Sessions per week preferred: <n>
- Days / times typically unavailable: <list>
- Max long run time: <h>
- Cross-training access: <bike / pool / gym>
- Coach communication style: <direct / explanatory / data-heavy>
```

---

## Conventions

- **One line per field.** Makes diffing changes trivial.
- **Dates in ISO format** (`YYYY-MM-DD`).
- **SI units** unless the athlete explicitly prefers imperial.
- **Never store metrics you did not measure.** If the athlete hasn't done a
  field test, leave LTHR blank and note "estimated" in the zone block.
- **Mark the updated date and source** for each zone refresh so future skills
  can tell stale data from fresh.
