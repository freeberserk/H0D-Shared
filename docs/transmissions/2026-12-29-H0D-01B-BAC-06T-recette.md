# H0D-01B · BAC-06T · Recette du modèle Créature sur copies

Le 29 décembre 2026, sur Foundry 14.368 et Custom System Builder 6.1.2, la simulation locale réussit dans les 28 scénarios avec entrées complétées. Le modèle seul laisse des calculs absents dans huit cas. BAC-06T et H0D-01B restent ouverts.

## Version et preuves

La [PR Template Manager #45](https://github.com/freeberserk/H0D-template-manager/pull/45) reste en brouillon sur `h0d-01b/bac-06t-portee-delai` à `300a9bb9a973fb510fbd0661645ea87e2a76e602`. Sa base #44 est `h0d-01b/bac-06t-bonus-equipement` à `22685c2a353c62fea5cdf0eee62f6786d67a49e2`. Le modèle `data/templates/H0D_Actor-template-creature-v1.29.json` de révision 3034657917 a été reconstitué en mémoire à partir de #41. Empreinte SHA-256 vérifiée `cd647feaac34e2bc8cd3f0aeb19a764e404e60f9a1f2c8930f56eea850af25cb`.

Les deux contrôles locaux du registre et de la fiche passent, ainsi que les 18 tests Node. Aucune exécution [Actions](https://github.com/freeberserk/H0D-template-manager/actions) trouvée sur ce SHA pour push ou pull_request au relevé. Aucun changement de code, de branche fonctionnelle ou de version publiée pour ce bilan.

Preuves privées du 29 décembre conservées hors dépôt dans `BAC-06T-Recette-PR45.json` et le journal console associé. Voir aussi le [test des traits positifs](2026-12-29-H0D-01B-BAC-06T-portee.md).

## Résultats

Chaque scénario comprend la construction et une nouvelle préparation. Le journal confirme les 108 passages dans l’ordre prévu. Les 25 acteurs Créature du pilote et un jeton non lié couvrent 74 lignes d’attaque et 49 de protection, comptées une fois par cas.

| Mesure | Modèle seul | Avec entrées complétées |
|---|---|---|
| Scénarios | 26 témoins | 28 simulations, dont quatre variantes de stockage |
| Calculs absents à la construction | 213 répartis sur huit cas | 0 |
| Calculs absents à la préparation suivante | 213 sur les mêmes cas | 0 |
| Filtre de stockage | Deux piles sans porteur, erreur compareText | Deux choix testés séparément pour chaque pile, aucune erreur observée |
| Contrôles sur copies complétées | Sans objet | 338 sur 338 |

Les calculs manquants sont des résultats dépendants, pas autant de champs à créer. Le plan `planEquipmentImprovementDefaults` ajoute neuf champs vides sur chacune de 16 armes et sept protections des acteurs du monde, soit 207 entrées. Le jeton du Rat compte deux armes supplémentaires dans la simulation, soit 18 entrées comptées séparément. Trois fiches reçoivent le DD par défaut du modèle sur copie. Pas de remplacement des entrées existantes. Ces résultats ne prescrivent aucune écriture dans un delta de jeton.

Les traces compareText et equalText du journal renvoient toutes aux témoins sans stockage, y compris les relectures du diagnostic. La quantité reste de cinq dans chaque pile. Le filtre PJ affiche les piles en variante PJ et les masque en variante Monture. Aucun porteur historique n’est déduit. Le choix reste à confirmer avant toute réparation de ces piles.

Les valeurs de PV, défense et DD des copies complétées correspondent aux références. Les sources et la liste des documents sont intactes. Les huit copies nommées Conseil et F5 sont dans le dossier technique. Seul l’original d’Eron porte le marqueur unique et le générateur propose de l’ouvrir. Aucune suppression.

## Reprise

Tester la persistance de la révision sur un témoin isolé après F5, avec contrôle de la source et des équipements. Vérifier ensuite redémarrage, sauvegarde et restauration avant toute réparation historique. Aucun test de restauration ou de décompte en combat dans cette simulation. Les limites des protections PV et le traitement des jetons restent ouverts. Aucune nouvelle décision MJ ni validation BAC, migration, fusion, publication ou opération Forge.
