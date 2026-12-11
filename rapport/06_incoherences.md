# 6. Incohérences relevées entre les pièces

**Objectif** : lister les contradictions entre les pièces du dossier, dire **laquelle croire et pourquoi**, et identifier celles qui ne peuvent **pas être tranchées** avec les pièces fournies.

**Méthode** : quand une pièce factuelle (P04, P05, P06, P08, P10) contredit une pièce déclarative (P02, P03, P07, P09, P11, P13), c'est **la pièce factuelle qui fait foi**, sauf justification contraire. Les cas non tranchés sont signalés.

---

## 6.1 Tableau des 12 incohérences

| # | D'un côté | De l'autre | Qui croire, et pourquoi |
|---|---|---|---|
| **I1** | PUE **1,4** (P02, brochure) | **2,18** recalculé (P04 + P05 + P06) | **Les mesures.** Même sans le groupe : 1,81. La brochure est optimiste. |
| **I2** | Entraînement **hebdomadaire** (P07) | **370 exécutions** facturées (P08) | **La facture.** Nuance : P07 date de septembre 2026, P08 de 2025. |
| **I3** | Sauvegardes **45 jours** (P09) | **463 To** utilisés pour une base de 10,5 To (P04) | **L'inventaire.** La politique n'est pas appliquée. |
| **I4** | « Remplacés à **5 ans** » (P09) | **8 serveurs** de 2019 ou avant en service (P04) | **L'inventaire.** La politique n'est pas respectée. |
| **I5** | Cuve de **2 000 L** (P06 p.1) | **4 bons dépassent** : 2 060, 2 140, 2 020, 2 250 L | **Non tranché.** 470 L en trop. Demander jauge et factures. |
| **I6** | Cuve **pleine au 1/1** (P13) | **1 430 L livrés le 3/1** (P06) : très improbable | **Non tranché.** Déclaration non vérifiée. Marge d'une cuve (2 000 L = 6,3 t). |
| **I7** | « Chaque **opération** analysée » (P02) | Chaque **requête**, soldes compris (P07, P10, P13) | **P10.** Les consultations de solde ne sont pas des opérations financières. |
| **I8** | « Bloquée et le client est **rappelé** » (P02) | **6 % seulement** rappelés (P07, P13) | **P13 recoupé avec P07.** Le centre d'appels ne suit pas. |
| **I9** | « Plateforme **sobre**, documents **à jour** » (P13) | I1 à I4, serveurs inutilisés | **Les pièces factuelles.** Le DSI se trompe. |
| **I10** | « Le **cloud coûte cher**, auditer le cloud » (P13) | Cloud : **moins de 1 %** du bilan | **Le bilan.** Le DSI se trompe de cible. |
| **I11** | Groupe de **250 kVA** présenté comme un atout (P02) | Utilisé à **21 %** (P06) | **La fiche et les bons.** Le groupe est sous-chargé. |
| **I12** | Schéma : notation **après** le grand livre ; SIEM vers baie de sauvegarde (P03) | P07 : notation **avant** exécution ; P04 : baie d'archives **distincte** | **P07 et P04.** Le schéma est approximatif. |

---

## 6.2 Analyse détaillée des incohérences principales

### I1 — Le PUE : 1,4 annoncé vs 2,18 recalculé

**Déclaré** : « Notre salle de Douala est l'une des plus efficaces du pays, avec un PUE de 1,4 grâce à une climatisation de précision installée en 2019 » (P02).

**Constaté** : le recalcul à partir des compteurs P05, de l'inventaire P04 et des bons de gazole P06 donne **2,18** (fourchette 1,98 à 2,42). Même sans compter le groupe : **1,81**.

**Cause probable** : absence de sous-compteur (P13), ce qui fait que le compteur P05 inclut la climatisation et le local technique. La climatisation « de précision » de 2019 est peut-être mal réglée ou sous-dimensionnée.

**Pourquoi croire les mesures** : les compteurs P05 sont des relevés mensuels factuels (même non signés), l'inventaire P04 est mesuré aux PDU, et les bons P06 sont signés. La brochure P02 est un document commercial, non un document technique.

