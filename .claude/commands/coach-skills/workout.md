Prescris la session du jour.

> Si `coach-context.yaml` absent → lancer `/sync` d'abord.
> Si `PLAN.md` absent ou sans session planifiée → demander oralement : "Quel type de séance aujourd'hui ?"

1. Lis `coach-context.yaml` (compact) ou `ATHLETE.md` en fallback — zones, charge, sport, blessures.
2. Lis `PLAN.md` — phase en cours, session prévue aujourd'hui. Détecte le sport de la séance.
3. Vérifie la readiness (par ordre de priorité) :
   - **HRV** : si status `poor` ou valeur < baseline −10% → downgrade vers Z1-Z2. Si < baseline −20% → repos.
   - **Body Battery** matin < 25 → downgrade (Z1 seulement, 30 min max).
   - **ACWR EWMA** > 1.3 → propose un downgrade (voir downgrade table CLAUDE.md).
   - **Dernière séance qualité** < 72 h → pas de qualité (Z4-Z5) aujourd'hui.
   - **Blessure active** → adapte ou annule.
   - **Sommeil** < 5 h ou vie RPE ≥ 8 → downgrade vers 45 min Z2 + strides.
4. Active le module sport (TRAIL/VTT, RUNNING, VÉLO DE ROUTE) depuis CLAUDE.md.
5. Prescris avec le format **Fiche séance** (voir CLAUDE.md § Output formats) :
   - Champ Sport + Terrain
   - Warm-up / Main set / Cool-down
   - Zones HR depuis ATHLETE.md + RPE
   - Durée totale + DE km si trail/vtt/vélo
   - Cues terrain et fueling si > 75 min
6. Écris la fiche dans `sessions/fiches/SEANCE-YYYY-MM-DD-description.md` (kebab-case, description courte).
7. Mets à jour PLAN.md : session du jour = `prescribed` avec résumé.
