
Avec :
- **E** : énergie consommée (kWh)
- **I** : intensité carbone (kgCO2e/kWh)
- **M** : fabrication amortie (kgCO2e)
- **R** : unité fonctionnelle = une opération financière

Le nombre d'opérations financières 2025 est de **230 337 518** (P10).

### 5.1.2 Tableau du bilan

| Poste | Bas (t) | Central (t) | Haut (t) | Part % | Source |
|---|---|---|---|---|---|
| Réseau Douala | 66,3 | **69,3** | 89,0 | 12,1 % | P05 |
| Groupe électrogène | 58,5 | **68,5** | 71,5 | 11,9 % | P06 |
| Réseau Yaoundé | 17,4 | **18,2** | 23,3 | 3,2 % | P05 |
| Cloud entraînement | 1,5 | **2,5** | 3,8 | 0,4 % | P08 |
| Cloud archives | 0,2 | **0,4** | 0,8 | 0,1 % | P08 |
| Fabrication smartphones | 242,8 | **350,0** | 441,4 | 61,0 % | P04 |
| Fabrication TPE | 15,2 | **30,1** | 34,2 | 5,2 % | P04 |
| Recharge smartphones + TPE | 22,1 | **25,2** | 35,6 | 4,4 % | Hypothèse |
| Fabrication serveurs | 4,1 | **7,4** | 17,1 | 1,3 % | P04 + Boavizta |
| Fabrication baies et réseau | 1,2 | **2,2** | 5,0 | 0,4 % | P04 + Boavizta |
| **TOTAL** | **365** | **574** | **674** | **100 %** | — |
| **gCO2e / opération** | **1,58** | **2,49** | **2,93** | — | 230,3 M ops |

**Écart avec la référence commune** : 574 t vs 573 t. L'écart (+1 t, soit +0,17 %) est négligeable. Il provient d'une hypothèse légèrement différente sur la recharge et la fabrication des baies.

**Décomposition énergie + cloud** : 159 t (central), soit **27,7 %** du bilan.

### 5.1.3 Top 3 des postes

1. **Fabrication des smartphones** : 350 t (**61 %**) — premier poste de très loin.
2. **Réseau Douala** : 69,3 t (12,1 %).
3. **Groupe électrogène** : 68,5 t (11,9 %).

**Le cloud pèse moins de 1 % du bilan** (2,5 + 0,4 = 2,9 t), ce qui **contredit l'intuition du DSI** (P13 : « concentrez-vous sur le cloud, qui coûte cher »).

### 5.1.4 Marge d'incertitude

La fourchette **365 à 674 t** (central 574 t) reflète les incertitudes sur :

| Facteur | Impact | Justification |
|---|---|---|
| Fabrication smartphone (40 à 90 kg) | **± 200 t** | Facteur Boavizta/impactco2 |
| Gazole (2,7 à 3,3 kg/L) | ± 13 t | ADEME ±10 % |
| Réseau Cameroun (216 à 290 g/kWh) | ± 22 t | Ember |
| Fabrication serveur (460 à 2 087 kg) | ± 13 t | Boavizta |
| Recharge (5 à 10 kWh/terminal) | ± 13 t | Hypothèse |

**L'incertitude dominante** est **la fabrication des smartphones** : c'est aussi le premier poste. **Toute action sur la durée de vie des téléphones est donc la plus efficace ET la plus incertaine.**

### 5.1.5 Périmètre et exclusions

**Exclus du bilan** (mentionnés qualitativement) :
- Réseaux des opérateurs télécoms (USSD, SMS : 2,3 SMS/opération, soit ≈ 530 M SMS/an).
- Téléphones des clients (hors périmètre P01).
- Bureaux, déplacements, transport.
- Fin de vie détaillée.
- **Obsolescence induite par la v5** (963 à 2 889 t, hors périmètre, cf. C3.8).

---

## 5.2 Plan d'action priorisé

### 5.2.1 Les 11 actions

