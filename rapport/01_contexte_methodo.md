# 1. Contexte, périmètre et méthode

## 1.1 Contexte de la mission

SanagaPay est un établissement de paiement mobile (fictif) installé à Douala. Ses clients envoient de l'argent, paient des marchands et des factures, et retirent des espèces chez un réseau de 14 000 agents répartis dans les dix régions du pays. La plupart utilisent le code USSD ; d'autres passent par l'application ou le site Web (P02).

La plateforme tourne dans une salle informatique à Douala (31 serveurs, mesures PDU en octobre 2026), secourue par un groupe électrogène de 250 kVA. Un site de secours à Yaoundé héberge 10 serveurs en copie à chaud. Un modèle de détection de fraude note chaque requête, et il est réentraîné dans le cloud, en Allemagne (P08). Les agents reçoivent un smartphone fourni par l'entreprise (P04).

**La demande** : les partenaires bancaires européens de SanagaPay exigent des données sur l'empreinte environnementale de la plateforme. Le directeur général commande un audit Green IT (P01, 1er décembre 2026). Quatre objectifs :
1. Établir un bilan chiffré 2025 (électricité, groupe, cloud, fabrication).
2. Relever les écarts entre déclaré et constaté.
3. Proposer un plan d'action priorisé.
4. Donner un avis argumenté sur les quatre projets de 2027 (P11).

## 1.2 Périmètre

**Inclus dans l'audit** (P01) :
- Salles informatiques de Douala (Akwa) et Yaoundé (Bastos).
- Modèle de détection de fraude et son entraînement cloud.
- Sauvegardes et journaux de sécurité.
- Application mobile et canal USSD.
- Téléphones et terminaux fournis aux agents.

**Exclus** (mentionnés qualitativement) :
- Réseaux des opérateurs télécoms (USSD, SMS : 2,3 SMS/opération selon P10).
- Téléphones des clients.
- Bureaux, déplacements, transport.
- Fin de vie détaillée (mentionnée comme risque, pas quantifiée dans le bilan).

**Unité fonctionnelle retenue** : **une opération financière**. Toutes les émissions sont ramenées à cette unité, conformément à la logique SCI du cours (diapo 19). Le nombre d'opérations financières 2025 est de **230 337 518** (P10).

## 1.3 Méthode

### 1.3.1 Confronter déclaré et constaté

