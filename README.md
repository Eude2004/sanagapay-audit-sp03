# Audit Green IT — SanagaPay (dossier SP-03)

Master 1 KEYCE 2026-2027 · cours Green IT, enseignant Evaris Fomekong.

## Contexte

SanagaPay est un établissement de paiement mobile fictif installé à Douala. Ce dépôt contient l'audit Green IT complet du dossier **SP-03** : mesure de l'empreinte, constats, bilan CO2e 2025, plan d'action.

## Structure

- `data/raw/` — pièces P01 à P13 (non publiées, confidentielles)
- `data/reference/` — référence commune et prompt d'audit
- `src/` — scripts Python (un par volet)
- `output/` — tableaux, figures, tableur `calculs.xlsx` généré
- `rapport/` — rapport d'audit en Markdown + annexes
- `tests/` — tests de contrôle des chiffres clés

## Reproductibilité

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows Git Bash
pip install -r requirements.txt
make all