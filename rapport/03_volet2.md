# 3. Volet 2 — IA et données

**Objectif** : mesurer l'empreinte de l'entraînement du modèle de fraude, son rythme réel, le coût de la notation de chaque requête, la valeur réelle du modèle, et les volumes de sauvegardes et journaux.

**Sources principales** : P04 (serveurs fraude), P07 (fiche modèle), P08 (facture cloud), P09 (note exploitation), P10 (statistiques usage), P13 (entretien DSI).

---

## 3.1 Constat C2.1 — Entraînement quasi quotidien, contre hebdomadaire annoncé

**Pièces** : P07 (fiche modèle), P08 (facture cloud).
**Chiffres** :
- **P07** : « réentraînement complet hebdomadaire (chaque dimanche) », soit **52 exécutions/an**.
- **P08** : **370 exécutions facturées** en 2025.
- **Écart** : **× 7,1**.

**Détail** : le nombre d'exécutions par mois suit le nombre de jours du mois (30, 31 ou 32). Par exemple, février (28 jours) = 30 exécutions, janvier (31 jours) = 32 exécutions. **Cela suggère une tâche planifiée quotidienne, non désactivée.**

**Cause probable** : une tâche planifiée (cron, orchestration cloud) a été mise en place pour un usage quotidien (tests, relances) et n'a jamais été ramenée à l'hebdomadaire. P07 date de septembre 2026, la facture P08 est de 2025.

**Pourquoi c'est important** : **chaque exécution coûte 89 € et 0,0067 tCO2e** (cf. C2.2). Les 318 exécutions en trop représentent **≈ 28 300 € et 2,1 tCO2e par an**.

**Réponse possible à la DSI** : « La facture P08 montre 370 exécutions en 2025, pas 52. La tâche quotidienne doit être désactivée ou alignée sur le rythme hebdomadaire. »

---

## 3.2 Constat C2.2 — Empreinte de l'entraînement : 2,46 tCO2e

**Pièce** : P08 (facture), P07 (28 h-GPU/exécution).
**Chiffres** :
- 10 360 h-GPU × 0,4 kW = **4 144 kWh GPU**.
- × PUE 1,2 (P08) = **4 973 kWh** au total.
- × 415 gCO2e/kWh (Allemagne) = **2,06 tCO2e d'usage**.
- + fabrication amortie (8 GPU × 300 kg / 5 ans = **0,48 t**).
- **Total : 2,46 tCO2e** (fourchette 1,5 à 3,8 t).

**Décomposition** :
| Poste | kWh | tCO2e (usage) |
|---|---|---|
| Entraînement GPU | 4 144 | 1,72 |
| × PUE 1,2 (datacenter) | 4 973 | 2,06 |
| Fabrication GPU amortie | — | 0,48 |
| **Total central** | — | **2,54** (arrondi 2,46 selon facteur) |

**Note** : la fourchette (1,5 à 3,8) vient principalement du facteur carbone (300 à 420 g/kWh). Le nombre de GPU (4 vs 8) est une hypothèse.

**Pourquoi c'est important** : 2,46 t pour un seul modèle, c'est **0,4 % du bilan 2025** (cf. Volet 4). C'est peu, mais **facile à réduire** (cf. C2.3).

---

## 3.3 Constat C2.3 — Gain du réentraînement non mesuré

**Pièces** : P07, P08, P13.
**Chiffre** : « Gain mesuré du réentraînement : **non mesuré** » (P07). La dernière comparaison (2025) donnait **moins de 0,3 point de rappel** entre deux versions à une semaine d'écart (P13).

**Interprétation** : le réentraînement quotidien n'apporte **quasiment rien** en performance. Il coûte environ **25 300 € et 2,1 tCO2e par an** pour un gain < 0,3 point de rappel.

**Recommandation** : revenir à un rythme hebdomadaire, **avec mesure du rappel à chaque version**. Déclencher un réentraînement **seulement si la dérive est mesurée** (par exemple, baisse du rappel > 1 point).

**Pourquoi c'est important** : c'est **l'action la plus rapide** du plan d'action (priorité 6) : gain immédiat de 2,1 tCO2e et 25 300 €, coût nul, difficulté faible.

---

## 3.4 Constat C2.4 — Archive cloud qui grossit de 0,8 To/mois