**Réponse possible à la DSI** : « Posez un sous-compteur un mois. Même sans compter le groupe, on obtient 1,81, loin de 1,4. »

### I2 — L'entraînement : hebdomadaire annoncé vs 370 exécutions facturées

**Déclaré** : « Réentraînement complet hebdomadaire (chaque dimanche) » (P07), soit **52 exécutions/an**.

**Constaté** : **370 exécutions facturées** en 2025 (P08), soit **× 7,1**.

**Cause probable** : une tâche planifiée quotidienne (cron, orchestration cloud) a été mise en place pour des tests ou des relances, et n'a jamais été désactivée.

**Nuance** : P07 date de septembre 2026, P08 de 2025. Il est possible que le rythme ait été corrigé entre-temps. Mais **la facture P08 est la seule source factuelle** sur 2025.

**Pourquoi croire la facture** : P08 est un document comptable. P07 est une fiche de spécification. Un écart de 7× ne peut pas s'expliquer par une simple différence de lecture.

**Réponse possible à la DSI** : « La facture P08 montre 370 exécutions en 2025. Si le rythme a été corrigé en 2026, tant mieux, mais le bilan 2025 doit refléter 370 exécutions. »

### I3 — Les sauvegardes : 45 jours annoncés vs 463 To utilisés

**Déclaré** : « Les sauvegardes sont conservées 45 jours sur la baie de sauvegarde de Douala, puis supprimées » (P09).

**Constaté** : **463 To utilisés** sur 480 (96 %) pour une base de 10,5 To (P04). Cela correspond à **44 « pleins »** équivalents, soit **39 semaines** (9 mois), pas 6,4 semaines (45 jours).

**Cause probable** : la politique de suppression n'est pas automatisée, ou elle existe mais ne fonctionne pas. Les vieilles sauvegardes s'accumulent.

**Pourquoi croire l'inventaire** : P04 est un inventaire physique (mesuré), P09 est une note d'exploitation (déclarative).

**Conséquences** : risque de saturation de la baie, coût énergétique inutile, risque de sécurité (données qui traînent).

### I4 — Les serveurs : 5 ans annoncés vs 8 serveurs plus vieux en service

**Déclaré** : « Les serveurs sont amortis sur cinq ans et remplacés à la fin de l'amortissement » (P09).

**Constaté** : **8 serveurs achetés en 2019 ou avant** sont toujours en service (P04), dont 4 de 2016. La politique de 5 ans n'est pas appliquée.

**Cause probable** : décommissionnement non réalisé, ou reporté. Les serveurs « à décommissionner » (statut P04) sont restés allumés.

**Pourquoi croire l'inventaire** : P04 liste les années d'achat, c'est factuel. P09 est une déclaration d'intention.

### I5 — La cuve : 2 000 L annoncés vs 4 bons qui dépassent

**Déclaré** : « Cuve de 2 000 litres » (P06 p.1).

**Constaté** : **4 bons dépassent** cette capacité :
- BL-1675 (12/06/2025) : 2 060 L
- BL-1710 (03/07/2025) : 2 140 L
- BL-1736 (08/08/2025) : 2 020 L
- BL-1757 (12/09/2025) : 2 250 L

**Total en trop** : 2 060 + 2 140 + 2 020 + 2 250 − 4 × 2 000 = **470 L**.

**Interprétation** : soit la cuve est plus grande que 2 000 L, soit il y a une **deuxième cuve** (ou des jerricans), soit le carburant est **détourné** vers un autre usage (contredit « uniquement le groupe » de P13).

**Non tranché** : on ne peut pas décider avec les pièces fournies. Il faut demander les **jaugeages** (avant/après chaque livraison) ou les **factures détaillées**.

**Impact** : la consommation de **21 680 L est une borne haute**. Si on retire les 470 L en trop, on obtient 21 210 L, soit **− 1,5 tCO2e**. Négligeable, mais à mentionner.

### I6 — La cuve pleine : déclaration vs livraison

**Déclaré** : « La cuve était pleine au 1er janvier et au 31 décembre 2025 » (P13).

**Constaté** : **1 430 L livrés le 3/1/2025** (P06). Si la cuve était pleine au 1/1, il faudrait qu'elle ait consommé 1 430 L en 2 jours, soit environ **99 h de marche** à la charge habituelle. **2 jours font 48 h.** C'est impossible.

