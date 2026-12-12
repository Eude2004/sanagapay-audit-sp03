# Synthèse pour le Directeur Général

**SanagaPay — Audit Green IT 2025**
**Dossier SP-03** · KEYCE Master 1 · Cours Green IT, Evaris Fomekong
**Date de remise** : 11 décembre 2026 · **Groupe 3**

---

## L'essentiel en 5 chiffres

1. **573 tCO2e** émis en 2025 (fourchette 423 à 761), soit **2,5 g par opération financière**.
2. **La fabrication des smartphones des agents est le premier poste (61 %)**, avant même l'électricité.
3. **Le cloud pèse moins de 1 %** de l'empreinte totale.
4. **Le PUE réel de Douala est de 2,18**, pas 1,4 comme annoncé : un écart de +56 %.
5. **4 projets sur 4** annoncés pour 2027 peuvent être faits en version sobre, sans ralentir l'innovation.

---

## Les 5 constats majeurs

**1. La fabrication des téléphones domine le bilan (350 t, 61 %).**
Le lot de 13 242 smartphones achetés en octobre 2023 pèse, amorti sur 3 ans, 350 tCO2e pour 2025. **Prolonger leur durée de vie de 36 à 60 mois ferait économiser 148 tCO2e par an** (P04, P09).

**2. Le PUE annoncé est faux.**
La brochure affiche 1,4. Le recalcul à partir des compteurs P05, de l'inventaire P04 et des bons de gazole P06 donne **2,18** (1,81 sans le groupe électrogène). L'écart s'explique par l'absence de sous-compteur, la climatisation et le local technique non isolés (P13).

**3. Le groupe électrogène est sous-chargé et émet presque autant que le réseau.**
À 21 % de charge moyenne (sous les 30 % recommandés par le constructeur), il produit **63 300 kWh/an** et émet **68,5 tCO2e**, contre 69,3 t pour le réseau de Douala (P06).

**4. Le modèle de fraude est mal exploité.**
370 exécutions d'entraînement en 2025 au lieu des 52 annoncées (×7,1), pour un gain quasi nul (< 0,3 point de rappel). **Le retour à un rythme hebdomadaire économiserait 2,1 tCO2e et 25 300 € par an** (P07, P08, P13). Surtout, 40,6 % des requêtes notées sont des **consultations de solde sans risque financier**, et 93 alertes sur 100 sont fausses.

**5. La fin de vie du matériel est un risque de sécurité.**
25 021 téléphones ont été revendus au ferrailleur sans réinitialisation (1 500 FCFA/unité, soit ≈ 57 000 €). Quarante serveurs retirés depuis 2017 dorment à Bonabéri **avec leurs disques non effacés** (P09, P13). **C'est le risque le plus urgent à traiter.**

---

## Réponse aux 4 projets de votre courriel (P11)

| Projet | Avis | Chiffre clé | Alternative proposée |
|---|---|---|---|
| 1. Assistant IA avec le plus grand modèle | **Non sous cette forme** | 10 944 kWh/an contre 230 avec un petit modèle (×47), ≈ 3,6 t | FAQ et menus, puis pilote mesuré sur un petit modèle |
| 2. Vidéos en lecture automatique | **Non** | ≈ 331 To/an téléchargés, coût de données pour le client | Image WebP légère, vidéo seulement au clic |
| 3. Réentraînement toutes les heures | **Non** | 245 280 h-GPU = 28 GPU occupés en permanence, 58 t, ≈ 698 000 € | Hebdomadaire, déclenché par la dérive mesurée |
| 4. Remplacer tous les smartphones | **Non** | Le parc a 2 mois (acheté oct. 2026), 1 110 t = près de 2 ans de bilan | Garder 60 mois ; image par l'app ou une coque |

**Aucun projet n'est refusé en bloc** : chacun a sa version sobre, chiffrée et sans perte d'ambition.

---

## Les 5 actions prioritaires (par ordre d'urgence)

| # | Action | Effet | Délai |
|---|---|---|---|
| **1** | Effacer les disques et téléphones avant toute sortie, filière agréée | Risque de fuite supprimé | **0-1 mois** |
| **2** | Revoir le traitement des alertes : ne plus libérer sans contrôle, prioriser les appels, régler le seuil | Fraudes évitées | **0-3 mois** |
| **3** | Éteindre les 4 anciens serveurs de 2016 (après effacement) | Jusqu'à 5,2 t/an, moins de surface d'attaque | **0-1 mois** |
| **4** | Réentraînement hebdomadaire, avec mesure du rappel | 2,1 t/an et 25 300 € | **0-1 mois** |
| **5** | Smartphones 60 mois, réparation batterie/écran, reconditionnement | 148 t/an, économies d'achat | **Décider en 2027** |

---

## Ce que je retiens pour vous, Monsieur le Directeur

SanagaPay n'est pas un mauvais élève. Mais **l'entreprise se trompe de cible** : votre DSI souhaite concentrer l'audit sur le cloud (P13), alors que celui-ci pèse **moins de 1 %** de l'empreinte. Les deux vrais leviers sont **la durée de vie des téléphones** (61 % du bilan) et **l'efficacité énergétique de la salle de Douala** (24 % à elles deux avec le groupe).

**Les actions 1 et 2 sont même des actions de sécurité avant d'être des actions Green IT** : elles vous protègent d'un incident de données et d'une fraude non traitée.

Le plan complet (11 actions, gains, coûts, difficulté) est disponible en annexe. **La première année peut être engagée sans budget significatif**, en commençant par l'effacement, l'extinction des serveurs inutiles et le rythme d'entraînement.

---

*Rapport complet et annexes joints. Auditeur responsable : 11 décembre 2026 · Groupe 3 SP-03.*