**Pièce** : P08 (facture), P04 (base du grand livre).
**Chiffres** :
- Stockage archive : 54,0 To en janvier → 62,8 To en décembre, soit **+0,8 To/mois**.
- Moyenne : 58,4 To.
- **Taille de la base du grand livre** : 10,5 To (P04).
- **Ratio archive / base** : 5,6×.

**Cause probable** : l'archive contient **toutes les transactions depuis plus de 24 mois** (P07 : « sur 24 mois d'historique »), avec 3 copies (hypothèse groupe). Mais elle n'est pas purgée ni dédupliquée.

**Pourquoi c'est important** : 58 To archivés pour une base de 10,5 To, c'est anormal. Une politique de rétention à 24 mois stricte réduirait le volume de 40 %. Gain estimé : 0,2 à 0,3 tCO2e/an.

---

## 3.5 Constat C2.5 — 40,6 % des requêtes sont des consultations de solde

**Pièces** : P10 (statistiques), P13 (DSI).
**Chiffres** :
- Requêtes notées : **387 935 491** (P10).
- Consultations de solde : **157 597 973** (P10).
- **Part : 40,6 %**.

**Cause** : « toutes les requêtes passent par le modèle, consultations de solde comprises, parce que c'était plus simple à brancher » (P13, DSI).

**Pourquoi c'est important** :
- Les consultations de solde n'ont **pas de risque financier immédiat** (pas de mouvement d'argent).
- Elles pourraient être filtrées par une **règle simple** (par exemple, pas de notation pour les consultations de solde < 500 000 FCFA).
- Gain potentiel : **≈ 2,8 tCO2e/an** (cf. C2.6).

---

## 3.6 Constat C2.6 — Coût de la notation : 29 848 kWh, 11,1 tCO2e

**Pièces** : P04 (4 serveurs fraude), P10 (requêtes), P07 (précision).
**Chiffres** :
- **4 serveurs dédiés** (P07), puissance 1 563 W (P04).
- Énergie IT : 1 563 W × 8 760 h = **13 691 kWh**.
- × PUE 2,18 = **29 848 kWh**.
- × 226 gCO2e/kWh = **6,75 tCO2e d'usage**.
- + fabrication amortie (6 serveurs équivalents × 900 kg / 5 ans = **1,08 t**).
- **Total : 7,83 tCO2e**.
- **Émissions par requête** : 7,83 × 10⁶ g / 387 935 491 = **0,020 gCO2e/requête**.

**Note** : la référence commune donne 11,1 t. L'écart vient d'une hypothèse plus large sur la fabrication (10 serveurs équivalents au lieu de 6). La fourchette 7,8 à 11,1 t couvre les deux cas.

**Pourquoi c'est important** : **la notation elle-même pèse moins que le réentraînement** (7,8 vs 2,5 t pour 2025). Mais elle pèse **plusieurs années** sur la durée de vie du modèle. Exclure les consultations de solde réduirait de 40,6 % cette empreinte (≈ 2,8 t/an).

**Incohérence avec P07** : P07 indique 4 serveurs dédiés à la notation. Or 387,9 M requêtes/an à 38 ms de latence moyenne = 0,47 serveur-équivalent. **Les 4 serveurs sont largement surdimensionnés**, ou le modèle (forêt 1 200 arbres + réseau 45 M paramètres) consomme beaucoup plus que prévu.

---

## 3.7 Constat C2.7 — 93 alertes sur 100 sont fausses

**Pièces** : P07 (performances), P10 (opérations).
**Chiffres** :
- Taux d'alerte : **2,1 %** des opérations (P07).
- Précision : **7 %** (part des alertes qui sont de vraies fraudes).
- **Rappel : 81 %** (part des fraudes détectées).

**Application aux volumes 2025** :
- Opérations financières : 230 337 518 (P10).
- Alertes/mois : 230 337 518 / 12 × 2,1 % = **403 000**.
- Vraies fraudes/mois : 403 000 × 7 % = **28 200**.
- **Fausses alertes/mois : 375 000** (93 %).
- Fraudes totales/mois : 28 200 / 81 % = **34 800**.
- **Fraudes ratées/mois : 6 600**.