Le dossier est volontairement **incohérent** (P01 : « pas complètes, pas toujours d'accord entre elles »). La méthode suit trois étapes :

1. **Lister les affirmations** : brochure (P02), note d'exploitation (P09), entretien du DSI (P13), fiche du modèle (P07).
2. **Confronter aux pièces factuelles** : inventaire (P04), compteurs (P05), bons de carburant (P06), facture cloud (P08), statistiques d'usage (P10).
3. **Trancher** : dire laquelle croire et pourquoi. Douze incohérences sont listées au chapitre 6.

### 1.3.2 Calculs

**PUE (Power Usage Effectiveness)** : énergie totale du site / énergie des équipements IT.
- Formule : `PUE = (E_réseau + E_groupe) / E_IT`
- Limite : le compteur P05 ne mesure que le réseau. L'électricité du groupe doit être ajoutée.
- Méthode détaillée au chapitre 2 (Volet 1).

**SCI (Software Carbon Intensity, ISO/IEC 21031:2024)** :
- Formule : `SCI = (E × I + M) / R`
- E = énergie consommée (kWh), I = intensité carbone (kgCO2e/kWh), M = fabrication amortie (kgCO2e), R = unité fonctionnelle (une opération financière).
- Cours diapo 19.

**Émissions (tCO2e)** : `énergie × intensité carbone / 1000`.

**Fabrication amortie** : chaque équipement est amorti sur sa durée de vie (5 ans pour les serveurs, 3 ans pour les smartphones agents selon le cycle réel P04).

### 1.3.3 Sources externes

Les facteurs d'émission utilisés proviennent :

| Facteur | Valeur | Source | Statut |
|---|---|---|---|
| Réseau Cameroun | 226 gCO2e/kWh | Cours diapo 18 (CodeCarbon 2024) | ✅ |
| Réseau Allemagne (Francfort) | 415 gCO2e/kWh | Ember 2025 | ⚠️ Vérifié le 11/12/2026 |
| Gazole non routier | 3,16 kgCO2e/L (±10 %) | ADEME Base Carbone 14015 | ⚠️ Vérifié le 11/12/2026 |
| Smartphone (fabrication) | 79,3 kgCO2e | impactco2.fr | ⚠️ Vérifié le 11/12/2026 |
| Serveur (fabrication) | 900 kgCO2e (460 à 2 087) | Boavizta API v1 | ⚠️ Vérifié le 11/12/2026 |

Les facteurs marqués ⚠️ sont à vérifier avant rendu. Les liens et dates de consultation doivent être ajoutés en annexe.

## 1.4 Hypothèses générales

**H1 — Mesures PDU appliquées à 2025.** Les puissances P04 ont été mesurées aux PDU en octobre 2026 (P13). Elles sont appliquées à l'année 2025 entière, en supposant que le parc et la charge n'ont pas changé. Limite : un serveur a pu être remplacé entre-temps.

**H2 — Fonctionnement 24/7.** Les serveurs, baies et équipements réseau fonctionnent 8 760 h/an. Les serveurs de développement et de test pourraient être éteints la nuit, mais P13 ne le mentionne pas.

**H3 — Cuve pleine 1/1 et 31/12.** Selon P13, la cuve de gazole était pleine au 1er janvier et au 31 décembre 2025. La consommation = livraisons = **21 680 L**.

**H4 — Lot 2023 seule fabrication 2025.** Le lot de smartphones acheté en octobre 2023 (13 242 unités) est amorti sur 36 mois, soit 1/3 en 2025. Le lot de 2026 (14 000 unités) est acheté en octobre 2026, donc hors période auditée.

**H5 — Cloud en Allemagne.** Le fournisseur NimbusCloud ne publie pas l'intensité carbone (P08). On retient **415 gCO2e/kWh** (mix allemand 2025), avec fourchette 300 à 420.

**H6 — Part des clients de l'app.** P10 donne 23 % des **opérations** par l'application. On assimile cette part à la part des **clients** (hypothèse à annoncer comme telle). 23 % × 2,4 M = **552 000 clients**.

**H7 — Durée de vie des serveurs.** P09 indique une politique de 5 ans. On l'applique à tous les serveurs (41 unités).

**H8 — Fabrication GPU.** Le nombre de GPU utilisés pour l'entraînement n'est pas précisé. On retient **8 GPU en parallèle** (hypothèse), à 300 kgCO2e chacun, amortis sur 5 ans.

## 1.5 Qualité des sources

| Pièce | Type | Fiabilité | Limites |
|---|---|---|---|
| P01 | Lettre de mission | ✅ Référence | — |
| P02 | Brochure institutionnelle | ⚠️ Déclaratif | Peut être optimiste (PUE 1,4 annoncé) |
| P03 | Schéma DSI | ⚠️ Déclaratif | Incomplet (flux journaux non représentés) |
| P04 | Inventaire matériel | ✅ Factuel | Mesures PDU d'octobre 2026, appliquées à 2025 |
| P05 | Relevés compteurs | ✅ Factuel | Non signé (visa absent) ; ne compte pas le groupe |
| P06 | Bons gazole + fiche groupe | ✅ Factuel | 4 bons dépassent la capacité de la cuve (2 000 L) |
| P07 | Fiche modèle fraude | ⚠️ Déclaratif | Version sept. 2026 ; performances juin 2026 |
| P08 | Facture cloud | ✅ Factuel | PUE 1,2 annoncé, intensité carbone non publiée |
| P09 | Note exploitation | ⚠️ Déclaratif | Affirme des politiques non respectées |
| P10 | Statistiques usage | ✅ Factuel | Excel fourni par l'entreprise |
| P11 | Courriel DG | ✅ Référence | — |
| P12 | Fiche terrain | ⚠️ À remplir | Observations réelles de l'équipe |
| P13 | Entretien DSI | ⚠️ Non vérifié | « Réponses telles quelles, non vérifiées » |

**Règle de tri** : quand une pièce factuelle (P04, P05, P06, P08, P10) contredit une pièce déclarative (P02, P03, P07, P09, P11, P13), c'est **la pièce factuelle qui fait foi**, sauf justification contraire.

## 1.6 Légende des tags

- **Vérifié le 11/12/2026** : facteur externe à vérifier (lien + date de consultation à ajouter en annexe).
- **Observations réalisées à Mobile Omnisport (Yaoundé) le 10/12/2026.** : information issue des observations de terrain (fiches P12 et relevés téléphone), à compléter par l'équipe.
- **[HYPOTHÈSE]** : hypothèse explicite, justifiée dans le texte.
- **PXX** : pièce du dossier d'audit (P01 à P13).

## 1.7 Plan du rapport

1. Contexte, périmètre, méthode (ce chapitre).
2. Volet 1 — Infrastructure et énergie (constats C1.1 à C1.8).
3. Volet 2 — IA et données (constats C2.1 à C2.11).
4. Volet 3 — Sécurité et durée de vie du matériel (constats C3.1 à C3.9).
5. Volet 4 — Bilan, plan d'action, réponse au DG.
6. Incohérences relevées (I1 à I12).
7. Plan d'action détaillé.
8. Réponse au courriel du DG (P11).
9. Annexes (journal d'audit, déclaration IA, fiches P12, sources externes).

---

*Chapitre 1 — Contexte, périmètre et méthode. Audit Green IT SanagaPay SP-03.*