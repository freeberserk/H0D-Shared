# H0D-01B · BAC-06T · Essai intégré sur la restauration

## Résultat du 2 janvier 2027

**PASS pour le stockage et les bilans après F5.** Vérification du journal en attente. Rapport privé `BAC-06T-Restauration-Lot.json`, phase de relecture, Foundry 14.368, CSB 6.1.2, restauration locale PR45. Suite du [contrôle de la DEF](2027-01-02-H0D-01B-BAC-06T-def-f5.md).

Les PR de H0D-template-manager restent ouvertes en brouillon. Les révisions et fichiers concernés sont ceux du [relevé des formules historiques](2027-01-02-H0D-01B-BAC-06T-formules-historiques.md). Ce test porte sur les expressions ciblées et les compléments des entrées absentes. Aucune nouvelle version installée ou publiée pour cet essai.

| Contrôle | Résultat |
| --- | --- |
| Prévisualisations des fiches avant écriture | 25/25, aucun calcul manquant sur les deux passages |
| Périmètre modifié dans la restauration | 168 expressions, 207 champs absents sur 23 équipements, trois DD initialisés au défaut du modèle |
| Empreintes du contenu attendu avant et après F5, métadonnées de modification exclues | 25/25 à chaque lecture |
| Calculs après F5 | 25/25 fiches et un jeton non lié conformes, aucun calcul manquant ni erreur de diagnostic |
| Liste des documents, témoins et données propres du jeton | Contrôles réussis avant et après F5 |
| Erreurs transitoires de chargement | Journal du lot non reçu à ce jalon |

Les PV, maximums, DEF, DD et nombres d’attaques et de protections ont été recoupés avec les 26 références de la recette. Le jeton conserve ses deux attaques sans écriture sur la scène. Les changements concernent la seule restauration. La sauvegarde et le pilote sont conservés.

## Anomalie distincte

Le contrôle en lecture seule de l’objet du monde signale un calcul absent sur onze, `H0D_Objet_Charge_Totale`. Ce résultat est hors du verdict des 26 cas. Le précédent relevé privé `BAC-06T-hors-lot.json` montrait une quantité de 1 et une charge unitaire absente. La [fiche du Catalogue](https://github.com/freeberserk/H0D-catalogue/blob/cf7a4bbde0aea918c732fb99eb3950fc809d701f/data/catalogue-objets-artefacts.json#L1446) ne renseigne pas cette charge unitaire. Le défaut technique du modèle donne zéro sur copie. Aucune valeur métier choisie, aucune modification de l’objet.

## Reprise

Analyser le journal du chargement après écriture. Si nécessaire, refaire uniquement un rechargement du client en conservant la console. Comparer aux 190 occurrences `addScalar`, cinq `larger` et dix avertissements de propriétés non calculées du jalon précédent. Ne pas rejouer le lot. Un bilan final conforme ne certifie pas l’absence d’erreur intermédiaire. Aucune fusion, opération sur Forge, suppression ou reprise des données dans H0D Test à ce stade.