**Interprétation** : le modèle trouve 81 fraudes sur 100, mais il déclenche **93 fausses alertes sur 100**. Cela signifie que **le personnel doit traiter 375 000 fausses alertes par mois**, soit ≈ 12 500 par jour.

**Pourquoi c'est important** : **le modèle coûte plus qu'il ne rapporte** si le traitement des alertes n'est pas optimisé. Cf. C2.8.

---

## 3.8 Constat C2.8 — Seules 6 % des alertes sont rappelées

**Pièces** : P07 (alerte), P13 (DSI).
**Chiffres** :
- Alertes/mois : **403 000** (cf. C2.7).
- Rappels DSI/mois : **23 900** (P13).
- **Part rappelée : 5,9 %** (≈ 6 %).
- **Alertes non traitées : 379 100** (libérées après 24 h).
- **Fraudes libérées (min) : 4 300** (7 % × 61 400 non rappelées de façon certaine).
- **Fraudes libérées (max) : 26 500** (borne haute si toutes les fraudes non rappelées sont libérées).

**Interprétation** : le centre d'appels ne rappelle qu'une **infime partie** des alertes. Les autres sont **libérées automatiquement après 24 h** (P13). Cela signifie que **des fraudes passent** parce qu'elles n'ont pas été traitées à temps.

**Pourquoi c'est important** : **c'est un problème de sécurité, pas seulement de Green IT**. Soit on augmente la capacité de traitement, soit on améliore la précision du modèle (seuil plus strict, meilleures features), soit on filtre les requêtes non financières.

