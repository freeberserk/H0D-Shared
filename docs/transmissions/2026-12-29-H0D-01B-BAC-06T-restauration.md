# H0D-01B · BAC-06T · Ouverture de la sauvegarde restaurée

Le 29 décembre 2026, Foundry 14.368 avec CSB 6.1.2 a ouvert localement une copie de la [sauvegarde à froid du pilote](2026-12-29-H0D-01B-BAC-06T-redemarrage.md) sous un identifiant distinct. Les douze contrôles de relecture passent. Le monde restitue aussi les défauts de l’époque. BAC-06T et H0D-01B restent ouverts.

## Preuves

Le rapport privé `BAC-06T-Restauration-PR45.json` et le journal associé ont été rapprochés du rapport de redémarrage du pilote. Le script de restauration a reconnu les 127 fichiers à partir de l’empreinte de l’inventaire initial. Seuls le titre et l’identifiant du manifeste ont été adaptés sur la copie. Les 126 autres fichiers correspondent à la sauvegarde avant ouverture. Le contrôle du dossier du pilote n’a trouvé aucune différence avant installation de la copie.

| Vérification dans le monde restauré | Résultat |
|---|---|
| Acteurs de référence | 25 empreintes identiques |
| Jeton non lié du Rat | Empreinte de la fiche synthétique identique |
| Témoin Créature #45, révision 3034657917 | Système, cinq équipements, mesures et empreinte identiques |
| Témoin #46 créé plus tard | Absent comme attendu |
| Deux piles historiques | Cinq batteries chacune, stockage toujours absent |

Le témoin #45 retrouve ses 18/18 PV, sa DEF 11 et son DD 13. Le journal signale 186 propriétés préparées en trois passages. Ce contrôle vérifie la récupération des documents examinés avec les dépendances locales existantes. Il ne couvre ni les ressources externes, ni une réinstallation complète, ni Forge.

## Anomalies reproduites

Les deux mêmes fiches historiques échouent à la préparation avec le filtre de ressources sans garde. Le journal de la restauration contient deux erreurs compareText, 182 messages addScalar et cinq messages larger. Les décomptes correspondent au [relevé à froid](2026-12-29-H0D-01B-BAC-06T-redemarrage.md). Ce sont des occurrences dans le journal et non des nombres de personnages. Le [témoin #46 après F5](2026-12-29-H0D-01B-BAC-06T-f5-pr46.md) du pilote a été créé après cette sauvegarde.

## Versions et reprise

[TM #45](https://github.com/freeberserk/H0D-template-manager/pull/45) sur `h0d-01b/bac-06t-portee-delai` à `300a9bb9a973fb510fbd0661645ea87e2a76e602` a pour base `22685c2a353c62fea5cdf0eee62f6786d67a49e2`. [TM #46](https://github.com/freeberserk/H0D-template-manager/pull/46) sur `h0d-01b/bac-06t-filtre-stockage-ressources` à `30c8efe62f4a74eadb2fbce79b07287cf443f478` a pour base #45. Les deux PR restent en brouillon. Aucune exécution [Actions](https://github.com/freeberserk/H0D-template-manager/actions) trouvée au relevé pour push ou pull_request sur ces deux SHA. Aucun changement de code ni publication de version pendant cette vérification.

Tester uniquement la formule du filtre #46 sur les deux fiches concernées dans le monde restauré, avec contrôle préalable en mémoire, relecture après F5 et comparaison du journal. Conserver les quantités, les porteurs absents, la version historique, les objets et les PV. Préserver la sauvegarde de référence et le pilote. Reprendre séparément les autres erreurs de calcul. Aucune décision de migration, fusion, suppression ou intervention Forge.
