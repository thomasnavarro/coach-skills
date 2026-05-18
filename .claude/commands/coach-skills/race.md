Plan race-day complet.

1. Lis `coach-context.yaml` (compact) ou `ATHLETE.md` en fallback — profil, zones, sport, race target (distance, D+, date, objectif, estimation temps).
2. **Recherche web obligatoire** — avant de générer le plan :
   - Cherche le site officiel de la course (`race.name` dans coach-context.yaml).
   - Extrais les données officielles : ravitaillements (km, nom, contenu), barrières horaires (heure absolue + heure relative départ), heure de départ, profil altimétrique si dispo, règlement matériel obligatoire.
   - Si plusieurs formats/distances existent sur le site, sélectionne celui qui correspond à `race.distance_km`.
   - **Ne jamais inventer ou estimer des barrières.** Si le site ne les publie pas, indiquer explicitement "barrières non publiées" dans le plan.
3. Vérifie le contexte taper :
   - Consulte PLAN.md — quelle semaine taper ? Volume réalisé vs protocole (S-3/S-2/S-1/Race week) ?
   - Wellness du jour si disponible : HRV, Body Battery, sommeil — note dans le plan.
4. Active le **module sport** (TRAIL/VTT ou RUNNING) depuis CLAUDE.md — les stratégies pacing et fueling diffèrent.
5. Produis un plan race-day couvrant :

   **Pacing**
   - Stratégie effort-based (trail) ou allure-based (running) — voir CLAUDE.md § Race-day pacing.
   - Découpe le parcours en 4–5 sections avec effort cible par section.
   - Trail : power-hike dès > 15% de pente, Z2 strict km 1–15.
   - Estimation temps réaliste depuis ATHLETE.md (si présente).

   **Fueling**
   - Plan horaire : quoi / combien / quand (voir CLAUDE.md § Nutrition).
   - 60–90 g/h carbs si effort > 2h30 ; glucose:fructose 2:1 recommandé.
   - Na+ 300–600 mg/h, drink-to-thirst.
   - Carb-loading J-3 → J-0 si distance > 30 km (8–10 g/kg/j → 10–12 g/kg/j la veille).

   **Hydratation** : fréquence, quantité, électrolytes.

   **Kit** : checklist matériel obligatoire + recommandé pour la distance et le D+.

   **Warm-up** : protocole pré-course (timing, exercices, activation).

   **Mental** : découpage en sections, mantras, gestion des moments durs (km 30+).

   **Contingencies** : météo chaude/froide/pluie, GI distress, crampes, moral bas.

6. Écris le plan dans `sessions/debriefs/RACE-DAY-{name}.md`. Indiquer en tête de fichier la source des données officielles (URL + date de consultation).
