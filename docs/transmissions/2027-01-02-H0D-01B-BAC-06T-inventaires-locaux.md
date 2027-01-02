# H0D-01B · BAC-06T · Comparaison des trois mondes locaux

## Résultats du 2 janvier 2027

Inventaires privés du pilote sécurité PV, de H0D Test et de PNJ v1.29. Trois lectures terminées, listes stables et aucune erreur de collecte. Aucune écriture dans Foundry. Même environnement déclaré, Foundry 14.368, CSB 6.1.2 et sept modules H0D actifs dont Template Manager 1.7.47. Ces lectures complètent le [test #46 dans la restauration](2027-01-02-H0D-01B-BAC-06T-modele-monde-pr46.md).

| Monde | Documents | Acteurs dont modèles | Fiches Créature | Fiches Créature présentant au moins un calcul manquant | Jetons toutes scènes |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pilote sécurité PV | 83 | 34 | 27 | 10 | 4 |
| H0D Test | 69 | 21 | 14 | 10 | 8 |
| PNJ v1.29 | 51 | 18 | 11 | 7 | 6 |

Les empreintes du bloc `system` du modèle Créature correspondent, pour H0D Test, au fichier v1.28 de la base testée, pour PNJ v1.29 à [la révision intermédiaire de #41](https://github.com/freeberserk/H0D-template-manager/commit/1531778b790d35b20209fea67aa5ec3b9adcbc18) et pour le pilote à [la tête de #41](https://github.com/freeberserk/H0D-template-manager/commit/4696063efba790c92aaeda746d8b74439fbd2cfe). Le fichier commun du module et les modèles stockés dans les mondes sont indépendants. Les calculs manquants relevés ne sont pas un décompte d’erreurs de console.

## Risques et limites

- Comparaison par type et identifiant, contenu normalisé hors métadonnées racine `_stats`. Les 69 documents de la cible sont présents dans le pilote. 65 empreintes sont identiques. Les écarts concernent le modèle Créature, deux fiches dont un témoin et une scène. Les deux références de jeton du pilote figurent dans la scène de la cible qui possède quatre autres jetons non liés. Le détail des positions et des données individuelles reste à examiner.
- Les 14 documents propres au pilote comprennent deux fiches sans marqueur de test, onze témoins probables et un dossier technique. Ce marquage n’autorise ni inclusion ni suppression automatique.
- PNJ v1.29 partage 51 identifiants avec H0D Test, dont 47 contenus identiques. Écarts sur le modèle, deux fiches et une scène. Les identifiants communs ne suffisent pas à exclure des données spécifiques.
- Aucun lien manquant détecté par les contrôles partiels. Le compendium local a été identifié par sa collection, sans comparaison de son contenu. Les réglages, utilisateurs, messages, ressources externes et autres données hors inventaire n’ont pas été comparés. Ces inventaires ne remplacent pas une sauvegarde.

## Suite

Conserver H0D Test comme cible et comparer les données divergentes en lecture seule. Simuler les calculs avec #46 sur les copies des cas spécifiques. Vérifier le compendium, sauvegarder les mondes et distinguer les données utiles des témoins avant la reprise prévue dans [DECISIONS](../DECISIONS.md). Aucun changement des PR, aucune synchronisation, suppression ou opération sur Forge.
