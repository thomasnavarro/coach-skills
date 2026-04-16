# coach-skills

Personal running and trail coach — Strava-synced, data-driven, minimal.

Plugin Claude Code qui transforme Claude en coach trail/running basé sur
tes données réelles d'entraînement. Connecté à Strava, il calcule ta
charge (ACWR), prescrit des sessions adaptées à ta phase d'entraînement,
et produit des bilans hebdo et des plans race-day.

## Ce que ça fait

- **Sync Strava** — pull les 28 derniers jours d'activités, calcule
  sRPE, ACWR, volume hebdo, et met à jour `ATHLETE.md` automatiquement.
- **Prescription de sessions** — workout cards adaptées à la phase
  (base, build, taper…), avec check de readiness (ACWR, dernière
  activité, blessures).
- **Debriefs** — analyse post-activité : exécuté vs planifié, HR vs
  zone cible, insight actionable.
- **Bilans hebdo** — ACWR + volume + readiness → décision green/yellow/red.
- **Plan race-day** — pacing effort-based, fueling, kit, stratégie
  mentale, contingencies.

## Slash commands

| Command | Ce que ça fait |
|---------|---------------|
| `/sync` | Exécute `strava_sync.py`, résume les données mises à jour |
| `/workout` | Prescrit la session du jour (warm-up / main / cool-down) |
| `/debrief` | Analyse la dernière activité vs le plan |
| `/check-in` | Bilan hebdo : charge, readiness, décision |
| `/race` | Plan race-day complet → écrit `RACE-DAY.md` |

## Scripts

| Script | Rôle |
|--------|------|
| `scripts/strava-auth.py` | Setup OAuth Strava (une seule fois) |
| `scripts/strava_sync.py` | Pull activités → met à jour `ATHLETE.md` |
| `scripts/compute_load.py` | Module de calcul : sRPE, ACWR, volume, zones (importé par sync) |
| `scripts/gpx_profile.py` | Analyse un fichier GPX : profil altimétrique, segments, montées |

## Structure

```
coach-skills/
├── CLAUDE.md                  ← Persona coach + règles + protocoles
├── ATHLETE.md                 ← Profil + zones + charge (auto-updated par /sync)
├── PLAN.md                    ← Plan en cours (phase + semaine courante)
├── .claude-plugin/
│   └── plugin.json            ← Métadonnées plugin Claude Code
├── .claude/
│   └── commands/coach-skills/
│       ├── sync.md
│       ├── workout.md
│       ├── debrief.md
│       ├── check-in.md
│       └── race.md
├── scripts/
│   ├── strava-auth.py
│   ├── strava_sync.py
│   ├── compute_load.py
│   └── gpx_profile.py
└── docs/                      ← Spec et plan d'implémentation
```

## Setup

### 1. Cloner et installer

```bash
git clone <repo-url> ~/.claude/plugins/coach-skills
cd ~/.claude/plugins/coach-skills
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Connecter Strava

```bash
python scripts/strava-auth.py
```

Le script guide l'OAuth : créer une app sur strava.com/settings/api,
entrer client ID + secret, autoriser dans le navigateur. Les tokens
sont stockés dans `scripts/.strava-tokens.json` (gitignored).

### 3. Premier sync

Dans Claude Code, lancer `/sync` pour tirer les données Strava et
remplir `ATHLETE.md`. Ensuite `/check-in` pour le premier bilan.

## Philosophie

- **Données réelles, pas de théorie.** Tout chiffre vient de Strava
  (via les scripts) ou de l'athlète. Claude ne calcule pas et n'invente
  pas de métriques.
- **Calculs dans Python, coaching dans Claude.** ACWR, sRPE, zones
  sont calculés par du code. Claude interprète et prescrit.
- **Minimal.** Un CLAUDE.md, un ATHLETE.md, un PLAN.md, 5 commands,
  4 scripts. Pas de framework, pas de DB, pas de serveur.

## Licence

[MIT](LICENSE).