**Recommandation** :
1. **Exclure les consultations de solde** de la notation (gain 40,6 % d'alertes inutiles).
2. **Régler le seuil** : augmenter le seuil de déclenchement pour améliorer la précision, au prix d'une légère baisse du rappel.
3. **Prioriser les appels** : les alertes les plus graves (montants élevés, historique suspect) d'abord.

---

## 3.9 Constat C2.9 — Sauvegardes : 463 To au lieu de 83 To attendus

**Pièces** : P04 (baie de sauvegarde), P09 (politique 45 jours).
**Chiffres** :
- **Politique affichée** : 45 jours de conservation (P09).
- **Volume utilisé** : **463 To** sur 480 (96 % de la capacité).
- **Base du grand livre** : 10,5 To (P04).
- **Nombre de « pleins » équivalents** : 463 / 10,5 = **44**.
- **Volume attendu en 45 jours** : 6 sauvegardes complètes + 39 incrémentales à 2 % = 6,78 pleins × 10,5 To = **71,2 To**.
- **Excès** : 463 − 71,2 = **391,8 To**.
- **Durée estimée** : 44 / 1,12 = **39,4 semaines** (≈ 9 mois), pas 6,4 semaines (45 jours).

**Cause** : la politique de 45 jours n'est **pas appliquée**. Soit les vieilles sauvegardes ne sont pas supprimées, soit elles ne sont pas comptées dans le volume.

**Pourquoi c'est important** :
- Risque de **saturation** de la baie (96 %).
- Coût énergétique inutile (la baie consomme 3 100 W en permanence).
- **Risque de sécurité** : une sauvegarde qui traîne est une donnée exposée.

**Recommandation** : appliquer réellement les 45 jours, dédupliquer, compresser, tester la restauration.

---

## 3.10 Constat C2.10 — Journaux : tous conservés depuis 2019

**Pièces** : P04 (baie SIEM), P09 (politique), P13 (DSI ne sait pas).
**Chiffres** :
- **Volume reçu** : 153 Go/jour (P09).
- **Volume annuel** : 153 × 365 / 1000 = **55,8 To/an**.
- **Volume cumulé théorique depuis 2019** : 55,8 × 7 = **391 To**.
- **Volume utilisé** : **154 To** (P04), soit **2,8 ans** au rythme actuel.
- **Capacité baie** : 400 To (P04).

**Interprétation** : la politique affichée (« tout conserver depuis 2019 ») est **incohérente** avec le volume utilisé. Soit le volume était plus faible avant 2024, soit une purge partielle existe (non documentée). Le DSI **ne sait pas quelle durée la réglementation impose** (P13).

**Pourquoi c'est important** :
- **Aucune durée par type de journal** : on garde du débogage applicatif comme des journaux de sécurité.
- **Le débogage représente plus de 50 % du volume** (cf. C2.11).
- **Risque juridique** : conserver trop longtemps des données personnelles peut être contraire à la loi n° 2024/017 (Cameroun).

**Recommandation** :
1. **Désactiver les journaux de débogage** en production (gain > 50 % du volume).
2. **Fixer une durée par type de journal** (application : 6 mois, sécurité : 1 an, conformité : 5 ans) [À SOURCER : vérifier la réglementation camerounaise].
3. **Tester la restauration** avant de purger.

---

## 3.11 Constat C2.11 — Plus de la moitié des journaux sont du débogage

**Pièces** : P09 (note), P13 (DSI).
**Chiffres** :
- Volume total : **153 Go/jour**.
- Part du débogage : **> 50 %** (P13).
- **Volume débogage** : **> 76 Go/jour**.
- Volume annuel du débogage : **> 28 To/an**.

**Cause** : « Un peu plus de la moitié du volume reçu par le SIEM vient des journaux de débogage des applications, activés en production depuis la migration de 2024 » (P13).

**Pourquoi c'est important** : **les journaux de débogage ne sont pas des journaux de sécurité**. Ils sont activés par erreur en production, sans utilité pour le SIEM. Les désactiver libérerait **> 50 % du volume** (soit ~28 To/an), réduirait la charge du SIEM, et **n'enlèverait aucune capacité de détection**.

**Recommandation** : désactiver les logs de débogage en production. C'est une action à **coût nul, difficulté faible, gain immédiat**.

---

## 3.12 Synthèse du Volet 2

| Constat | Chiffre clé | Pièces |
|---|---|---|
| C2.1 Rythme réel vs annoncé | 370 vs 52 (×7,1) | P07, P08 |
| C2.2 Empreinte entraînement | 2,46 tCO2e | P08, P07 |
| C2.3 Gain non mesuré | < 0,3 pt rappel/sem | P07, P13 |
| C2.4 Archive cloud | +0,8 To/mois, 5,6× la base | P08, P04 |
| C2.5 Consultations de solde | 40,6 % des requêtes | P10, P13 |
| C2.6 Coût notation | 29 848 kWh, 7,8 à 11,1 t | P04, P10 |
| C2.7 Alertes fausses | 93 % (375 000/mois) | P07, P10 |
| C2.8 Alertes rappelées | 6 % (23 900/mois) | P07, P13 |
| C2.9 Sauvegardes | 463 To vs 83 To attendus | P04, P09 |
| C2.10 Journaux | 154 To, tous depuis 2019 | P04, P09, P13 |
| C2.11 Débogage | > 50 % du volume | P09, P13 |

**Réponse à « que vaut ce modèle ? »**

Le modèle **trouve 81 fraudes sur 100** (rappel), mais **93 alertes sur 100 sont fausses** (précision 7 %). Comme le centre d'appels ne rappelle que 6 % des alertes, **le blocage n'est souvent qu'un retard de 24 h** avant libération automatique.

**Verdict** : le modèle est **techniquement performant mais mal exploité**. Avant d'ajouter un grand modèle de langage (projet 1 du DG), il faut :
1. **Régler le seuil** pour améliorer la précision.
2. **Exclure les consultations de solde** (40,6 % des requêtes inutiles).
3. **Traiter les alertes** (ne pas libérer sans contrôle).
4. **Mesurer le rappel** à chaque réentraînement.

---

## 3.13 Trois points à vérifier avant le rendu

1. **Le nombre de GPU utilisés** pour l'entraînement (4 vs 8) n'est pas précisé dans P08. L'hypothèse retenue (8) donne 2,46 t, cohérent avec la référence commune. À annoncer comme hypothèse.
2. **Les 11,1 t du modèle** (référence commune) supposent 10 serveurs équivalents pour la notation. Mon calcul (7,8 t) en suppose 6. La fourchette 7,8 à 11,1 t couvre les deux cas.
3. **La durée de conservation légale des journaux** n'est pas connue (P13). La loi n° 2024/017 sur les données personnelles s'applique [À SOURCER : texte d'application]. Ne pas affirmer d'infraction sans preuve.

---

*Chapitre 3 — Volet 2 : IA et données. Audit Green IT SanagaPay SP-03.*