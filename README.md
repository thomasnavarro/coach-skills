# coach-skills

Coach endurance IA piloté par les données Garmin Connect, intégré à Claude Code.
Il analyse la charge d'entraînement (ACWR EWMA), prescrit des séances selon les zones HR Karvonen, et produit des plans de course complets — trail, running, VTT, vélo de route.

## Démarrage rapide

### 1. Prérequis

- Python ≥ 3.11
- Claude Code CLI (`claude`)
- Montre Garmin avec Garmin Connect
- (Optionnel) compte Strava pour enrichir les activités

### 2. Installation

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env
# Remplir GARMIN_EMAIL et GARMIN_PASSWORD dans .env
```

### 3. Authentification Garmin (première fois)

```bash
.venv/bin/python3 scripts/garmin_auth.py
```

Les tokens sont sauvegardés dans `scripts/.garmin-tokens/` — à ne pas commiter.

### 4. (Optionnel) Authentification Strava

```bash
.venv/bin/python3 scripts/strava-auth.py
```

Crée `scripts/.strava-tokens.json`. Si absent, `/sync` fonctionne avec Garmin seul.

### 5. Premier sync

```bash
claude  # ouvrir Claude Code dans ce dossier
/sync
```

`/sync` exécute `garmin_sync.py --enrich-strava`, écrit `ATHLETE.md` + `coach-context.yaml`, et résume l'état de charge.

---

## Commandes

| Commande | Quand l'utiliser | Ce qu'elle produit |
|----------|-----------------|-------------------|
| `/sync` | Données > 48 h ou début de semaine | Résumé charge : ACWR EWMA, DE, distribution 80/20, wellness |
| `/check-in` | Bilan hebdo / readiness | Feu vert/jaune/rouge + ajustements `PLAN.md` |
| `/workout` | Avant une séance | Fiche séance (échauffement, travail, retour au calme, zones, ravitaillement) |
| `/debrief` | Après une séance | Analyse exécuté vs planifié, RPE, insight actionnable |
| `/race` | Course approche (J-21 à J-0) | `RACE-DAY.md` : allure, fueling, kit, mental, contingences |

---

## Architecture

### Flux de données

```
Garmin Connect ──→ garmin_sync.py ──→ ATHLETE.md (source de vérité)
Strava          ──→ (enrichissement)  coach-context.yaml (compact, session start)
                                              │
                              Claude Code (coach IA)
                                              │
                              PLAN.md · fiches séances · RACE-DAY.md
```

### Scripts

| Script | Rôle |
|--------|------|
| `scripts/garmin_auth.py` | Auth initiale Garmin → tokens dans `.garmin-tokens/` |
| `scripts/garmin_sync.py` | Pull Garmin (28 j par défaut) + `--enrich-strava` → écrit tous les fichiers de données |
| `scripts/strava-auth.py` | OAuth Strava → `.strava-tokens.json` |
| `scripts/strava_sync.py` | Enrichissement Strava des activités existantes |
| `scripts/compute_load.py` | Toute la maths : sRPE, ACWR EWMA, Distance Équivalente, zones Karvonen, distribution |
| `scripts/gpx_profile.py` | Analyse profil GPX (D+, D−, segments) pour préparation course |

### Fichiers de données

| Fichier | Rôle | Qui l'écrit |
|---------|------|-------------|
| `coach-context.yaml` | Snapshot compact (~400 tokens) : zones, charge, dernière activité, wellness | `garmin_sync.py` |
| `ATHLETE.md` | Profil complet + activités 28 j (YAML) + notes coach (markdown) | `garmin_sync.py` (YAML) · coach (notes) |
| `PLAN.md` | Phase d'entraînement, planning semaine, statut sessions | Coach uniquement |
| `RACE-DAY.md` | Plan race-day complet | `/race` |

> **Règle clé** : ne jamais éditer le YAML de `ATHLETE.md` à la main. Seul `garmin_sync.py` écrit les données structurées.

### Système de skills (Claude Code)

| Composant | Emplacement | Rôle |
|-----------|-------------|------|
| Meta-skill | `.claude/skills/using-coach-skills/` | Flowchart de découverte des commandes, chargé à chaque session |
| Commandes slash | `.claude/commands/coach-skills/` | Implémentation de `/sync`, `/workout`, `/debrief`, `/check-in`, `/race` |
| Hook de démarrage | `hooks/session-start.sh` | Injecte le meta-skill dans chaque nouvelle session Claude Code |
| Protocole coach | `CLAUDE.md` | Instructions complètes de l'agent : zones, ACWR, modules sport, templates séances |

---

## Métriques clés

### Distance Équivalente (DE) — Minetti 2002

Normalise la charge entre sports à dénivelé variable :

| Sport | Formule |
|-------|---------|
| Trail / VTT | `km + D+/100` |
| Vélo de route | `km/3 + D+/100` |
| Running (route/piste) | `km` |

### ACWR EWMA — Hulin 2016

Ratio charge aiguë (7 j) / charge chronique (28 j). Sweet spot : 0.8–1.3.
Au-delà de 1.3 : dégrader automatiquement. Au-delà de 1.5 : couper 30 %+.

### Distribution polarisée — Seiler 80/20

≥ 80 % du temps en Z1–Z2, ≤ 20 % en Z4–Z5, Z3 minimisée.

---

## Environnement

```
.env               → GARMIN_EMAIL, GARMIN_PASSWORD (ne pas commiter)
.venv/             → Python venv (ne pas commiter)
scripts/.garmin-tokens/   → tokens Garmin (ne pas commiter)
scripts/.strava-tokens.json → tokens Strava (ne pas commiter)
```

Tout est déjà listé dans `.gitignore`.

---

## Références scientifiques

- **Daniels** — allures (VDOT)
- **Seiler** — entraînement polarisé 80/20
- **Gabbett** — gestion de la charge (ACWR)
- **Jeukendrup** — nutrition à l'effort (ratio 2:1 glucose:fructose)
- **Pfitzinger** — périodisation
- **Friel** — zones LTHR
- **Minetti et al. 2002** — coût énergétique montée/descente → Distance Équivalente
- **Hulin et al. 2016** — ACWR EWMA
- **Noakes 2012** — hydratation à la soif
