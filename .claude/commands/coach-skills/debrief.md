Analyse ma dernière activité.

> Si `coach-context.yaml` absent ou vide → lancer `/sync` d'abord.
> Si `PLAN.md` absent → continuer sans comparaison planifié/réalisé, noter "séance non planifiée".

1. Lis `coach-context.yaml` (compact) ou `ATHLETE.md` en fallback → dernière entrée `recent_activities`.
2. Lis `PLAN.md` → session prévue correspondante (par date ou type).
3. Compare exécuté vs planifié :
   - Distance / durée vs plan
   - HR moyen vs zone cible (depuis ATHLETE.md zones)
   - D+ si trail/vtt — inclure **DE km** (Distance Équivalente = km + D+/100)
   - Cadence si disponible (`avg_cadence_spm`) — cible 170–180 spm course à pied
   - Distribution zones (`time_in_zones`) → calcule % Z1+Z2 / % Z3 / % Z4+Z5
     - Signal si > 25% Z3 (zone grise) ou < 60% Z1+Z2
4. Collecte le RPE athlète si non disponible : demande "RPE ressenti 30 min post-séance (1–10) ?"
   - Le RPE déclaré prime sur l'estimation HR pour le calcul sRPE.
   - Si RPE non fourni, utilise l'estimation HR comme fallback (noter dans débrief).
5. Produis le **Débrief** (voir CLAUDE.md § Output formats) :
   - Planned / Actual / Delta
   - DE comparée si trail/vtt
   - Distribution zones + polarisation (ok/nok)
   - sRPE = durée × RPE
   - Un insight actionable (pas un résumé — une leçon)
6. Écris le débrief dans `sessions/debriefs/YYYY-MM-DD-{activite}.md` (kebab-case).
7. Mets à jour PLAN.md : session = `done` avec résumé exécuté.