| # | Action | Gain/an | Coût | Difficulté | Sécurité et qualité de service | Quand |
|---|---|---|---|---|---|---|
| **1** | Effacer disques/téléphones avant sortie, filière agréée | Risque supprimé | Faible | Faible | **Forte amélioration** | **0-1 mois** |
| **2** | Revoir alertes : ne plus libérer sans contrôle, prioriser appels, régler seuil | Fraudes évitées | Moyen | Moyenne | À tester avant déploiement | **0-3 mois** |
| **3** | Smartphones 60 mois, réparer batterie/écran, reconditionner | **148 t/an** | Faible (économise achats) | Moyenne | Correctifs Android jusqu'au bout | Décider 2027 |
| **4** | Éteindre les 4 anciens serveurs 2016 (après effacement) | Jusqu'à **5,2 t/an** | Nul | Faible | Moins de surface d'attaque | **0-1 mois** |
| **5** | Dev/test éteints hors heures ouvrées | 4,4 t/an | Nul | Faible | Aucun effet production | **0-1 mois** |
| **6** | Réentraînement hebdo, avec mesure du rappel | **2,1 t/an et 25 300 €** | Nul | Faible | Surveiller dérive | **0-1 mois** |
| **7** | Débogage désactivé, durée par type de journal, sauvegardes 45 j | Stockage libéré | Faible | Moyenne | Vérifier légal, tester restauration | 1-6 mois |
| **8** | Yaoundé en veille tiède + exercice annuel | **6,6 t/an** | Faible | Moyenne | Reprise testée sous 4 h | 3-6 mois |
| **9** | Sortir les consultations de solde du modèle | **≈ 2,8 t/an** | Faible | Moyenne | Garder contrôle d'accès | 3-6 mois |
| **10** | Clim : sous-compteur, allées chaudes/froides, PUE 1,6 | **36,8 t/an** | Moyen | Moyenne | Surveiller températures | 6-18 mois |
| **11** | Groupe adapté à la charge réelle | **15,8 t/an** | Élevé | Élevée | Garder marge et redondance | 12-36 mois |

**Les gains ne s'additionnent pas** : certains se recouvrent (par exemple, sortir les soldes du modèle réduit déjà la charge des serveurs fraude, ce qui réduit aussi l'effet de l'action 10). Le total **réalisable la première année** est estimé à **≈ 40 à 60 t** (actions 1, 4, 5, 6, 9).

### 5.2.2 Les 3 actions immédiates (0-3 mois, coût faible)

1. **Effacer les disques et téléphones avant sortie** (priorité 1) : risque de sécurité majeur supprimé, coût faible.
2. **Éteindre les 4 anciens serveurs de 2016** (priorité 4) : gain 5,2 t/an, coût nul.
3. **Réentraînement hebdomadaire** (priorité 6) : gain 2,1 t/an et 25 300 €, coût nul.

**Ces trois actions peuvent être lancées dès janvier 2027**, sans budget significatif.

---

## 5.3 Réponse au courriel du DG (P11)

**Structure de chaque réponse** : avis + chiffre + alternative. **Aucun projet n'est refusé en bloc.**

### 5.3.1 Projet 1 — Assistant IA avec le plus grand modèle

**Avis** : **Non sous cette forme.**

**Chiffre** :
- Le plus grand modèle disponible (type Mistral Large) consommerait **10 944 kWh/an** pour 5 000 réponses/jour (cours diapo 53, EcoLogits).
- Un petit modèle (type Ministral 3B) consommerait **230 kWh/an** (× 47 moins).
- Émissions : ≈ **3,6 tCO2e/an** (grand modèle) contre 0,08 t (petit).
- **70 % des opérations sont en USSD** (P10), donc ne peuvent pas utiliser l'assistant.
- Les données seraient **transférées à l'extérieur** (WhatsApp ou cloud), ce qui pose des questions de souveraineté.

