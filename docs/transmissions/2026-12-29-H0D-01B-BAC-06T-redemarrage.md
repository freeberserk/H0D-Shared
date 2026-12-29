# H0D-01B · BAC-06T · Redémarrage et filtre des ressources

Le 29 décembre 2026, le pilote local sous Foundry 14.368 et CSB 6.1.2 retrouve le témoin de [TM #45](https://github.com/freeberserk/H0D-template-manager/pull/45) à `300a9bb9a973fb510fbd0661645ea87e2a76e602` après redémarrage. H0D-01B et BAC-06T restent ouverts.

## Preuves et limites

Rapport privé `BAC-06T-PR45-Redemarrage.json` et journal associé, comparés au [contrôle F5](2026-12-29-H0D-01B-BAC-06T-f5-pr45.md) et à la [recette sur copies](2026-12-29-H0D-01B-BAC-06T-recette.md). Le contrôle hors ligne du seul monde pilote rapporte 127 fichiers identiques entre source, sauvegarde et recopie isolée. C’est le pilote original qui a rouvert. L’ouverture effective de la restauration et la disponibilité de toutes les dépendances dans un environnement séparé restent à tester.

Les neuf contrôles de relecture passent. Les 25 acteurs de référence et le jeton non lié du Rat conservent leurs empreintes. L’empreinte du jeton couvre ici sa fiche d’acteur synthétique. Le témoin supplémentaire enregistré avec la révision 3034657917 conserve le système et les cinq équipements contrôlés après F5, 18/18 PV, DEF 11, DD 13, trois attaques à +4 et aucun calcul manquant. Le journal indique 186 propriétés préparées en trois passages. Ce contrôle concerne le témoin enregistré et ne valide pas une migration générale.

## Anomalies encore observées

Les deux piles comportent toujours cinq batteries chacune sans propriété de stockage. Le journal contient deux erreurs compareText et deux formules de filtre PJ non calculables. Les lignes du journal sont moins détaillées que celles du F5. Le rattachement individuel des échecs de préparation est documenté dans le bilan F5. Le chargement du monde contient aussi 182 messages addScalar et cinq messages larger, comme après F5. Le modèle complet n’a pas été appliqué à toutes les fiches.

## Proposition de correction

La [PR TM #46](https://github.com/freeberserk/H0D-template-manager/pull/46) est en brouillon sur `h0d-01b/bac-06t-filtre-stockage-ressources` à `30c8efe62f4a74eadb2fbce79b07287cf443f478`, basée sur `h0d-01b/bac-06t-portee-delai` à `300a9bb9a973fb510fbd0661645ea87e2a76e602`. Dans `data/templates/H0D_Actor-template-creature-v1.29.json`, révision 3034657918, le filtre du seul conteneur de ressources compare le stockage à PJ avec une chaîne vide de repli pour une valeur absente ou nulle. La pile sans porteur reste dans les données et reste hors de la liste PJ. Aucune attribution automatique. Le test `tests/creature-v1-29-combat-sheet.mjs` contrôle ce changement et les 21 actions inchangées.

Registre, fiche et 18 tests Node réussis localement. Les deux fichiers sur la branche ont été comparés aux versions testées. Aucune exécution [Actions](https://github.com/freeberserk/H0D-template-manager/actions) trouvée sur le SHA de #46 pour push ou pull_request au relevé. Le banc simulé passe douze variantes. Le moteur CSB réel reste à vérifier.

## Reprise

Tester #46 sur des copies en mémoire des deux fiches, dans les cas absent, nul, vide, PJ, Monture et mixte. Vérifier la visibilité, les quantités, les PV et les autres calculs. Contrôler ensuite la persistance du correctif retenu et l’ouverture de la restauration isolée. Aucun choix de porteur historique, nettoyage, déploiement, fusion ou publication de version. Forge Test reste en attente.
