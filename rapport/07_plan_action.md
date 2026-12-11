# 7. Plan d'action priorisé

**Objectif** : proposer un plan d'action concret, chiffré et priorisé, avec pour chaque action :
- Le gain attendu (en tCO2e/an ou en €/an)
- Le coût (qualitatif, sauf mention contraire)
- La difficulté de mise en œuvre
- L'impact sur la sécurité
- L'impact sur la qualité de service
- L'échéance

**Règle de lecture** : les gains **ne s'additionnent pas**. Certains se recouvrent (par exemple, sortir les consultations de solde du modèle réduit déjà la charge des serveurs fraude, donc l'action climatisation a moins d'effet).

---

## 7.1 Vue d'ensemble des 11 actions

| # | Action | Gain/an | Coût | Difficulté | Sécurité | Échéance |
|---|---|---|---|---|---|---|
| 1 | Effacer disques et téléphones, filière agréée | Risque supprimé | Faible | Faible | **Forte amélioration** | **0-1 mois** |
| 2 | Revoir le traitement des alertes | Fraudes évitées | Moyen | Moyenne | À tester | **0-3 mois** |
| 3 | Smartphones 60 mois, réparer batterie/écran | **148 t** | Faible (économise achats) | Moyenne | Correctifs Android | Décider 2027 |
| 4 | Éteindre les 4 serveurs 2016 | Jusqu'à **5,2 t** | Nul | Faible | Moins de surface d'attaque | **0-1 mois** |
| 5 | Dev/test éteints hors heures ouvrées | 4,4 t | Nul | Faible | Aucun effet | **0-1 mois** |
| 6 | Réentraînement hebdo avec mesure | **2,1 t et 25 300 €** | Nul | Faible | Surveiller dérive | **0-1 mois** |
| 7 | Débogage désactivé, durée par type, sauvegardes 45 j | Stockage libéré | Faible | Moyenne | Vérifier légal, tester restauration | 1-6 mois |
| 8 | Yaoundé en veille tiède + exercice annuel | **6,6 t** | Faible | Moyenne | Reprise testée sous 4 h | 3-6 mois |
| 9 | Sortir les soldes du modèle | **≈ 2,8 t** | Faible | Moyenne | Garder contrôle d'accès | 3-6 mois |
| 10 | Clim : sous-compteur, allées chaudes/froides | **36,8 t** | Moyen | Moyenne | Surveiller températures | 6-18 mois |
| 11 | Groupe adapté à la charge réelle | **15,8 t** | Élevé | Élevée | Garder marge et redondance | 12-36 mois |

---

## 7.2 Détail des actions prioritaires (1 à 6)

### Action 1 — Effacer les disques et téléphones avant sortie

**Constat lié** : C3.4, C3.5, I4.

