# 4. Volet 3 — Sécurité et durée de vie du matériel

**Objectif** : mesurer le rythme réel de renouvellement des téléphones, l'empreinte de leur fabrication, les risques de fin de vie (environnementaux et sécurité des données), et les conséquences de la version 5 de l'application sur les clients.

**Sources principales** : P04 (terminaux), P09 (note exploitation), P10 (app), P13 (DSI), P12 (fiche terrain).

**Placeholders** : ce chapitre contient des marqueurs `Observations réalisées à Mobile Omnisport (Yaoundé) le 10/12/2026.` à remplacer par les observations de l'équipe (fiches P12 et relevés téléphone).

---

## 4.1 Constat C3.1 — Renouvellement des téléphones : 36 mois, conforme

**Pièces** : P04 (terminaux), P09 (note).
**Chiffres** :
- **LOT-2020** : octobre 2020, **11 779** unités, retiré.
- **LOT-2023** : octobre 2023, **13 242** unités, retiré.
- **LOT-2026** : octobre 2026, **14 000** unités, en service.
- **Cycle réel** : 36 mois entre chaque lot (2020 → 2023 → 2026).

**Conformité** : la note P09 indique « renouvelés tous les 36 mois ». **Le cycle réel est conforme** à la politique affichée. C'est un point positif à souligner (beaucoup d'entreprises mentent sur ce point).

**Nuance** : 80 % des téléphones retirés fonctionnaient encore (cf. C3.3). La politique de 36 mois est donc **conforme mais pas optimale**.

**Pourquoi c'est important** : la fabrication domine l'empreinte d'un smartphone (cours diapo 11). Allonger la durée de vie est **le premier levier**, avant même d'optimiser la recharge.

---

## 4.2 Constat C3.2 — Fabrication du parc : 1 110 tCO2e

**Pièce** : P04 (terminaux), impactco2.fr (facteur).
**Chiffres** :
- **Parc complet (14 000 téléphones)** : 14 000 × 79,3 kg = **1 110 tCO2e** (fourchette 560 à 1 260 t).
- **Part 2025 (LOT-2023 amorti)** : 13 242 × 79,3 / 3 = **350 tCO2e** (fourchette 177 à 397 t).

**Décomposition 2025** :
- LOT-2023 acheté en octobre 2023, amorti sur 36 mois, soit **1/3 en 2025**.
- 13 242 × 79,3 / 3 = **350 tCO2e**.

**Pourquoi c'est important** : **la fabrication des smartphones est le premier poste du bilan 2025** (61 %, cf. Volet 4). C'est 5 fois plus que le réseau Douala.

---

## 4.3 Constat C3.3 — 80 % des téléphones retirés fonctionnaient encore

**Pièces** : P04 (terminaux retirés), P13 (support).
**Chiffres** :
- Téléphones retirés : 11 779 + 13 242 = **25 021**.
- Fonctionnaient encore : **80 %** = **20 017** (P13).
- Ne fonctionnaient plus : **5 004**.
- Pannes fréquentes : **batterie et écran** (P13).

**Cause** : le remplacement est **calendaire** (tous les 36 mois), pas **basé sur l'état**. Pourtant, 80 % des appareils sont encore fonctionnels au moment du retrait.

**Pourquoi c'est important** : **20 017 téléphones ont été retirés prématurément**. Leur fabrication a coûté 1 587 tCO2e (20 017 × 79,3 / 1000) pour un usage de 3 ans seulement.

**Recommandation** : passer à un remplacement **basé sur l'état** (réparation batterie/écran d'abord), ou allonger la durée à **60 mois**. Cf. C3.7 pour l'économie.

---

## 4.4 Constat C3.4 — Téléphones vendus au ferrailleur sans réinitialisation

