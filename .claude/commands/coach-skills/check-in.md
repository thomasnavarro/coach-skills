Bilan hebdomadaire — charge, readiness, décision.

> Si `coach-context.yaml` absent → lancer `/sync` d'abord.
> Si `PLAN.md` absent → faire le bilan de charge seul, sans comparaison planifié/réalisé.

1. Lis `coach-context.yaml` (compact) ou `ATHLETE.md` en fallback — charge 28 jours, ACWR, volume semaine, activités récentes, wellness.
2. Lis `PLAN.md` — semaine courante (sessions done / skipped / planned).
3. Évalue dans cet ordre :

   **Charge objective**
   - ACWR EWMA (méthode recommandée) + ACWR rolling en référence — tendance (stable / hausse / baisse)
   - Volume réalisé vs prévu (km + D+ + **DE km**)

   **Distribution 80/20 (Seiler) — 28 derniers jours**
   - % Z1+Z2 (cible ≥ 80%) / % Z3 zone grise (cible ≤ 20%) / % Z4+Z5
   - Signal si Z3 > 20% → "trop de zone grise — prochaine séance qualité = Z4 ou Z2, pas Z3"
   - Signal si Z4+Z5 > 25% → "trop d'intensité — réduire quality prochaine semaine"

   **Wellness (si disponible dans ATHLETE.md)**
   - HRV status (balanced / unbalanced / poor) ou valeur vs baseline
   - Body Battery matin, score sommeil, FC repos
   - Stress moyen Garmin
   - 2+ signaux négatifs → dégrade le readiness même si ACWR vert

   **Signaux subjectifs** si mentionnés par l'athlète (fatigue, douleur, vie stressante)

4. Décision : **green** (proceed) / **yellow** (downgrade prochaine qualité) / **red** (repos).
5. Produis le **Check-in** (voir CLAUDE.md § Output formats).
6. Ajuste PLAN.md si décision ≠ green : modifier la prochaine session de qualité.