**Interprétation** : soit la cuve n'était **pas pleine** au 1/1, soit la livraison du 3/1 correspond à **une autre période** (commande de décembre 2024, livrée en janvier). Dans les deux cas, **la déclaration P13 est inexacte**.

**Non tranché** : on ne peut pas décider avec les pièces fournies. Marge d'incertitude : **une cuve (2 000 L = 6,3 tCO2e)**.

**Impact** : si la cuve n'était pas pleine au 1/1, la consommation réelle de 2025 pourrait être **inférieure** (si on a consommé le stock de 2024) ou **supérieure** (si on a rempli plus que consommé). **Ne pas conclure sans les jaugeages.**

### I7 — « Chaque opération » vs « chaque requête »

**Déclaré** : « Chaque **opération** est analysée en temps réel par notre modèle de détection de fraude » (P02).

**Constaté** : « Toutes les **requêtes** passent par le modèle, **consultations de solde comprises**, parce que c'était plus simple à brancher » (P13). Les statistiques P10 montrent **40,6 % de consultations de solde** (157 597 973 sur 387 935 491 requêtes).

**Cause** : confusion entre « opération financière » (transfert, retrait, dépôt, paiement) et « requête » (toute demande, y compris consultation de solde).

**Pourquoi croire P10** : P10 est un fichier Excel fourni par l'entreprise, il liste les deux catégories séparément.

**Conséquences** : **40,6 % des notations sont inutiles** (pas de risque financier). Cf. C2.5 et C2.6.

### I8 — « Bloquée et le client est rappelé » vs 6 % rappelés

**Déclaré** : « Une opération suspecte est bloquée et le client est rappelé par notre centre d'appels » (P02).

**Constaté** : **6 % seulement** des alertes sont rappelées (23 900 rappels/mois sur 403 000 alertes, P13 recoupé avec P07). Les autres sont **libérées après 24 h**.

**Cause** : capacité du centre d'appels insuffisante (23 900 appels/mois ≈ 800/jour).

**Pourquoi croire P13 + P07** : P13 donne le nombre exact de rappels (23 900), P07 donne le taux d'alerte (2,1 %). Le croisement est cohérent.

**Conséquences** : **des fraudes passent** faute d'être traitées (cf. C2.8).

### I9 — « Plateforme sobre, documents à jour » vs les faits

**Déclaré** : « Le DSI estime que la plateforme est déjà sobre et que les documents transmis sont à jour » (P13).

**Constaté** : **toutes les incohérences I1 à I4** montrent le contraire :
- PUE réel 2,18 (pas 1,4).
- Entraînement 370 exécutions (pas 52).
- Sauvegardes 463 To (pas 45 jours).
- Serveurs de 2016 toujours allumés.

**Pourquoi croire les pièces** : les pièces factuelles (P04, P05, P06, P08) contredisent l'avis du DSI. Ce n'est pas une attaque personnelle : **le DSI n'a pas mesuré** ce qu'il affirme.

### I10 — « Le cloud coûte cher » vs < 1 % du bilan

**Déclaré** : « Le DSI souhaite que l'audit se concentre sur le cloud, qui coûte cher » (P13).

**Constaté** : le cloud pèse **moins de 1 % du bilan** :
- Entraînement : 2,5 t.
- Archives : 0,4 t.
- **Total : 2,9 t** sur 574 t.

**Coût financier** : 32 972 € HT pour 2025 (P08), ce qui est effectivement significatif pour la DSI, mais **n'est pas le premier poste carbone**.

**Pourquoi croire le bilan** : le bilan est le résultat de tous les calculs des volets 1 à 3. Le DSI confond **coût financier** et **coût carbone**.

### I11 — Groupe de 250 kVA présenté comme un atout vs 21 % de charge

**Déclaré** : « Notre groupe électrogène de 250 kVA prend le relais pendant les coupures » (P02), présenté comme un atout de fiabilité.

**Constaté** : le groupe fonctionne à **21,1 % de charge** (42,2 kW sur 200 kW), sous les 30 % recommandés par le constructeur (P06 p.2).

