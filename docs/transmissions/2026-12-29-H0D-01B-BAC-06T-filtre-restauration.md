# H0D-01B · BAC-06T · Filtre des ressources sur les deux fiches restaurées

Le 29 décembre 2026, les deux acteurs qui échouaient à la préparation terminent le chargement après F5 avec le seul filtre de ressources modifié dans le [monde de restauration](2026-12-29-H0D-01B-BAC-06T-restauration.md). La correction ciblée passe. Les autres erreurs de formule restent ouvertes.

## Périmètre et preuves

Foundry 14.368 et CSB 6.1.2 en local. Rapport privé `BAC-06T-Restauration-Filtre.json` et journaux console avant et après rechargement. Formule de [TM #46](https://github.com/freeberserk/H0D-template-manager/pull/46), branche `h0d-01b/bac-06t-filtre-stockage-ressources` à `30c8efe62f4a74eadb2fbce79b07287cf443f478` sur `h0d-01b/bac-06t-portee-delai` à `300a9bb9a973fb510fbd0661645ea87e2a76e602`. Seul le filtre PJ du conteneur de ressources issu de `data/templates/H0D_Actor-template-creature-v1.29.json` a été repris. Les deux fiches conservent leur révision historique 3034657910. Aucun changement de code pendant ce relevé.

Les deux prévisualisations passent, puis les huit contrôles des deux fiches juste après écriture et les douze contrôles après F5. Chaque fiche termine la préparation de 329 propriétés en trois passages. Chacune garde ses onze objets, cinq batteries sans stockage et hors du conteneur PJ, 0/18 PV, DEF 11 et DD 13. Les 24 autres références, le témoin #45 et la liste des documents sont intacts dans le périmètre contrôlé. Aucun porteur n’a été déduit.

## Comparaison des journaux de chargement

| Occurrences | Avant | Après F5 |
|---|---:|---:|
| Échecs de préparation d’acteur | 2 | 0 |
| compareText | 2 | 0 |
| addScalar | 182 | 190 |
| larger | 5 | 5 |

Les huit occurrences addScalar supplémentaires correspondent exactement aux sources des calculs de DEF masquée et affichée des deux fiches, quatre par fiche, déjà observées en prévisualisation. Ces fiches atteignent désormais ces calculs. Le dernier journal contient 79 occurrences d’attaque, 106 de DEF, cinq de portée et cinq de délai. Ces nombres comptent des messages, pas des fiches. Le filtre ne corrige pas les formules d’équipement.

## Décision de fin de recette locale

Consigne et précisions du MJ du 29 décembre 2026. Après validation de l’ensemble des tests locaux, conserver **H0D Test** comme unique monde de test H0D. Retirer alors les trois mondes locaux **BAC-06T - Restauration PR45**, **H0D Test - Pilote securite PV** et **H0D Test - PNJ v1.29**. **BAC à sable**, sous worldbuilding, est explicitement exclu. Cette consigne ne vise ni les archives de sauvegarde ni Forge. Aucune suppression effectuée à ce jalon.

## Reprise

Comparer en mémoire sur les révisions existantes les formules ciblées de TM #42 à #45 et les entrées historiques manquantes, avec contrôle des résultats connus et des champs personnalisés. Ne pas étendre le changement aux autres mondes. Le résultat ne valide pas H0D-01B ni Forge. Les PR fonctionnelles restent en brouillon. Aucune exécution [Actions](https://github.com/freeberserk/H0D-template-manager/actions) trouvée sur les SHA de #44 à #46 pour push ou pull_request au relevé. Aucune fusion, publication ni migration générale.
