---
name: using-coach-skills
description: Guide de découverte des commandes coaching. Utilise ce flowchart pour orienter l'athlète vers la bonne commande.
---

## Vue d'ensemble

coach-skills est un système de coaching endurance piloté par les données **Garmin Connect** (source principale) + Strava (enrichissement). Cinq commandes couvrent l'intégralité du cycle d'entraînement. Compatible trail, running, VTT, vélo de route.

## Flowchart de découverte

```
L'athlète arrive
    │
    ├── Données pas à jour / nouveau sync ? ──→ /sync
    ├── Quoi faire aujourd'hui ? ─────────────→ /workout
    ├── Comment s'est passée la séance ? ─────→ /debrief
    ├── Bilan de la semaine / readiness ? ────→ /check-in
    └── Course bientôt / plan race-day ? ─────→ /race
```

## Séquence type d'une semaine

```
1. /sync          → Synchroniser Garmin+Strava, mettre à jour ATHLETE.md + coach-context.yaml
2. /check-in      → ACWR EWMA + distribution 80/20 + wellness → readiness → ajuster PLAN.md
3. /workout       → Prescrire la session (sport détecté, wellness check)
4. /debrief       → Analyser la séance (DE, zones, RPE, insight)
5. /race          → Quand une course approche : plan complet race-day
```

## Règles de démarrage de session

1. **Lire `coach-context.yaml`** en premier (fichier compact ~400 tokens, généré par `/sync`).
   - Fallback : lire `ATHLETE.md` si `coach-context.yaml` absent ou trop ancien.
2. **Lire `PLAN.md`** pour la phase et le planning de la semaine.
3. Si `generated` dans `coach-context.yaml` > 48 h ou fichier absent → suggérer `/sync` d'abord.
4. Ne jamais inventer de métriques — tout vient de `coach-context.yaml` / `ATHLETE.md` ou de l'athlète.

## Référence rapide

| Besoin | Commande | Résumé |
|--------|----------|--------|
| Synchroniser données | `/sync` | Pull Garmin + Strava, calcule ACWR EWMA + DE, met à jour ATHLETE.md + coach-context.yaml |
| Session du jour | `/workout` | Wellness + ACWR readiness → prescrit avec zones HR + sport → fiche séance |
| Analyser une séance | `/debrief` | Exécuté vs planifié, DE, zones, RPE → insight actionable |
| Bilan hebdomadaire | `/check-in` | ACWR EWMA + DE + distribution 80/20 + wellness → green/yellow/red → ajuste PLAN.md |
| Plan de course | `/race` | Pacing, fueling (60-90g/h), kit, mental, contingencies → RACE-DAY.md |

## Fichiers clés

| Fichier | Rôle | Qui écrit |
|---------|------|-----------|
| `coach-context.yaml` | Contexte compact session start (~400 tokens) | `garmin_sync.py` |
| `ATHLETE.md` | Profil complet, zones, métriques, activités 28j | `garmin_sync.py` (YAML) + coach (notes) |
| `PLAN.md` | Phase, planning semaine, sessions structurées | Coach uniquement |
| `sessions/fiches/SEANCE-*.md` | Fiches de séance prescrites | `/workout` |
| `sessions/debriefs/YYYY-MM-DD-*.md` | Debriefs d'activités | `/debrief` |
| `sessions/debriefs/RACE-DAY-{name}.md` | Plan race-day complet | `/race` |
| `data/gpx/` | Fichiers GPX de parcours | Manuel |
| `CLAUDE.md` | Protocole coaching, modules sport, templates | Développeur |

## Sports supportés

Voir CLAUDE.md § Sports supportés pour les formules DE (Minetti) et la détection automatique.

## Garde-fous

- **ACWR EWMA > 1.3** → downgrade automatique, pas de nouvelle charge
- **HRV poor ou Body Battery < 25** → repos ou Z1 seulement
- **Douleur > 3/10** → référer kiné/médecin, pas de coaching
- **Données manquantes** → demander, ne pas deviner
- **Chaque session produit un artefact** (fiche séance, débrief, check-in, RACE-DAY.md)
