# Common Running Injuries

Reference table for the most frequent running injuries, their red flags, and
the return-to-run (RTR) progression. Used by
[`injury-prevention-and-rtr`](../skills/injury-prevention-and-rtr/SKILL.md)
and the [`physiotherapist`](../agents/physiotherapist.md) agent.

> **The coach is not a clinician.** For any injury lasting >72 h, pain >3/10
> during running, visible swelling, sudden sharp pain, bruising, fever, or
> suspected stress fracture — refer to a qualified sports physiotherapist
> or physician. The tables below guide triage and conservative return, not
> diagnosis.

## Triage — stop-light rules

| Light | Pain level during run | Post-run | Action |
|-------|----------------------|----------|--------|
| 🟢 Green | 0–2/10, no limp, no gait change | Gone within 24 h | Continue planned training, monitor |
| 🟡 Yellow | 2–3/10, no gait change | Lingers 24–48 h, improves | Reduce volume 30%, swap 1 run for cross-training, reassess in 48 h |
| 🔴 Red | >3/10, sharp, new, altered gait, swelling | >72 h, worsens, bilateral HR asymmetry | Stop running. Refer to physio. Start RTR only after clearance |

## Top 10 running injuries

### 1. Patellofemoral pain syndrome ("runner's knee")

- **Site** — anterior knee, around/behind patella.
- **Pattern** — hills, stairs, prolonged sitting ("theater sign").
- **Common drivers** — weak glute medius, hip drop, excessive downhill volume.
- **Prehab** — hip abductor strength, cadence check (<170 spm is a flag).

### 2. Iliotibial band syndrome (ITBS)

- **Site** — lateral knee, sharp at ~10–15 min into a run.
- **Pattern** — worse downhill, cambered roads, long runs.
- **Common drivers** — weak gluteus medius, overstriding, sudden mileage jump.
- **Prehab** — single-leg squats, side-plank leg raises, cadence 175+ spm.

### 3. Medial tibial stress syndrome ("shin splints")

- **Site** — medial tibia, distal 2/3.
- **Pattern** — diffuse ache, worsens with mileage; point tenderness is a
  red flag for stress fracture — refer immediately.
- **Common drivers** — abrupt volume increase, hard surfaces, overstriding,
  low cadence.

### 4. Tibial stress fracture

- **Site** — any tibial location, focal tenderness (< 2-finger width).
- **Red flags** — pain at rest, pain hopping on one leg, night pain.
- **Action** — **stop running, image (MRI), refer**. RTR requires physician
  clearance. Do not "push through".
- **RED-S link** — screen for under-fueling, amenorrhea, low bone mineral
  density (see `nutrition-and-hydration`).

### 5. Achilles tendinopathy

- **Site** — mid-portion (2–6 cm above insertion) most common; insertional
  at calcaneus is slower to heal.
- **Pattern** — morning stiffness first 5–10 min, warms up, returns after.
- **Prehab / rehab** — heavy slow resistance calf raises (Alfredson protocol:
  3×15 eccentric, 2×/day, 12 weeks). Do not stretch acutely.
- **Modifier** — insertional variants dislike heel drop — do raises from flat
  ground, not off a step.

### 6. Plantar fasciitis / plantar fasciopathy

- **Site** — medial heel, proximal plantar fascia.
- **Pattern** — first steps in the morning, eases, returns after long days.
- **Rehab** — high-load calf and plantar fascia strengthening (towel-roll
  under toes, heavy slow calf raises), arch-support only as bridging.

### 7. Hamstring tendinopathy (high / proximal)

- **Site** — ischial tuberosity or mid-belly.
- **Pattern** — speedwork, hills, sitting on hard chairs.
- **Rehab** — isometric holds → heavy slow resistance (Romanian deadlifts,
  Nordic curls).

### 8. Hip labral / FAI-related pain

- **Site** — anterior groin, C-sign (patient cups lateral hip).
- **Red flags** — clicking, locking, loss of internal rotation.
- **Action** — refer for imaging; do not self-treat.

### 9. Posterior tibial tendinopathy

- **Site** — medial ankle / arch.
- **Pattern** — arch collapse on single-leg balance; painful heel raises.
- **Rehab** — single-leg heel raises with towel under ball of foot (arch
  lifted), foot intrinsics, tibialis posterior strengthening.

### 10. Peroneal tendinopathy

- **Site** — lateral ankle, posterior to fibula.
- **Pattern** — trail running on cambered / technical terrain, ankle sprains.
- **Rehab** — eversion with band, single-leg balance.

## Generic return-to-run (RTR) progression

Use after the all-clear from a physiotherapist, or for grade-1 soft-tissue
issues where the stop-light is firmly green.

```
W1: Walk 30 min × 4 days. Zero pain.
W2: Walk 4 min / jog 1 min × 8. 3 sessions. Pain ≤ 1/10 and gone within 1 h.
W3: Walk 3 / jog 2 × 8. 3 sessions.
W4: Walk 2 / jog 3 × 8. 3 sessions.
W5: Walk 1 / jog 4 × 8. 3 sessions.
W6: Continuous easy run 25–30 min. 3 sessions.
W7: Resume structured easy running. No quality yet.
W8+: Reintroduce one quality session per week at 50% usual volume, add
     10% per week.
```

Rules during RTR:

1. If pain rises above baseline on any run — drop back one week.
2. Minimum 48 h between runs.
3. Cross-training (bike, pool run, elliptical) to maintain aerobic base.
4. Strength work 2×/week (see `strength-and-conditioning`).

## RED-S / bone health screening (key questions)

If the athlete presents with a stress fracture, recurrent soft-tissue
injuries, chronic fatigue, or disordered training — ask:

- Amenorrhea / oligomenorrhea (females): how many periods in the last 12 months?
- Morning RHR below baseline?
- Unintentional weight loss in last 6 months?
- Low mood, poor sleep, declining performance?
- ≥ 3 fueling windows missed around sessions per week?

Two or more "yes" answers → delegate to `sports-nutritionist` + refer to a
physician / registered dietitian.