**Description** :
1. **Effacement certifié NIST SP 800-88** de tous les téléphones et serveurs retirés.
2. **Filière agréée** pour les DEEE (vérifier l'agrément du ferrailleur de Bonabéri).
3. **Réemploi** : reconditionnement des 80 % de téléphones qui fonctionnent encore.

**Gain** : risque de sécurité **supprimé** (fuite de données évitée). Pas de gain carbone direct, mais évite un incident potentiellement catastrophique.

**Coût** : faible (effacement logiciel gratuit, filière agréée à coût marginal).

**Difficulté** : faible (procédure standard).

**Sécurité** : **forte amélioration**. Les 25 021 téléphones et 40 serveurs non effacés représentent une bombe à retardement.

**Qualité de service** : aucune dégradation.

**Échéance** : **0-1 mois**.

**Indicateur de succès** : 100 % des équipements sortants effacés, attestation NIST SP 800-88, contrat signé avec filière agréée.

---

### Action 2 — Revoir le traitement des alertes

**Constat lié** : C2.7, C2.8, I8.

**Description** :
1. **Ne plus libérer sans contrôle** : une alerte non traitée doit rester bloquée (ou être escaladée).
2. **Prioriser les appels** : les alertes les plus graves (montants élevés, historique suspect) d'abord.
3. **Régler le seuil** : augmenter le seuil de déclenchement pour améliorer la précision, au prix d'une légère baisse du rappel.

**Gain** : fraudes évitées (chiffrage impossible sans données de fraude, mais l'enjeu est majeur).

**Coût** : moyen (formation du centre d'appels, ajustement du seuil).

**Difficulté** : moyenne (nécessite des tests avant déploiement).

**Sécurité** : **à tester avant déploiement**. Un mauvais réglage peut soit laisser passer des fraudes, soit bloquer des clients légitimes.

**Qualité de service** : amélioration (moins de clients rappelés à tort, ou rappelés plus vite).

**Échéance** : **0-3 mois**.

**Indicateur de succès** : précision > 20 %, rappel > 80 %, taux de rappel > 50 %.

---

### Action 3 — Smartphones 60 mois

**Constat lié** : C3.1, C3.2, C3.3.

**Description** :
1. **Allonger la durée de vie** de 36 à 60 mois.
2. **Réparer batterie et écran** avant de remplacer.
3. **Reconditionner** les téléphones retirés pour des usages secondaires.
4. **Maintenir les correctifs Android** jusqu'au bout (via le fabricant ou une ROM alternative).

**Gain** : **148 tCO2e/an** (réduction de 40 % de la fabrication annuelle).

**Coût** : faible (économise des achats de téléphones).

**Difficulté** : moyenne (nécessite un programme de réparation et de reconditionnement).

**Sécurité** : **exige des correctifs Android jusqu'au bout**. Un téléphone qui ne reçoit plus de mises à jour est une faille de sécurité.

**Qualité de service** : neutre à positif (les téléphones restent fonctionnels plus longtemps).

**Échéance** : **décider en 2027**, mettre en œuvre en 2028 (le parc actuel a 2 mois, pas d'urgence à court terme).

**Indicateur de succès** : durée de vie moyenne > 48 mois, taux de réparation > 50 %.

---

### Action 4 — Éteindre les 4 serveurs de 2016

**Constat lié** : C1.6, C1.7.

**Description** :
1. **Effacer** les disques (NIST SP 800-88).
2. **Éteindre** les serveurs DLA-SRV-28 à 31.
3. **Documenter** l'arrêt (inventaire mis à jour).

**Gain** : jusqu'à **5,2 tCO2e/an**.

**Coût** : nul.

**Difficulté** : faible (action technique simple).

**Sécurité** : **moins de surface d'attaque** (4 serveurs de moins à maintenir).

**Qualité de service** : aucun effet (ces serveurs sont à 1-2 % de CPU, ils ne servent plus à rien).

**Échéance** : **0-1 mois**.

**Indicateur de succès** : serveurs éteints et effacés, inventaire mis à jour.

---

### Action 5 — Dev/test éteints hors heures ouvrées

**Constat lié** : C1.6.

**Description** :
1. **Automatiser l'extinction** des 4 serveurs dev/test (DLA-SRV-24 à 27) la nuit et le week-end.
2. **Documenter** la procédure (démarrage automatique le matin).

**Gain** : **4,4 tCO2e/an** (économie de 60 % du temps de fonctionnement).

**Coût** : nul (script d'extinction).

**Difficulté** : faible (automatisation simple).

**Sécurité** : aucun effet sur la production.

**Qualité de service** : aucune dégradation (les développeurs peuvent démarrer les serveurs à la demande).

**Échéance** : **0-1 mois**.

**Indicateur de succès** : serveurs éteints entre 20h et 7h en semaine, tout le week-end.

---

### Action 6 — Réentraînement hebdomadaire

**Constat lié** : C2.1, C2.2, C2.3, I2.

**Description** :
1. **Désactiver** la tâche planifiée quotidienne.
2. **Programmer** le réentraînement chaque dimanche (comme annoncé dans P07).
3. **Mesurer le rappel** à chaque version.
4. **Déclencher un réentraînement supplémentaire** seulement si la dérive est mesurée (> 1 point de rappel).

**Gain** : **2,1 tCO2e/an et 25 300 €**.

**Coût** : nul.

**Difficulté** : faible (modification du cron/orchestrateur).

**Sécurité** : surveiller la dérive, relancer si besoin.

**Qualité de service** : neutre (le modèle reste performant).

**Échéance** : **0-1 mois**.

**Indicateur de succès** : 52 exécutions/an, mesure du rappel à chaque version.

---

## 7.3 Actions de moyen terme (7 à 9)

### Action 7 — Journaux et sauvegardes

**Constat lié** : C2.9, C2.10, C2.11, I3.

**Description** :
1. **Désactiver les journaux de débogage** en production (gain > 50 % du volume).
2. **Fixer une durée de conservation** par type de journal (application : 6 mois, sécurité : 1 an, conformité : 5 ans) [À SOURCER : vérifier la réglementation camerounaise].
3. **Appliquer réellement les 45 jours** de sauvegarde (ou une durée justifiée).
4. **Tester la restauration** avant de purger.

**Gain** : stockage libéré (jusqu'à 28 To/an pour les journaux, 391 To pour les sauvegardes).

**Coût** : faible.

**Difficulté** : moyenne (nécessite de vérifier la réglementation avant de purger).

**Sécurité** : vérifier la durée légale avant de purger, tester la restauration.

**Qualité de service** : neutre.

**Échéance** : **1-6 mois**.

**Indicateur de succès** : volume des journaux < 50 % du volume actuel, sauvegardes < 100 To, restauration testée.

---

### Action 8 — Yaoundé en veille tiède

**Constat lié** : C1.8.

**Description** :
1. **Éteindre les applications** à Yaoundé, garder la base répliquée (veille tiède).
2. **Exercice de bascule annuel** (le dernier date de 2022).
3. **Mesurer le temps de reprise réel** pour valider les 4 h acceptées.

**Gain** : **6,6 tCO2e/an**.

**Coût** : faible.

**Difficulté** : moyenne (nécessite une procédure de bascule testée).

**Sécurité** : reprise testée sous 4 h. **Ne pas fermer Yaoundé** : le régulateur exige un plan de continuité.

**Qualité de service** : neutre (le site reste disponible en cas de bascule).

**Échéance** : **3-6 mois**.

**Indicateur de succès** : exercice de bascule réussi en < 4 h, applications éteintes en veille tiède.

---

### Action 9 — Sortir les soldes du modèle

**Constat lié** : C2.5, C2.6, I7.

**Description** :
1. **Remplacer la notation** des consultations de solde par une **règle simple** (par exemple, pas de notation pour les soldes < 500 000 FCFA).
2. **Garder un contrôle d'accès** au compte (authentification, limitation de débit).

**Gain** : **≈ 2,8 tCO2e/an** (40,6 % de la notation en moins).

**Coût** : faible.

**Difficulté** : moyenne (nécessite de définir la règle simple et de la tester).

**Sécurité** : garder un contrôle d'accès au compte (ne pas supprimer toute sécurité).

**Qualité de service** : neutre (les soldes restent accessibles, juste non notés).

**Échéance** : **3-6 mois**.

**Indicateur de succès** : 0 % de soldes notés, aucune fraude détectée en hausse sur les soldes.

---

## 7.4 Actions de long terme (10 à 11)

### Action 10 — Climatisation

**Constat lié** : C1.2 (PUE 2,18).

**Description** :
1. **Installer un sous-compteur** pour mesurer la part de la climatisation.
2. **Mettre en place des allées chaudes et froides** (bonne pratique datacenter).
3. **Régler la consigne** à 24-25 °C (au lieu de 20-22 °C).
4. **Objectif : PUE 1,6** (au lieu de 2,18).

**Gain** : **36,8 tCO2e/an** (passage de 2,18 à 1,6).

**Coût** : moyen (sous-compteur, travaux, réglages).

**Difficulté** : moyenne (nécessite des travaux et une surveillance).

**Sécurité** : surveiller les températures (ne pas dégrader les conditions des serveurs).

**Qualité de service** : neutre.

**Échéance** : **6-18 mois**.

**Indicateur de succès** : PUE < 1,8 à 12 mois, < 1,6 à 24 mois.

---

### Action 11 — Groupe adapté à la charge réelle

**Constat lié** : C1.5 (charge 21 %).

**Description** :
1. **Mesurer la charge réelle** du groupe (sous-compteur, ou compteur horaire).
2. **Étudier le remplacement** par un groupe plus petit (par exemple 100 kVA au lieu de 250).
3. **Ou installer des batteries/solaire** pour éviter le fonctionnement à faible charge.

**Gain** : **15,8 tCO2e/an** (groupe mieux dimensionné, consommation spécifique réduite).

**Coût** : élevé (remplacement du groupe = investissement).

**Difficulté** : élevée (nécessite une étude technique).

**Sécurité** : garder une marge et la redondance (ne pas sous-dimensionner).

**Qualité de service** : neutre à positif (groupe mieux adapté = moins d'usure).

**Échéance** : **12-36 mois**.

**Indicateur de succès** : charge moyenne > 40 %, consommation spécifique < 0,3 L/kWh.

---

## 7.5 Gains cumulés par scénario

### Scénario 1 — Première année (actions 1, 4, 5, 6, 9)

| Action | Gain tCO2e/an | Gain €/an |
|---|---|---|
| 1. Effacement | 0 (sécurité) | 0 |
| 4. Serveurs 2016 | 5,2 | 0 |
| 5. Dev/test éteints | 4,4 | 0 |
| 6. Réentraînement hebdo | 2,1 | 25 300 |
| 9. Soldes hors modèle | 2,8 | 0 |
| **TOTAL** | **≈ 14,5 t** | **25 300 €** |

**Note** : les gains ne s'additionnent pas strictement. L'action 9 réduit la charge des serveurs fraude, ce qui réduit l'effet de l'action 5 sur ces serveurs (mais 5 concerne les serveurs dev/test, pas fraude). Le total réaliste est **12 à 15 t/an**.

### Scénario 2 — 2 ans (toutes les actions 1 à 9)

| Action | Gain cumulé |
|---|---|
| 1-6 (première année) | ≈ 15 t |
| 7 (journaux) | stockage libéré (pas de gain direct tCO2e) |
| 8 (Yaoundé) | 6,6 t |
| 9 (soldes) | 2,8 t |
| **TOTAL** | **≈ 24 t/an** |

### Scénario 3 — 3-5 ans (toutes les actions)

| Action | Gain |
|---|---|
| 1-9 | ≈ 24 t |
| 10 (clim) | 36,8 t |
| 11 (groupe) | 15,8 t |
| 3 (téléphones 60 mois) | 148 t |
| **TOTAL** | **≈ 225 t/an** |

**Note** : l'action 3 (téléphones 60 mois) est de loin **la plus efficace** (148 t/an), mais elle nécessite de **décider en 2027** et de **mettre en œuvre sur 5 ans**.

---

## 7.6 Les 3 actions à lancer en priorité

**Si le DG ne peut retenir que 3 actions, ce sont celles-ci** :

1. **Action 1 — Effacement et filière agréée** : risque de sécurité majeur supprimé, coût faible, 0-1 mois.
2. **Action 4 — Éteindre les 4 serveurs de 2016** : gain 5,2 t/an, coût nul, 0-1 mois.
3. **Action 6 — Réentraînement hebdomadaire** : gain 2,1 t/an et 25 300 €, coût nul, 0-1 mois.

**Ces 3 actions sont faisables en janvier 2027**, sans budget significatif, et rapportent **≈ 7,3 tCO2e et 25 300 €** la première année.

---

## 7.7 Tableau récapitulatif final

| Priorité | Action | Gain t/an | Coût | Difficulté | Sécurité | Échéance |
|---|---|---|---|---|---|---|
| **1** | Effacement + filière agréée | — | Faible | Faible | ⬆⬆⬆ | 0-1 mois |
| **2** | Alertes | — | Moyen | Moyenne | ⬆ | 0-3 mois |
| **3** | Téléphones 60 mois | 148 | Faible | Moyenne | ⬆ | 2027 |
| **4** | Serveurs 2016 | 5,2 | Nul | Faible | ⬆ | 0-1 mois |
| **5** | Dev/test nuit | 4,4 | Nul | Faible | = | 0-1 mois |
| **6** | Réentraînement hebdo | 2,1 | Nul | Faible | = | 0-1 mois |
| **7** | Journaux/sauvegardes | (stockage) | Faible | Moyenne | ⬆ | 1-6 mois |
| **8** | Yaoundé veille tiède | 6,6 | Faible | Moyenne | ⬆ | 3-6 mois |
| **9** | Soldes hors modèle | 2,8 | Faible | Moyenne | = | 3-6 mois |
| **10** | Climatisation | 36,8 | Moyen | Moyenne | = | 6-18 mois |
| **11** | Groupe adapté | 15,8 | Élevé | Élevée | = | 12-36 mois |

**Légende sécurité** :
- ⬆⬆⬆ : forte amélioration
- ⬆ : amélioration modérée
- = : neutre

---

## 7.8 Trois points à vérifier avant le rendu

1. **Le gain total de 225 t/an** (scénario 3) suppose que toutes les actions sont menées. Ne pas le présenter comme acquis.
2. **Le gain de 148 t/an** (téléphones 60 mois) est le plus incertain : il dépend du comportement des utilisateurs (réparation ou remplacement).
3. **Les coûts sont qualitatifs** : le dossier ne donne aucun prix, sauf la facture cloud (32 972 €). Pour un budget précis, demander des devis.

---

*Chapitre 7 — Plan d'action priorisé. Audit Green IT SanagaPay SP-03.*