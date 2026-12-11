# 2. Volet 1 — Infrastructure et énergie

**Objectif** : mesurer la puissance informatique de Douala, calculer le PUE réel, reconstituer la part du groupe électrogène, identifier les serveurs sous-utilisés, et évaluer le rôle réel du site de Yaoundé.

**Sources principales** : P02 (brochure), P04 (inventaire), P05 (compteurs), P06 (gazole), P13 (entretien DSI).

---

## 2.1 Constat C1.1 — Puissance informatique de Douala

**Pièce** : P04, onglets « Serveurs » et « Stockage et réseau ».
**Chiffre** : 31 serveurs (9 607 W) + 3 baies (2 400 + 3 100 + 2 600 = 8 100 W) + réseau 1 650 W = **19 357 W**, soit **19,4 kW**.
**Énergie annuelle** : 19 357 W × 8 760 h = **169 567 kWh/an** (hypothèse 24/7, H2 §1.4).

**Décomposition par rôle (Douala)** :

| Rôle | Nb serveurs | Puissance (W) | CPU moyen (%) |
|---|---|---|---|
| Grand livre | 4 | 1 611 | 60,0 |
| API et services clients | 6 | 2 023 | 41,5 |
| Passerelle USSD/SMS | 2 | 697 | 47,0 |
| Notation de la fraude | 4 | 1 563 | 55,8 |
| SIEM et collecte journaux | 3 | 980 | 40,3 |
| Sauvegarde | 2 | 600 | 30,0 |
| Informatique décisionnelle | 2 | 512 | 15,5 |
| Développement et tests | 4 | 887 | 7,5 |
| Ancienne plateforme (2016) | 4 | 734 | 1,5 |
| **TOTAL** | **31** | **9 607** | — |

**Cause** : SanagaPay exploite son propre datacenter, sans mutualisation avec d'autres entreprises. C'est un choix historique (P02), mais qui a un coût énergétique.

**Pourquoi c'est important** : cette puissance est la base du calcul du PUE. Sans elle, on ne peut pas mesurer l'efficacité de la salle.

---

## 2.2 Constat C1.2 — PUE réel de Douala : 2,18, pas 1,4

**Pièces** : P02 (déclaré 1,4), P04 (puissance IT), P05 (compteurs réseau), P06 (gazole), P13 (cuve pleine, pas de sous-compteur).
**Chiffre** : **PUE = 2,18** (fourchette 1,98 à 2,42).
**Déclaré** : 1,4 (P02).
**Écart** : **+56 %**.

**Méthode de calcul (7 étapes)** :

1. **Énergie IT** : 19 357 W × 8 760 h = 169 567 kWh.
2. **Compteur P05** : 306 781 kWh pour Douala (réseau uniquement). **Ne compte pas le groupe électrogène.**
3. **Gazole 2025** : total des bons P06 = 21 680 L (cuve pleine 1/1 et 31/12 selon P13).
4. **Équation du réseau** : `P × (8760 − H) = 306 781`, où P = puissance du bâtiment (kW) et H = heures de fonctionnement du groupe.
5. **Équation du gazole** : `(4,5 + 0,236 × P) × H = 21 680` (courbe linéarisée de P06 p.2).
6. **Résolution** : P = 42,2 kW, H = 1 498 h (soit 125 h/mois, cohérent avec les 112 à 132 h de P02). Énergie du groupe = 42,2 × 1 498 = **63 296 kWh**.
7. **PUE** = (306 781 + 63 296) / 169 567 = **2,18**.

**Variantes** :
- Sans le groupe : PUE = 306 781 / 169 567 = **1,81** (borne basse).
- Avec un gazole plus énergivore (+20 %) : PUE ≈ **2,42** (borne haute).

**Cause de l'écart avec 1,4** :
- Absence de sous-compteur (P13) : le compteur P05 inclut la climatisation et l'éclairage du local technique, qui ne sont pas de l'énergie IT.
- Climatisation de précision installée en 2019 (P02) mais peut-être mal réglée.
- Le groupe fonctionne à faible charge (cf. C1.5).

**Pourquoi c'est important** : un PUE de 2,18 signifie que **pour chaque kWh utile aux serveurs, 1,18 kWh est consommé par le refroidissement et les pertes**. C'est loin des meilleurs standards (1,2 à 1,4).

**Réponse possible à la DSI** : « Posez un sous-compteur un mois. Même sans compter le groupe, on obtient 1,81, loin de 1,4. »

---

## 2.3 Constat C1.3 — Électricité du groupe électrogène

