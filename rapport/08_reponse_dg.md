# 8. Réponse au courriel du Directeur Général (P11)

**Objet** : avis argumenté sur les 4 projets annoncés pour 2027.

**Structure de chaque réponse** : avis + chiffre + alternative. **Aucun projet n'est refusé en bloc** : chacun a sa version sobre, chiffrée et sans perte d'ambition.

---

## 8.1 Introduction

Monsieur le Directeur Général,

Vous avez annoncé, dans votre courriel du 18 novembre 2026, quatre projets pour le premier trimestre 2027 (P11). Vous avez demandé à l'audit de vous dire « comment concilier ces projets avec un numérique plus responsable, sans nous empêcher d'avancer ».

**Nous avons pris cette demande au sérieux.** Aucun des quatre projets n'est refusé en bloc. Chacun a une **version sobre**, chiffrée, qui préserve l'objectif poursuivi et l'ambition de SanagaPay.

**Le message clé** : les quatre projets sont **réalistes**, mais **pas sous leur forme actuelle**. Il faut les **adapter**, pas les **abandonner**.

---

## 8.2 Projet 1 — Assistant conversationnel d'IA générative

### 8.2.1 Ce que vous demandez

« Un assistant conversationnel d'IA générative dans l'application et sur WhatsApp, pour répondre à toutes les questions de nos clients, basé sur le plus grand modèle disponible chez notre fournisseur cloud. » (P11)

### 8.2.2 Notre avis

**Non sous cette forme.**

### 8.2.3 Pourquoi

**Chiffres** :
- Le plus grand modèle disponible (type Mistral Large, 123 milliards de paramètres) consommerait **10 944 kWh/an** pour 5 000 réponses/jour (cours diapo 53, EcoLogits).
- Un petit modèle (type Ministral 3B, 3 milliards de paramètres) consommerait **230 kWh/an**, soit **47 fois moins**.
- Émissions : ≈ **3,6 tCO2e/an** pour le grand modèle, contre **0,08 tCO2e/an** pour le petit.

**Autres problèmes** :
- **70 % des opérations sont en USSD** (P10), donc ne peuvent pas utiliser l'assistant. Le canal principal de SanagaPay est l'USSD, pas l'application.
- Les données seraient **transférées à l'extérieur** (WhatsApp ou cloud), ce qui pose des questions de souveraineté et de conformité avec la loi n° 2024/017 sur les données personnelles.
- **Le coût d'un appel au grand modèle** est significatif : à 0,01 €/requête, 5 000 requêtes/jour = 50 €/jour = 18 250 €/an, pour un service qui n'atteindra que 23 % des clients.

### 8.2.4 Notre alternative

**Étape 1 — FAQ et menus (0-3 mois)** :
- Couvrir les **questions les plus fréquentes** (solde, frais, délais, agents) avec une FAQ et des menus interactifs.
- **Coût** : faible (rédaction + intégration USSD/app).
- **Gain** : traite 60 à 80 % des demandes sans IA.

**Étape 2 — Pilote sur petit modèle (3-6 mois)** :
- Tester un **petit modèle** (Ministral 3B ou équivalent) sur 500 questions/jour.
- **Mesurer** : qualité des réponses, coût par requête, empreinte carbone.
- **Décider** : étendre si le gain est démontré.

**Étape 3 — Hébergement et cache (6-12 mois)** :
- **Héberger au Cameroun** (ou dans un pays à faible intensité carbone) pour réduire l'empreinte.
- **Mettre en cache** les questions déjà posées (50 % des questions sont répétées).
- **Demander les chiffres d'énergie par requête** au prestataire (AI Act annexe XI).

### 8.2.5 Notre recommandation

**Commencer petit, mesurer, étendre si le gain est démontré.** Le juste modèle dépend du coût d'une erreur (cours diapo 65), pas du meilleur score possible.

**Un assistant avec un petit modèle bien entraîné sera plus utile qu'un grand modèle mal exploité.**

---

## 8.3 Projet 2 — Vidéos promotionnelles en lecture automatique

### 8.3.1 Ce que vous demandez

« Des vidéos promotionnelles en lecture automatique sur l'écran d'accueil de l'application. » (P11)

### 8.3.2 Notre avis

**Non.**

### 8.3.3 Pourquoi

