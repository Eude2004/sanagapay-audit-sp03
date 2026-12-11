# Banque de 25 questions du jury (avec réponses modèles)

**Règle** : chaque question peut être posée à **n'importe quel membre**. Toutes les réponses citent une pièce.

---

## Volet 1 — Infrastructure et énergie

### Q1. « D'où vient 2,18 ? »

**Réponse** : « Le PUE de Douala a été recalculé en 7 étapes. Le compteur P05 donne 306 781 kWh réseau, mais il ne compte pas le groupe. Les bons P06 donnent 21 680 L de gazole, ce qui permet de résoudre un système à 2 inconnues (puissance du bâtiment P et heures de marche H). On trouve P = 42,2 kW et H = 1 498 h. Le groupe a produit 63 296 kWh. PUE = (306 781 + 63 296) / 169 567 = 2,18. Même sans le groupe, on obtient 1,81, loin de 1,4. »

### Q2. « La DSI conteste le PUE. Que répondez-vous ? »

**Réponse** : « Posez un sous-compteur un mois. Même sans compter le groupe, on obtient 1,81, loin de 1,4. Le compteur P05 inclut la climatisation et le local technique, qui ne sont pas de l'énergie IT. C'est pour ça qu'il faut un sous-compteur. »

### Q3. « Pourquoi la consommation de gazole est-elle fiable ? »

**Réponse** : « Les bons sont signés, la cuve était pleine au 1/1 et 31/12 selon P13, et les 125 h/mois recoupent les 112-132 h de la brochure P02. Limites : 4 bons dépassent la capacité de 2 000 L (I5), et la déclaration P13 sur la cuve pleine est probablement inexacte (I6). Marge d'incertitude : ± 1 cuve = 6,3 t. »

### Q4. « Combien de serveurs sont sous-utilisés ? »

**Réponse** : « 19 sur 41 ont un CPU moyen ≤ 10 % sur 30 jours. Ça inclut 4 serveurs de 2016 (ancienne plateforme, 1-2 % de CPU) toujours allumés, et 10 serveurs à Yaoundé (4-9 %) qui ne sont jamais activés en production. »

### Q5. « Pourquoi ne pas fermer Yaoundé ? »

**Réponse** : « Le régulateur exige un plan de continuité (P13). On ne peut pas fermer, mais on peut passer en veille tiède : base répliquée, applications éteintes. Ça économiserait 6,6 t/an. Il faut aussi tester la bascule (dernier exercice 2022, délai de 4 h accepté). »

---

## Volet 2 — IA et données

### Q6. « D'où viennent 370 exécutions ? »

**Réponse** : « C'est la somme de la colonne "Exécutions d'entraînement" de P08, la facture cloud. Le nombre suit le nombre de jours du mois (30, 31 ou 32), ce qui suggère une tâche planifiée quotidienne qui n'a jamais été désactivée. »

### Q7. « Précision 7 %, rappel 81 %, qu'est-ce que ça veut dire ? »

**Réponse** : « Précision 7 % : sur 100 alertes, 7 sont de vraies fraudes, 93 sont fausses. Rappel 81 % : sur 100 fraudes, 81 sont trouvées, 19 passent. C'est un modèle qui trouve beaucoup mais qui alerte trop. »

### Q8. « Que vaut ce modèle ? »

**Réponse** : « Il trouve 81 % des fraudes, mais 93 alertes sur 100 sont fausses. Comme le centre d'appels ne rappelle que 6 % des alertes, le blocage n'est souvent qu'un retard de 24 h avant libération. Il faut d'abord régler le seuil, exclure les soldes, et traiter les alertes, avant d'ajouter un grand modèle de langage. »

### Q9. « D'où viennent les 463 To de sauvegardes ? »

**Réponse** : « P04, onglet Stockage, baie de sauvegarde. Ça représente 44 "pleins" équivalents, soit 39 semaines de conservation, alors que la politique P09 affiche 45 jours (6,4 semaines). La politique n'est pas appliquée. »

### Q10. « Pourquoi 40,6 % des requêtes sont des soldes ? »

**Réponse** : « P13 : "parce que c'était plus simple à brancher". Les consultations de solde n'ont pas de risque financier. Les exclure réduirait de 40,6 % l'empreinte de la notation (≈ 2,8 t/an). »

---

## Volet 3 — Sécurité et durée de vie

### Q11. « Pourquoi les téléphones pèsent-ils si lourd ? »

**Réponse** : « La fabrication domine (cours diapo 11). Le LOT-2023 de 13 242 téléphones, amorti sur 36 mois, pèse 350 t pour 2025. C'est 61 % du bilan. C'est le premier levier d'action. »

### Q12. « Pourquoi 3 ans et pas plus ? »