**Pièces** : P05 (compteur réseau), P06 (bons + fiche), P13 (cuve pleine, charge non mesurée).
**Chiffre** : **63 296 kWh produits** par le groupe en 2025, soit **17,1 % de l'électricité totale de Douala** (63 296 / (306 781 + 63 296)).
**Heures de fonctionnement** : 1 498 h, soit **125 h/mois** (cohérent avec les 112-132 h annoncées dans P02).
**Énergie annuelle** : 63 296 kWh.

**Cause** : SanagaPay subit environ 1 500 h de coupure réseau par an, soit un taux de disponibilité réseau d'environ 83 % (7 262 h sur 8 760). C'est réaliste pour Douala.

**Pourquoi c'est important** : le groupe est une **source d'électricité carbonée majeure**, presque équivalente au réseau (cf. C1.4).

---

## 2.4 Constat C1.4 — Émissions du groupe : presque autant que le réseau

**Pièces** : P06 (gazole), P05 (compteur réseau).
**Chiffres** :
- **Groupe électrogène** : 21 680 L × 3,16 kgCO2e/L = **68,5 tCO2e** (fourchette 58,5 à 71,5 t).
- **Réseau Douala** : 306 781 kWh × 226 g/kWh = **69,3 tCO2e**.

**Écart** : le groupe pèse presque autant que le réseau, alors qu'il ne fournit que 17 % de l'électricité. **Un kWh de groupe émet 4,7 fois plus qu'un kWh de réseau** (3,16 kg/L × consommation spécifique ≈ 1,08 kg/kWh contre 0,226 kg/kWh).

**Contrôle croisé** : 1 300 g/kWh (cours diapo 18, groupe 15-35 kW) × 63 296 kWh = **82 t**, cohérent avec 68,5 t (le groupe de 250 kVA est plus efficace qu'un petit groupe).

**Pourquoi c'est important** : le groupe est **le premier poste d'émissions énergétiques**, avant même le réseau. Toute action sur le groupe a un effet immédiat.

---

## 2.5 Constat C1.5 — Groupe sous-chargé : 21 %, sous les 30 % recommandés

**Pièces** : P06 (fiche technique), P05 (compteur), P13 (charge non mesurée).
**Chiffre** : charge moyenne = 42,2 kW / 200 kW = **21,1 %**, sous les **30 % recommandés** par le constructeur (P06 p.2).

**Cause** : le groupe est dimensionné pour la puissance maximale (climatisation + serveurs + redondance), mais la charge réelle moyenne est faible. Le constructeur recommande de ne pas fonctionner durablement sous 30 % (usure accélérée, encrassement, mauvais rendement).

**Conséquences** :
- **Usure prématurée** : le moteur s'encrasse à faible charge.
- **Surconsommation** : le rendement (L/kWh) est mauvais à faible charge.
- **Émissions spécifiques élevées** : 1,08 kgCO2e/kWh contre 0,226 pour le réseau.

**Pourquoi c'est important** : un groupe mieux dimensionné (par exemple 100 kVA au lieu de 250) consommerait moins et durerait plus longtemps. Cf. plan d'action priorité 11.

---

## 2.6 Constat C1.6 — Serveurs sous-utilisés : 19 sur 41

**Pièce** : P04, onglet « Serveurs ».
**Chiffre** : **19 serveurs sur 41** ont un CPU moyen ≤ 10 % sur 30 jours (7 à Douala + 10 à Yaoundé + 2 décisionnels).
**Puissance cumulée** : environ **4 021 W** (hors Yaoundé).

**Décomposition** :
- 4 serveurs « ancienne plateforme » (2016) : CPU 1 à 2 %, 734 W, statut « à décommissionner » mais **toujours allumés**.
- 4 serveurs « dev/test » : CPU 4 à 10 %, 887 W. Éteignables la nuit.
- 2 serveurs « décisionnel » : CPU 10 et 21 %, 512 W. À mutualiser.
- 10 serveurs Yaoundé : CPU 4 à 9 %, 2 164 W (cf. C1.8).

**Cause** : absence de politique de décommissionnement et de green ops. Les serveurs restent allumés « au cas où ».

**Pourquoi c'est important** : éteindre les 4 serveurs de 2016 (après effacement certifié) économiserait **5,2 tCO2e/an** et réduirait la surface d'attaque (moins de machines à maintenir).

---

## 2.7 Constat C1.7 — 4 anciens serveurs de 2016 toujours allumés

**Pièce** : P04, onglet « Serveurs ».
**Chiffres** : 4 serveurs DLA-SRV-28 à DLA-SRV-31, achetés en 2016, CPU 1 à 2 %, **puissance cumulée 734 W**, statut « à décommissionner », mais **toujours en service**.
**Énergie annuelle** : 734 W × 8 760 h = **6 429 kWh/an** (IT), soit **14,0 tCO2e/an** avec PUE 2,18.

**Cause** : migration vers une nouvelle plateforme en 2024, mais les anciens serveurs n'ont pas été éteints. « À décommissionner » est un statut théorique, pas un fait.

**Pourquoi c'est important** : c'est l'action la plus simple et la plus rentable du plan d'action (priorité 4). Gain potentiel : 5,2 tCO2e/an, coût nul, délai 0-1 mois.

---

## 2.8 Constat C1.8 — Site de Yaoundé : copie à chaud jamais activée

**Pièces** : P04 (10 serveurs), P05 (compteur), P09 (jamais activé), P13 (dernier exercice 2022, 4 h de reprise acceptées).
**Chiffres** :
- **10 serveurs**, CPU 4 à 9 %, puissance 2 164 W.
- **Baie de réplique** (900 W) + réseau (1 100 W), soit **4 164 W** au total.
- **Énergie annuelle** : 4 164 W × 8 760 h = **36 477 kWh** (IT).
- **PUE Yaoundé** : 80 341 / 36 477 = **2,20**.
- **Émissions réseau Yaoundé** : 80 341 × 226 / 1000 = **18,2 tCO2e**.
- **Jamais activé en production** (P09).
- **Dernier exercice de bascule** : 2022 (P09), soit **4 ans sans test**.
- **Délai de reprise accepté** par le régulateur : **4 h** (P13).

**Cause** : SanagaPay maintient une réplique à chaud complète (10 serveurs qui font tourner toutes les applications en permanence), alors qu'une **veille tiède** (base répliquée, applications éteintes) suffirait pour un délai de 4 h. Les 10 serveurs consomment 36,5 MWh/an pour rien.

**Pourquoi c'est important** : passer en veille tiède économiserait environ **6,6 tCO2e/an** (réf. commune, plan d'action P8). **Il ne faut pas fermer Yaoundé** : le régulateur exige un plan de continuité. Mais on peut le **dimensionner** et le **tester**.

