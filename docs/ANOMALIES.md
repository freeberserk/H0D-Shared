# Suivi des anomalies H0D V2

Mise à jour : 2026-12-14. Aucune des vingt anomalies de H0D-00 n'est déclarée définitivement clôturée. Le rapport original complet n'a pas été retrouvé, malgré consultation des échanges et fichiers accessibles. Les identifiants A01–A20 ci-dessous proviennent du bilan historique H0D-01B ; leur association aux descriptions originales n'est pas garantie. Ne pas remplacer l'audit original par une reconstruction. Source : [bilan original](../H0D-01B-Bilan.md), [P0](P0.md), [transmission 01B](transmissions/2026-12-14-H0D-01B.md).

| ID de suivi repris du bilan | État vérifiable | Description originale |
|---|---|---|
| A01 | Protections partielles P0 en PR, tests ciblés réussis ; non fusionné | À récupérer de H0D-00 |
| A02 | Protections partielles P0 en PR, tests ciblés réussis ; non fusionné | À récupérer de H0D-00 |
| A03 | Protections partielles P0 en PR, tests ciblés réussis ; non fusionné | À récupérer de H0D-00 |
| A04 | Risques transactionnels ouverts ; aucun patch | À récupérer de H0D-00 |
| A05 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A06 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A07 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A08 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A09 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A10 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A11 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A12 | Risques transactionnels ouverts ; aucun patch | À récupérer de H0D-00 |
| A13 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A14 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A15 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A16 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A17 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A18 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A19 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A20 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |

## Risques confirmés indépendamment de la correspondance Axx

Voir preuves de code et fonctions dans [P0.md](P0.md). Suppressions prématurées d'Actors et Items : chemins protégés dans les trois PR, pas tous les chemins de maintenance. Dédoublonnage bibliothèque, associations par index, créations partielles, concurrence : ouverts. Perte/duplication de loot lors d'une livraison suivie d'un échec de persistance ; achats concurrents même acheteur/marchands distincts ; interruption ou compensation insuffisante : ouverts H0D-10/11. Aucun journal durable opérationnel dans ce lot.

## Anomalies supplémentaires de la recette BAC (identifiants de suivi proposés dans la conversation)

| ID | Observation / preuve | État et action |
|---|---|---|
| BAC-ANO-01 | DEF calculée ERROR sur cinq Actors ; huit équipements sans H0D_Armure_Amelioration_Defense_Total ; Brok : conteneur DEF=3, agrégat et DEF totale ERROR | Ouvert, priorité haute ; BAC-06F |
| BAC-ANO-02 | addScalar avec undefined dans les calculs attaque / armure ; 42 emplacements de 14 Items sans champs d'amélioration | Ouvert, priorité haute ; distinguer initialisation et ordre de calcul |
| BAC-ANO-03 | 41 visibilityFormula contenant le délimiteur de formule dynamique, erreurs Unexpected operator { observées ; 7 templates | Ouvert ; vérifier syntaxe CSB et corriger isolément après diagnostic |
| BAC-ANO-04 | 55 warnings dans le Catalogue 0.1.37 avec Equipment Builder désactivé ; contenu non inspecté | Ouvert, priorité à établir |
| BAC-ANO-05 | Libellé Conseil « Adopter » ; MJ demande « Adapter » | Demandé, non modifié ; garder API historique |

Détail BAC-ANO-03 : Arme 7 ; Armure 3 ; Don/Talent 19 ; Objet 1 ; Ressource 1 ; Arme machine 3 ; Pièce détachable 7 ; Modificateur et quatre templates Actor 0. Le comptage n'est pas un audit complet des autres formules.

## Résolutions partielles / faux négatifs

- Windows : npm check et un test vendor échouaient à cause du chemin URL en .pathname ; correction fileURLToPath dans deux fichiers, 25/25 et syntaxe OK, CI Shared réussie. Résolu dans le dépôt source, pas une clôture Axx.
- Faction CI initiale : assertion textuelle historique, correctif au second commit, CI réussie.
- Profil pillard-recrue retiré du registre actif ; erreur du premier script BAC, remplacé par sang-neuf-rouge, aucun patch fonctionnel.
- Token du Rat : premier contrôle taille false, relecture après synchronisation 1×1 ; résultat fonctionnel confirmé, cause exacte du faux négatif non démontrée.
- Flags autres scopes : écart au premier test Actor fraîchement créé ; test après rechargement confirme conservation CSB ; cause initiale non démontrée.
- Brok : neuf propriétés d'amélioration ajoutées sur un Item jetable et persistées ; total calculé=0 et colonne conteneur=3. DEF agrégée toujours ERROR. Correction expérimentale insuffisante ; ne pas fermer BAC-ANO-01/02.

Références : [ticket CSB #541](https://gitlab.com/custom-system-builder/custom-system-builder/-/work_items/541) ; [changelog](https://gitlab.com/custom-system-builder/custom-system-builder/-/blob/main/CHANGELOG.md). Les fixes 6.1.0 (ordre/initialisation), 6.1.1 (colonnes cachées), 6.1.2 (formules non textuelles) sont des indices pertinents, pas la preuve que notre cas est résolu.