**Chiffres** :
- **331 To/an téléchargés** (hypothèse : 5 Mo par vidéo, 10 ouvertures/mois par client × 552 000 clients).
- L'app pèse déjà **158 Mo** (× 2,6 depuis 2022, C3.9).
- **22 %** des utilisateurs sont sous Android ≤ 11 (P10), ils pourraient ne pas supporter la lecture automatique.
- **Coût de données pour le client** : significatif au Cameroun, où les forfaits data sont chers.

**Le cours Green IT est formel** (diapo 31) : une vidéo en lecture automatique est **un anti-pattern**. Le cours a mesuré une page Web qui passe de **13,5 Mo à 42 ko** (× 320) en supprimant la vidéo de fond.

### 8.3.4 Notre alternative

**Étape 1 — Image légère (0-1 mois)** :
- Remplacer la vidéo par une **image WebP** (compression moderne, 30 à 50 % plus légère que JPEG).
- **Coût** : faible (conversion des médias).
- **Gain** : 13,5 Mo → 200 ko (× 67).

**Étape 2 — Vidéo au clic (1-3 mois)** :
- Garder la vidéo, mais **seulement au clic** de l'utilisateur.
- **Chargement différé** (lazy loading) pour les images.
- **Compression AVIF/WebP** pour les médias.