**Alternative** :
1. **FAQ et menus** pour les questions fréquentes (pas d'IA).
2. **Petit modèle** sur un pilote mesuré (500 questions/jour, mesure de la qualité et de l'empreinte).
3. **Hébergement au Cameroun** ou dans un pays à faible intensité carbone.
4. **Demander les chiffres d'énergie par requête** au prestataire (AI Act annexe XI).
5. **Cache** pour éviter de recalculer les questions déjà posées.

**Recommandation** : commencer petit, mesurer, étendre si le gain est démontré. Le juste modèle dépend du coût d'une erreur (cours diapo 65).

### 5.3.2 Projet 2 — Vidéos en lecture automatique

**Avis** : **Non.**

**Chiffre** :
- **331 To/an téléchargés** (hypothèse : 5 Mo par vidéo, 10 ouvertures/mois par client × 552 000 clients).
- L'app pèse déjà **158 Mo** (× 2,6 depuis 2022, C3.9).
- **22 %** des utilisateurs sont sous Android ≤ 11 (P10).
- Coût de données pour le client : significatif au Cameroun.

**Alternative** :
1. **Image légère WebP** au lieu de vidéo (cours diapo 31 : 13,5 Mo → 42 ko, soit × 320).
2. **Vidéo seulement au clic** (pas en lecture automatique).
3. **Compression AVIF/WebP** pour les images.
4. **Chargement différé** (lazy loading).

**Recommandation** : mesurer d'abord l'app, puis décider. Une vidéo en lecture automatique est un anti-pattern Green IT (cours diapo 31).

### 5.3.3 Projet 3 — Réentraînement toutes les heures

**Avis** : **Non.**

**Chiffre** :
- **245 280 h-GPU/an** (8 760 h × 28 h-GPU par exécution).
- **28 GPU occupés en permanence** (hypothèse : 4 GPU en parallèle × 7 jours × 24 h).
- **≈ 58 tCO2e/an** (× 24 par rapport au rythme quotidien actuel).
- **≈ 698 000 €/an** (× 24 par rapport au coût actuel de 32 972 €).
- **Gain mesuré du réentraînement** : non mesuré (P07), < 0,3 pt de rappel/semaine (P13).

**Alternative** :
1. **Hebdomadaire** (rythme annoncé, gain 2,1 t/an et 25 300 €).
2. **Déclenchement sur dérive mesurée** (baisse du rappel > 1 point).
3. **Entraînement incrémental** au lieu de complet.
4. **Mesure systématique du rappel** avant chaque déploiement.

**Recommandation** : le réentraînement horaire est **démesuré** par rapport au gain. C'est **l'exemple type de l'effet rebond** : plus de calcul pour un gain quasi nul.

### 5.3.4 Projet 4 — Remplacement anticipé de tous les smartphones

**Avis** : **Non.**

**Chiffre** :
- Le **LOT-2026 de 14 000 téléphones a été acheté en octobre 2026** (P04), soit **2 mois avant le courriel du DG** (18 novembre 2026).
- Remplacer ces téléphones = **1 110 tCO2e** (fabrication du parc complet).
- C'est **près de 2 ans du bilan 2025** (573 t × 2 = 1 146 t).
- **80 % des téléphones retirés fonctionnaient encore** (P13, C3.3).

**Alternative** :
1. **Garder 60 mois** (au lieu de 36) : gain **148 t/an**.
2. **Réparer batterie et écran** avant de remplacer.
3. **Reconditionner** les téléphones retirés pour les agents ou pour des usages secondaires.
4. **Image de marque** : communiquer sur la **durée de vie** (pas sur le dernier modèle), ou personnaliser l'app/coque.

**Recommandation** : le parc vient d'être acheté. **Le remplacer serait un non-sens économique et environnemental.** L'image de marque peut passer par d'autres leviers.

---

## 5.4 Synthèse du Volet 4

| Élément | Chiffre clé |
|---|---|
| Bilan 2025 central | **574 tCO2e** (365 à 674) |
| Indicateur par opération | **2,49 g/opération** (1,58 à 2,93) |
| Premier poste | Fabrication smartphones (61 %) |
| Cloud | < 1 % du bilan |
| Actions priorité 1-3 | Effacement, alertes, téléphones 60 mois |
| Gain total première année | ≈ 40 à 60 t |
| Projets DG refusés en bloc | 0 sur 4 (tous ont une alternative) |

---

## 5.5 Trois points à vérifier avant le rendu

1. **Le bilan 574 t vs 573 t** (réf. commune) : écart de 0,17 %, acceptable. À expliquer dans le rapport si le jury demande.
2. **Le gain total de 40 à 60 t** est une **estimation** : certains gains se recouvrent (par exemple, sortir les soldes réduit déjà la charge, donc l'action 10 sur la clim a moins d'effet). Ne pas additionner brutalement.
3. **Les 331 To/an du projet 2** (vidéos) est une hypothèse : 5 Mo par vidéo, 10 ouvertures/mois. À ajuster si on a des données réelles.

---

*Chapitre 5 — Volet 4 : Bilan, plan d'action et réponse au DG. Audit Green IT SanagaPay SP-03.*