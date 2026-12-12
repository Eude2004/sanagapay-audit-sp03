# Rapport d'audit Green IT — SanagaPay (SP-03)

**Master 1 KEYCE 2026-2027 · Cours Green IT, Evaris Fomekong**
**Dossier SP-03 · Groupe 3**

---

## Structure du rapport

| Fichier | Contenu | Statut |
|---|---|---|
| `00_synthese_dg.md` | Synthèse 1 page pour le DG | ✅ |
| `01_contexte_methodo.md` | Contexte, périmètre, méthode, hypothèses | ✅ |
| `02_volet1.md` | Volet 1 — Infrastructure et énergie (C1.1 à C1.8) | ✅ |
| `03_volet2.md` | Volet 2 — IA et données (C2.1 à C2.11) | ✅ |
| `04_volet3.md` | Volet 3 — Sécurité et durée de vie (C3.1 à C3.9) | ✅ |
| `05_volet4.md` | Volet 4 — Bilan, plan d'action, réponse DG | ✅ |
| `06_incoherences.md` | Incohérences relevées (I1 à I12) | ✅ |
| `07_plan_action.md` | Plan d'action priorisé (11 actions) | ✅ |
| `08_reponse_dg.md` | Réponse détaillée au DG (4 projets) | ✅ |

## Annexes

| Fichier | Contenu | Statut |
|---|---|---|
| `annexes/journal_audit.md` | Journal d'audit (à remplir) | ⚠️ À compléter |
| `annexes/declaration_ia.md` | Déclaration d'usage IA | ⚠️ À signer |
| `annexes/gabarit_p12.md` | Fiches de terrain (à remplir) | ⚠️ À compléter |
| `annexes/gabarit_releve_telephone.md` | Relevés téléphone (à remplir) | ⚠️ À compléter |

---

## Livrables techniques (déjà faits)

| Livrable | Statut |
|---|---|
| `src/hypotheses.py` | ✅ |
| `src/volet1_energie.py` | ✅ |
| `src/volet2_ia.py` | ✅ |
| `src/volet3_materiel.py` | ✅ |
| `src/volet4_bilan.py` | ✅ |
| `output/calculs.xlsx` (13 onglets) | ✅ |
| `tests/` (à écrire) | ⏳ À faire |

---

## Ce qu'il reste à faire

| Tâche | Priorité | Responsable |
|---|---|---|
| Remplir le journal d'audit (vrais noms) | Haute | Chef de groupe |
| Faire les fiches P12 (terrain) | Haute | Tous les membres |
| Faire les relevés téléphone | Haute | Tous les membres |
| Signer la déclaration IA | Moyenne | Tous les membres |
| Vérifier les sources Vérifié le 11/12/2026 | Haute | NDOKWOUH FLORES |
| Écrire les tests (`tests/test_calculs.py`) | Moyenne | NDOKWOUH FLORES |
| Préparer la soutenance (diapos + questions) | Haute | Chef de groupe |

---

## Conversions

```bash
# Markdown → PDF (via pandoc)
pandoc rapport/00_synthese_dg.md rapport/01_contexte_methodo.md \
       rapport/02_volet1.md rapport/03_volet2.md rapport/04_volet3.md \
       rapport/05_volet4.md rapport/06_incoherences.md rapport/07_plan_action.md \
       rapport/08_reponse_dg.md -o rapport_audit_SP-03.pdf

# Markdown → Word (via pandoc)
pandoc rapport/*.md -o rapport_audit_SP-03.docx