**Étape 3 — Mesure (3-6 mois)** :
- Mesurer le poids réel de l'app avec un outil (Lighthouse, EcoIndex).
- Identifier les 3 kits de suivi publicitaire, animations et vidéos (P13 : « personne n'a mesuré ce qui pèse le plus »).

### 8.3.5 Notre recommandation

**Mesurer d'abord l'app, puis décider.** Une vidéo en lecture automatique est un anti-pattern Green IT et un coût pour le client.

**Une image légère bien choisie peut avoir plus d'impact qu'une vidéo automatique.**

---

## 8.4 Projet 3 — Réentraînement du modèle de fraude toutes les heures

### 8.4.1 Ce que vous demandez

« Un réentraînement du modèle de fraude toutes les heures, pour être à la pointe. » (P11)

### 8.4.2 Notre avis

**Non.**

### 8.4.3 Pourquoi

**Chiffres** :
- **245 280 h-GPU/an** (8 760 h × 28 h-GPU par exécution).
- **28 GPU occupés en permanence** (hypothèse : 4 GPU en parallèle × 7 jours × 24 h).
- **≈ 58 tCO2e/an** (× 24 par rapport au rythme quotidien actuel).
- **≈ 698 000 €/an** (× 24 par rapport au coût actuel de 32 972 €).
- **Gain mesuré du réentraînement** : **non mesuré** (P07), **< 0,3 point de rappel/semaine** (P13).

**Le réentraînement horaire est démesuré** par rapport au gain. C'est **l'exemple type de l'effet rebond** : plus de calcul pour un gain quasi nul.

### 8.4.4 Notre alternative

**Étape 1 — Revenir à l'hebdomadaire (0-1 mois)** :
- Désactiver la tâche quotidienne (cf. C2.1, écart × 7,1).
- Programmer le réentraînement **chaque dimanche** (comme annoncé dans P07).
- **Gain** : **2,1 tCO2e/an et 25 300 €**.

**Étape 2 — Mesurer le rappel (1-3 mois)** :
- **Mesurer le rappel** à chaque version (sur un jeu de test).
- **Déclencher un réentraînement supplémentaire** seulement si la dérive est mesurée (> 1 point de rappel).
- **Gain** : arrêter les réentraînements inutiles.

**Étape 3 — Entraînement incrémental (3-6 mois)** :
- Étudier l'**entraînement incrémental** (au lieu de complet) : ne réentraîner que sur les nouvelles données.
- **Gain** : jusqu'à 90 % de réduction du temps de calcul (cours diapo 50).

### 8.4.5 Notre recommandation

**Hebdomadaire, avec mesure du rappel.** Un réentraînement n'est utile que s'il apporte un gain mesurable. **Ce n'est pas le cas aujourd'hui.**

---

## 8.5 Projet 4 — Remplacement anticipé de tous les smartphones

### 8.5.1 Ce que vous demandez

« Le remplacement anticipé de tous les smartphones des agents par le dernier modèle, pour notre image de marque. » (P11)

### 8.5.2 Notre avis

**Non.**

### 8.5.3 Pourquoi

**Chiffres** :
- Le **LOT-2026 de 14 000 téléphones a été acheté en octobre 2026** (P04), soit **2 mois avant votre courriel** (18 novembre 2026).
- Remplacer ces téléphones = **1 110 tCO2e** (fabrication du parc complet).
- C'est **près de 2 ans du bilan 2025** (573 t × 2 = 1 146 t).
- **80 % des téléphones retirés fonctionnaient encore** (P13, C3.3).

**Le parc vient d'être acheté.** Le remplacer serait un **non-sens économique et environnemental**.

### 8.5.4 Notre alternative

**Étape 1 — Garder 60 mois (décider en 2027)** :
- Allonger la durée de vie de 36 à **60 mois**.
- **Gain** : **148 tCO2e/an** (réduction de 40 % de la fabrication annuelle).
- **Condition** : maintenir les correctifs Android jusqu'au bout.

**Étape 2 — Réparer avant de remplacer (2027)** :
- **Réparer batterie et écran** avant de remplacer (pannes les plus fréquentes, P13).
- **Reconditionner** les téléphones retirés pour des usages secondaires.

**Étape 3 — Image de marque (autrement)** :
- **Communiquer** sur la **durée de vie** (pas sur le dernier modèle) : « SanagaPay, des téléphones qui durent ».
- **Personnaliser** l'app ou la coque (image de marque à moindre coût).
- **Publier un indicateur d'empreinte** par opération : c'est un argument fort auprès des partenaires européens.

### 8.5.5 Notre recommandation

**Garder 60 mois, réparer avant de remplacer, et faire de la durée de vie un argument de marque.**

**Remplacer un parc neuf est un mauvais calcul** : 1 110 tCO2e pour un gain d'image qui peut être obtenu autrement.

---

## 8.6 Synthèse des réponses

| Projet | Avis | Chiffre | Alternative | Économie |
|---|---|---|---|---|
| **1. Assistant IA** | **Non sous cette forme** | 10 944 kWh/an (×47) | FAQ + petit modèle | ≈ 3,5 tCO2e |
| **2. Vidéos auto** | **Non** | 331 To/an | Image WebP + vidéo au clic | ≈ 330 To |
| **3. Réentraînement horaire** | **Non** | 58 tCO2e/an, 698 000 € | Hebdo + mesure | ≈ 56 tCO2e |
| **4. Remplacer téléphones** | **Non** | 1 110 tCO2e | Garder 60 mois | ≈ 148 tCO2e/an |

**Total des économies potentielles** : **≈ 1 100 tCO2e** (projet 4) + **56 t** (projet 3) + **3,5 t** (projet 1) = **≈ 1 160 tCO2e**, soit **2 ans du bilan 2025**.

---

## 8.7 Conclusion

Monsieur le Directeur Général,

**SanagaPay peut avancer sans renoncer à ses ambitions.** Les quatre projets que vous avez annoncés sont **réalistes**, mais **pas sous leur forme actuelle**. Chacun a une version sobre, chiffrée, qui préserve l'objectif poursuivi.

**Le message clé** : **la sobriété n'est pas un frein, c'est un levier**. Les versions sobres sont :
- **Moins coûteuses** (économie de 25 300 €/an sur le réentraînement, 148 tCO2e/an sur les téléphones).
- **Plus robustes** (moins de dépendance au cloud, plus de résilience).
- **Plus conformes** (aux attentes des partenaires européens, à la loi camerounaise sur les données).

**Notre recommandation** :
1. **Commencer par les 3 actions prioritaires** (effacement, extinction des serveurs 2016, réentraînement hebdomadaire) : **0 coût, 0-1 mois, gain immédiat**.
2. **Adapter les 4 projets** : FAQ plutôt que grand modèle, image légère plutôt que vidéo automatique, hebdo plutôt qu'horaire, 60 mois plutôt que remplacement.
3. **Suivre l'empreinte** chaque année : un indicateur par opération financière (2,49 gCO2e aujourd'hui, objectif 1,5 g en 2028).

**SanagaPay a les moyens de devenir un exemple de numérique responsable en Afrique centrale.** Les partenaires européens seront sensibles à cet engagement.

---

*Chapitre 8 — Réponse au courriel du Directeur Général. Audit Green IT SanagaPay SP-03.*

**[Signature de l'équipe d'audit à compléter]**