**Réponse** : « C'est le cycle réel constaté dans P04 (LOT-2020 → LOT-2023 → LOT-2026). Il est conforme à la politique P09 (36 mois). Mais 80 % des téléphones retirés fonctionnaient encore (P13). On peut allonger à 60 mois, avec 148 t/an d'économie. »

### Q13. « Quels sont les risques de fin de vie ? »

**Réponse** : « 25 021 téléphones vendus au ferrailleur sans réinitialisation, et 40 serveurs avec disques non effacés à Bonabéri. Risque de fuite de données majeur. Recommandation : effacement certifié NIST SP 800-88, filière agréée, réemploi. »

### Q14. « L'app v5, c'est une bonne idée ? »

**Réponse** : « La v5 est une décision de sécurité légitime (bibliothèque récente). Mais elle exclut 121 440 clients sous Android ≤ 11, et pourrait induire une obsolescence de 963 à 2 889 t (hors périmètre). Recommandation : version "lite" compatible Android 8-11, ou report si possible. »

### Q15. « Pourquoi l'app pèse 158 Mo ? »

**Réponse** : « Elle est passée de 60 Mo (v3.0, 2022) à 158 Mo (v4.8, 2025), soit × 2,6. Les 3 kits de suivi publicitaire, animations et vidéos d'accueil n'ont pas été mesurés (P13). Recommandation : mesurer, supprimer les traceurs, compresser. »

---

## Volet 4 — Bilan, plan d'action, DG

### Q16. « Quelle est l'incertitude du bilan ? »

**Réponse** : « 365 à 674 t (central 573). L'incertitude dominante est la fabrication des smartphones (40 à 90 kg/unité, soit ± 200 t). Les autres incertitudes (gazole, réseau, serveurs) sont plus faibles. »

### Q17. « Pourquoi 2,5 g par opération ? »

**Réponse** : « C'est la logique SCI : (E × I + M) / R, avec R = une opération financière. 573 t / 230,3 millions d'opérations = 2,49 g. C'est un indicateur comparable entre acteurs. »

### Q18. « Que répondez-vous au DG sur le projet 1 (assistant IA) ? »

**Réponse** : « Non sous cette forme. 10 944 kWh/an pour un grand modèle, contre 230 pour un petit (× 47). Et 70 % des opérations sont en USSD, donc ne peuvent pas utiliser l'assistant. Alternative : FAQ + petit modèle mesuré. »

### Q19. « Pourquoi refuser le remplacement des téléphones ? »

**Réponse** : « Le parc a été acheté en octobre 2026, il a 2 mois (P04). Le remplacer = 1 110 t, soit près de 2 ans du bilan 2025. Et 80 % des téléphones retirés fonctionnaient encore. Alternative : garder 60 mois, réparer avant de remplacer, faire de la durée de vie un argument de marque. »

### Q20. « Pourquoi ne pas réentraîner toutes les heures ? »

**Réponse** : « 245 280 h-GPU, 28 GPU occupés en permanence, 58 t et 698 000 € par an. Le gain mesuré est < 0,3 pt de rappel/semaine. C'est l'exemple type de l'effet rebond. Alternative : hebdo, avec mesure du rappel. »

---

## Questions transverses

### Q21. « Avez-vous utilisé l'IA ? »

**Réponse** : « Oui, pour structurer, reformuler et vérifier les calculs. C'est déclaré en annexe B. Nous pouvons refaire chaque calcul à la main. Les fiches P12 sont nos observations réelles, pas inventées. »

### Q22. « Qu'avez-vous appris que vous ne saviez pas ? »

**Réponse** : « Que le cloud est un faux levier : il pèse < 1 % du bilan, alors que la fabrication des téléphones pèse 61 %. Et que les incohérences entre pièces sont systématiques : la brochure, la note d'exploitation et le DSI se trompent sur 4 points majeurs. »

### Q23. « Que feriez-vous avec 10 000 € ? »

**Réponse** : « 3 actions immédiates à coût nul : effacement (sécurité), extinction des serveurs 2016 (5,2 t/an), réentraînement hebdo (2,1 t + 25 300 €). Avec 10 000 €, je financerais l'effacement certifié et la filière agréée. »

### Q24. « Quel est le risque le plus urgent ? »

**Réponse** : « La sécurité des données : 25 021 téléphones et 40 serveurs non effacés. Un incident coûterait bien plus cher que les 57 200 € de reprise au ferrailleur. C'est la priorité 1 du plan d'action. »

### Q25. « Comment voyez-vous SanagaPay en 2028 ? »

**Réponse** : « Si le plan d'action est mis en œuvre : PUE < 1,8, durée de vie des téléphones à 60 mois, réentraînement hebdo, Yaoundé en veille tiède. Objectif : 1,5 gCO2e/opération (contre 2,49 aujourd'hui), soit -40 %. SanagaPay deviendrait un exemple de numérique responsable en Afrique centrale. »

---

*Banque de 25 questions — Audit Green IT SanagaPay SP-03.*