**Recommandation** :
1. Éteindre les applications, garder la base répliquée (veille tiède).
2. Faire un **exercice de bascule annuel** (le dernier date de 2022).
3. Mesurer le temps de reprise réel pour valider les 4 h acceptées.

---

## 2.9 Synthèse du Volet 1

| Constat | Chiffre clé | Pièces |
|---|---|---|
| C1.1 Puissance IT Douala | 19,4 kW, 169 567 kWh/an | P04 |
| C1.2 PUE réel Douala | **2,18** (vs 1,4 annoncé) | P02, P04, P05, P06, P13 |
| C1.3 Électricité groupe | 63 296 kWh, 17 % de Douala | P05, P06 |
| C1.4 Émissions groupe | 68,5 tCO2e (≈ réseau 69,3 t) | P06, P05 |
| C1.5 Charge groupe | 21,1 % (< 30 % recommandé) | P06 p.2 |
| C1.6 Serveurs ≤10 % CPU | 19 sur 41 | P04 |
| C1.7 Serveurs 2016 allumés | 4 (734 W, 5,2 t/an à gagner) | P04 |
| C1.8 Yaoundé | 80 341 kWh, 18,2 t, jamais activé | P04, P05, P09, P13 |

**Postes à agir en priorité (Volet 1)** :
1. **PUE** : sous-compteur, réglage clim, allées chaudes/froides (gain potentiel : 36,8 t/an).
2. **Groupe** : mesurer la charge, redimensionner (gain potentiel : 15,8 t/an).
3. **Serveurs 2016** : éteindre après effacement (gain potentiel : 5,2 t/an).
4. **Yaoundé** : veille tiède + exercice annuel (gain potentiel : 6,6 t/an).

---

## 2.10 Trois points à vérifier avant le rendu

1. **La courbe du groupe (P06 p.2)** est une donnée constructeur. La linéarisation `4,5 + 0,236 × P` est une approximation. Une lecture précise sur la courbe donnerait peut-être un P légèrement différent.
2. **La cuve de 2 000 L (P06 p.1)** est contredite par 4 bons qui dépassent cette capacité (2 060, 2 140, 2 020, 2 250 L). Cf. incohérence I5. La consommation de 21 680 L est une **borne haute** ; si on exclut la part au-delà de 2 000 L par livraison, on retire ≈ 470 L.
3. **La cuve pleine au 1/1 et 31/12 (P13)** est une déclaration non vérifiée. Si elle est fausse, la consommation réelle diffère. Marge d'une cuve (2 000 L ≈ 6,3 tCO2e).

---

*Chapitre 2 — Volet 1 : Infrastructure et énergie. Audit Green IT SanagaPay SP-03.*