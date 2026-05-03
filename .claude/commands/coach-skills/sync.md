Synchronise les données Garmin Connect (source principale) + Strava (enrichissement) et met à jour ATHLETE.md + coach-context.yaml.

1. Exécute : `.venv/bin/python3 scripts/garmin_sync.py --enrich-strava`
   - Si erreur "No Garmin session found" → dire à l'athlète de lancer `.venv/bin/python3 scripts/garmin_auth.py`
   - Si erreur Strava → continuer avec Garmin seul (enrichissement optionnel)
2. Lis `coach-context.yaml` (généré automatiquement — version compacte optimisée).
3. Si `coach-context.yaml` absent ou incomplet, lis `ATHLETE.md` en fallback.
4. Donne un résumé :
   - Activités synchronisées : nombre + source (garmin / garmin+strava)
   - Volume semaine en cours : km + D+ + **DE km** (Distance Équivalente Minetti)
   - **ACWR EWMA** (méthode recommandée) + ACWR rolling en référence + interprétation
   - Distribution 7 jours : % Z1+Z2 / % Z3 (zone grise) / % Z4+Z5 — flag si < 75% facile
   - Dernière activité : date, type, distance, HR moyen, cadence si disponible
   - Wellness du jour si disponible : HRV status, Body Battery, sommeil (durée + score), stress moyen, FC repos
   - Alertes éventuelles :
     - ACWR > 1.3 → risque charge élevé
     - HRV status poor / body_battery < 25 → fatigue systémique
     - Distribution Z3 > 20% → trop de zone grise
     - Blessure active dans ATHLETE.md