**Conséquences** : usure accélérée, mauvais rendement, émissions spécifiques élevées (1,08 kgCO2e/kWh contre 0,226 pour le réseau).

**Pourquoi croire P06** : P06 est la fiche technique du constructeur. P02 est la brochure.

### I12 — Le schéma d'architecture vs les pièces

**Déclaré** (P03, schéma DSI) :
- La notation de la fraude est **après** le grand livre.
- Le SIEM écrit vers la baie de sauvegarde.

**Constaté** :
- P07 : la notation est **avant** exécution (« donner un score de risque à chaque requête… avant exécution »).
- P04 : il y a une **baie d'archives SIEM distincte** de la baie de sauvegarde.

**Interprétation** : le schéma P03 est **approximatif**. Il donne une vue d'ensemble correcte (31 + 10 serveurs), mais les détails techniques sont faux.

**Pourquoi croire P07 et P04** : P07 est la fiche technique du modèle, P04 est l'inventaire.

---

## 6.3 Incohérences non tranchées

**I5 et I6** ne peuvent pas être tranchées avec les pièces fournies. Il faudrait :
- Les **jaugeages** de la cuve avant/après chaque livraison.
- Les **factures détaillées** du fournisseur de gazole.
- Une **deuxième cuve** (ou des jerricans) non mentionnée.

**Impact** : marge d'incertitude de **± 1 cuve (6,3 t)** sur le bilan gazole.

---

## 6.4 Concordances vérifiées

Toutes les pièces ne se contredisent pas ! Voici les **concordances vérifiées** (à citer pour montrer qu'on n'invente rien) :

| Concordance | Détail |
|---|---|
| Index P05 | Exacts sur les 12 mois (pas d'écart entre index fin et index début du mois suivant). |
| Opérations financières | 19,19 M/mois (P10) vs 19 M annoncés (P02) : cohérent. |
| Renouvellement téléphones | 36 mois (P04) vs 36 mois (P09) : conforme. |
| Application | 158 Mo (P09) vs 158 Mo (P10) : cohérent. |
| Heures de coupure | 125 h/mois (calcul) vs 112-132 h (P02) : cohérent. |
| h-GPU par exécution | 28 h (P08) vs 28 h (P07) : cohérent. |
| Nombre de serveurs | 31 + 10 (P03) vs 31 + 10 (P04) : cohérent. |

**Ces concordances sont importantes** : elles montrent que les pièces ne sont pas toutes fausses, et que l'audit n'est pas un jeu de massacre.

---

## 6.5 Synthèse

**12 incohérences** relevées, dont **10 tranchées** par les pièces et **2 non tranchées** (I5, I6).

**Les 5 incohérences les plus importantes** (à mettre en avant dans la soutenance) :

1. **I1 — PUE 1,4 vs 2,18** : écart de +56 %, la brochure est fausse.
2. **I2 — Entraînement 52 vs 370** : écart de × 7,1, le rythme réel est quotidien.
3. **I3 — Sauvegardes 45 j vs 463 To** : politique non appliquée, risque de saturation.
4. **I9 — « Plateforme sobre » vs les faits** : le DSI se trompe sur 4 points.
5. **I10 — « Auditer le cloud » vs < 1 %** : le DSI se trompe de cible.

**Le message clé** : **les pièces factuelles contredisent systématiquement les pièces déclaratives**. SanagaPay ne ment pas, mais **l'entreprise ne mesure pas ce qu'elle affirme**. C'est **le point le plus important de l'audit**.

---

## 6.6 Trois points à vérifier avant le rendu

1. **Les incohérences I5 et I6** (cuve) ne sont pas tranchées. À mentionner comme **limites** de l'audit, et à traiter avec des pièces supplémentaires si possible.
2. **L'incohérence I2** peut être nuancée : P07 date de septembre 2026, P08 de 2025. Le rythme a peut-être été corrigé. À mentionner.
3. **Le ton** doit rester **factuel et courtois**. Le DSI n'est pas incompétent : il n'a simplement pas mesuré. Ne pas en faire une attaque personnelle (le jury pourrait le sanctionner).

---

*Chapitre 6 — Incohérences relevées. Audit Green IT SanagaPay SP-03.*