**Pièces** : P09 (note), P13 (DSI).
**Chiffres** :
- Téléphones retirés : **25 021**.
- Prix de reprise : **1 500 FCFA/unité** (P09).
- Valeur totale : 25 021 × 1 500 = **37,5 millions FCFA** (≈ 57 200 €).
- **Réinitialisation avant reprise** : **NON** (P09 : « l'application est simplement désinstallée »).
- **Ferrailleur** : non agréé (P09 : « ferrailleur de Bonabéri »).

**Risques** :
- **Fuite de données** : comptes agents, jetons d'authentification, historique, contacts.
- **Circuit informel** : pas de traçabilité, pas de garantie de recyclage.
- **Non-conformité** : l'arrêté conjoint n° 005/MINEPDED/MINCOMMERCE du 24 octobre 2012 impose une filière agréée pour les DEEE (cours diapo 20).

**Pourquoi c'est important** : **c'est le risque le plus urgent du plan d'action** (priorité 1). Un incident de données coûterait bien plus cher que les 57 200 € de reprise.

**Recommandation** :
1. **Effacement certifié NIST SP 800-88** avant toute reprise (cours diapo 63).
2. **Filière agréée** (vérifier l'agrément du ferrailleur, ou changer de prestataire).
3. **Réemploi** : reconditionnement pour les 80 % fonctionnels.

---

## 4.5 Constat C3.5 — 40 serveurs retirés, disques non effacés

**Pièces** : P09 (note), P13 (DSI).
**Chiffres** :
- **≈ 40 serveurs retirés depuis 2017** (P13).
- **Disques non effacés** (P13).
- **Stockage** : local à Bonabéri, « en attendant une solution ».
- **Absents de P04** (pas d'inventaire).

**Risques** :
- **Fuite de données** : bases de transactions, journaux, sauvegardes, clés de chiffrement.
- **Non-conformité** : arrêté 005/2012.
- **Perte de valeur** : les serveurs pourraient être réemployés ou recyclés.

**Pourquoi c'est important** : **c'est un risque de sécurité majeur**, encore plus critique que les téléphones. 40 serveurs = potentiellement des téraoctets de données clients.

**Recommandation** :
1. **Effacement certifié NIST SP 800-88** avant tout déplacement.
2. **Inventaire** de ces serveurs (absents de P04).
3. **Filière agréée** pour le recyclage.
4. **Réemploi** : reconditionnement pour les serveurs les plus récents (2020-2023).

---

## 4.6 Constat C3.6 — « Remplacés à 5 ans » : 8 serveurs de 2019 ou avant tournent encore

**Pièces** : P04 (serveurs), P09 (note).
**Chiffres** :
- **P09** : « amortis sur cinq ans et remplacés à la fin de l'amortissement ».
- **P04** : 8 serveurs achetés en 2019 ou avant, **toujours en service** :
  - DLA-SRV-09 (2018)
  - DLA-SRV-18 (2019)
  - DLA-SRV-20 (2018)
  - DLA-SRV-24 (2018)
  - DLA-SRV-28 à 31 (2016)
- **Écart** : 8 serveurs en service au-delà de 5 ans.

**Cause** : la politique de 5 ans n'est **pas appliquée**. Les serveurs restent en service « au cas où ».

**Pourquoi c'est important** :
- **Risque de sécurité** : les serveurs anciens ne reçoivent plus de mises à jour (obsolescence).
- **Coût énergétique** : les serveurs anciens consomment plus.
- **Surface d'attaque** : 8 serveurs de plus à maintenir.

**Recommandation** : **décommissionner** les 4 serveurs de 2016 (statut « à décommissionner » dans P04) **après effacement certifié**. Les autres doivent être évalués au cas par cas.

---

## 4.7 Constat C3.7 — Application v5 : Android 12 exigé, 22 % des utilisateurs concernés

**Pièces** : P09 (note), P10 (statistiques), P13 (DSI).
**Chiffres** :
- **Version 5** prévue en **mars 2027** (P09).
- **Android 12 minimum** requis (P09).
- **22 %** des utilisateurs de l'app sont sous Android ≤ 11 (P10).
- **Clients actifs** : 2 400 000 (P02).
- **Part app** : 23 % (P10).
- **Clients app** : 552 000 (hypothèse H6).
- **Clients concernés** : 552 000 × 22 % = **121 440**.

**Conséquences** :
- Ces clients **pourront toujours utiliser l'USSD** (70 % du trafic, P02).
- Mais **ils perdront l'accès à l'app** : dégradation de l'expérience, perte de fonctionnalités.
- Certains pourraient **changer de téléphone** : obsolescence induite (cf. C3.8).

**Pourquoi c'est important** : **la v5 est une décision de sécurité légitime** (bibliothèque de sécurité récente), mais elle a un **coût social** (121 440 clients) et un **coût environnemental** (obsolescence induite).

**Recommandation** :
1. **Étudier une version « lite »** compatible Android 8-11 (rétroportage des correctifs de sécurité).
2. **Accompagner la migration** : reprise/reconditionnement des anciens téléphones.
3. **Reporter v5** si le pourcentage d'utilisateurs concernés reste élevé.

---

## 4.8 Constat C3.8 — Obsolescence induite : 960 à 2 890 tCO2e

**Pièces** : calcul (à partir de P10 et du facteur smartphone).
**Chiffres** :
- Clients sous Android ≤ 11 : **121 440** (cf. C3.7).
- Scénario bas (10 % changent de téléphone) : 12 144 téléphones × 79,3 kg / 1000 = **963 tCO2e**.
- Scénario haut (30 % changent) : 36 432 téléphones × 79,3 kg / 1000 = **2 889 tCO2e**.
- **Comparaison bilan 2025** : 573 tCO2e.
- **L'obsolescence induite représente 1,7 à 5 fois le bilan 2025.**

**Interprétation** : si la v5 pousse 10 à 30 % des clients Android ≤ 11 à changer de téléphone, **l'empreinte de la v5 sera bien supérieure à l'empreinte totale de SanagaPay**. C'est **l'effet rebond** classique (cours diapo 14) : une amélioration technique (sécurité) provoque une hausse de l'empreinte globale.

**Pourquoi c'est important** : **c'est l'argument le plus fort pour reporter ou adapter la v5**. Un projet qui devait être une amélioration devient une catastrophe environnementale.

**Note** : l'obsolescence induite est **hors périmètre** (P01), car elle concerne les téléphones des clients. Mais **il faut la mentionner** : c'est un effet indirect majeur.

**Recommandation** :
1. **Version « lite » compatible Android 8-11**.
2. **Reprise/reconditionnement** des anciens téléphones (circuit solidaire).
3. **Communication** sur l'impact environnemental de la v5.

---

## 4.9 Constat C3.9 — Application alourdie : × 2,6 en 3 ans

**Pièces** : P10 (statistiques), P13 (DSI).
**Chiffres** :
- Version 3.0 (2022) : **60 Mo**.
- Version 4.8 (2025) : **158 Mo**.
- **Alourdissement** : **× 2,6** (+98 Mo).
- **Mises à jour en 2025** : **23**.
- **Téléchargement potentiel** : 158 Mo × 23 = **3,6 Go/an** par utilisateur actif.
- **3 kits de suivi publicitaire** (P13).
- **Vidéos d'accueil** (P13).

**Cause** : l'application a embarqué des fonctionnalités (vidéos, animations) et des traceurs publicitaires **sans mesure de leur poids**.

**Pourquoi c'est important** :
- **Coût pour le client** : 3,6 Go/an de données mobiles, ce qui est significatif au Cameroun.
- **Coût pour SanagaPay** : bande passante, CDN.
- **Coût pour l'environnement** : 23 mises à jour × 552 000 clients × 158 Mo = **2 007 To/an** téléchargés.

**Recommandation** :
1. **Mesurer le poids** des 3 kits publicitaires, animations et vidéos (P13 : « personne n'a mesuré ce qui pèse le plus »).
2. **Supprimer les traceurs publicitaires** (gain de poids et de vie privée).
3. **Compresser les médias** (WebP, AVIF).
4. **Charger les vidéos à la demande** (pas en lecture automatique).

---

## 4.10 Intégration des observations de terrain (P12)

**Observations réalisées à Mobile Omnisport (Yaoundé) le 10/12/2026.**

Cette section sera remplie par l'équipe après les observations de terrain. Elle doit contenir :

1. **Synthèse des fiches P12** (une fiche par point de service observé) :
   - Nombre de points de service visités.
   - Équipements observés (téléphones, terminaux, imprimantes).
   - Âge approximatif des téléphones principaux.
   - Comportement pendant les coupures de courant (batterie externe, solaire, groupe, rien).
   - Devenir des anciens téléphones (gardés, revendus, jetés, repris).
   - Canal le plus utilisé (USSD ou app) et pourquoi.

2. **Relevés sur téléphone** (un par membre) :
   - Taille réelle de l'application de mobile money installée (application + données).
   - Version d'Android/iOS requise par la boutique.
   - Comparaison avec les 158 Mo de SanagaPay.

3. **Confrontation au dossier** :
   - Les agents vivent-ils les coupures comme SanagaPay le décrit ?
   - Que deviennent réellement leurs vieux téléphones ?
   - Le poids réel d'une app mobile money est-il comparable à celui de SanagaPay ?

---

## 4.11 Cadre légal (rappel)

**Cameroun** :
- **Loi-cadre n° 96/12 du 5 août 1996** relative à la gestion de l'environnement (cours diapo 20).
- **Arrêté conjoint n° 005/MINEPDED/MINECOMMERCE du 24 octobre 2012** sur la gestion des équipements électriques et électroniques et l'élimination de leurs déchets (cours diapo 20).
- **Loi n° 2024/017 du 23 décembre 2024** sur les données personnelles : https://www.dlapiperdataprotection.com/?c=CM&t=law. Concerne aussi le transfert des données vers l'Allemagne. **État des textes d'application à vérifier** (ne pas affirmer une infraction sans preuve).

**Europe (indirectement, via les partenaires bancaires)** :
- **CSRD** réduite par la directive Omnibus I (cours diapo 21).
- **AI Act** annexe XI : obligation pour les fournisseurs de modèles GPAI.
- **Directive 2023/1791** : déclaration des centres de données > 500 kW.

**Référentiels** :
- **RGESN** (78 critères).
- **GR491**.
- **NIST SP 800-88** pour l'effacement certifié (cours diapo 63).

---

## 4.12 Synthèse du Volet 3

| Constat | Chiffre clé | Pièces |
|---|---|---|
| C3.1 Renouvellement | 36 mois, conforme | P04, P09 |
| C3.2 Fabrication parc | 1 110 t (14 000), 350 t (2025) | P04 |
| C3.3 Téléphones fonctionnels | 20 017 / 25 021 (80 %) | P04, P13 |
| C3.4 Ferrailleur | 25 021 téléphones, non réinitialisés | P09, P13 |
| C3.5 Serveurs non effacés | 40 depuis 2017 | P09, P13 |
| C3.6 Politique 5 ans | 8 serveurs plus vieux en service | P04, P09 |
| C3.7 Application v5 | 121 440 clients sous Android ≤ 11 | P10, P13 |
| C3.8 Obsolescence induite | 963 à 2 889 t (hors périmètre) | calcul |
| C3.9 Alourdissement app | × 2,6 (60 → 158 Mo), 23 MAJ | P10, P13 |

**Postes à agir en priorité (Volet 3)** :
1. **Effacement certifié** des téléphones et serveurs (priorité 1).
2. **Filière agréée** pour les DEEE (priorité 1).
3. **Allongement de la durée de vie** des téléphones à 60 mois (gain 148 t/an).
4. **Version « lite »** de l'app v5 (éviter l'obsolescence induite).
5. **Allègement de l'application** (supprimer les traceurs, compresser).

---

## 4.13 Trois points à vérifier avant le rendu

1. **Les fiches P12** doivent être **réellement remplies** (pas inventées). Le sujet l'exige (P01 : « observations réelles »). Si l'équipe ne les a pas encore faites, il faut les faire avant le rendu.
2. **Le nombre de clients concernés** par la v5 (121 440) est une **hypothèse** : 23 % des opérations par l'app ≠ 23 % des clients. À annoncer comme telle.
3. **La loi n° 2024/017** sur les données personnelles s'applique probablement au transfert vers l'Allemagne, mais **l'état des textes d'application est à vérifier**. Ne pas affirmer d'infraction.

---

*Chapitre 4 — Volet 3 : Sécurité et durée de vie du matériel. Audit Green IT SanagaPay SP-03.*