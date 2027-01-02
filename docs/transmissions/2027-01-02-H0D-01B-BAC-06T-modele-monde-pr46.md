# H0D-01B · BAC-06T · Modèle Créature #46 du monde restauré

## Résultat du 2 janvier 2027

**PASS sur la restauration locale PR45.** Foundry 14.368, CSB 6.1.2 et Template Manager 1.7.47. Rapport privé `BAC-06T-PR46-Modele-Monde.json` et journal de rechargement. Suite de la [vérification du fichier servi](2027-01-02-H0D-01B-BAC-06T-service-pr46.md). Les [références des PR](2027-01-02-H0D-01B-BAC-06T-formules-historiques.md) restent inchangées. #41 à #46 sont en brouillon.

Le fichier `data/templates/H0D_Actor-template-creature-v1.29.json` correspond à [TM #46](https://github.com/freeberserk/H0D-template-manager/pull/46) au commit `30c8efe62f4a74eadb2fbce79b07287cf443f478`. Le modèle enregistré dans la restauration passe de 3034657913 à 3034657918. Seuls huit changements d’expression et la révision étaient attendus. L’empreinte canonique du bloc `system` après rechargement correspond à celle du fichier #46, `70071fc1216ab2b5d4ad00377f0e98e5999d642bd5d0c786d2d50ca1a2ea8224`.

- Huit contrôles réussis immédiatement et huit après F5. Le contenu hors périmètre du modèle, la liste des documents, le jeton et les témoins restent conformes.
- Les 25 fiches et le jeton non lié ont les mêmes empreintes de source et les mêmes bilans qu’avant la mise à jour. Les 26 bilans concordent aussi avec le relevé précédent. Aucun acteur synchronisé par le script.
- Le journal couvre l’initialisation et les 46 mêmes documents que les deux [relevés précédents](2027-01-02-H0D-01B-BAC-06T-chargement-lot.md). Aucune occurrence de `addScalar` ou de `larger`. Un avertissement CSB subsiste pour `H0D_Objet_Charge_Totale` sur un objet du monde. Les avertissements de compatibilité et de dimensions de fenêtre sont distincts.

## Portée et suite proposée

Le fichier du module est commun aux mondes de cette installation. La validation du modèle enregistré porte uniquement sur la restauration. Comparer les inventaires et les versions dans le pilote et H0D Test avant tout transfert. Identifier les éventuels cas PNJ spécifiques au monde v1.29. Préserver les données propres à H0D Test, vérifier les écarts et les doublons, puis contrôler la reprise des données du pilote selon la [décision du MJ](../DECISIONS.md). BAC à sable reste exclu.

Aucun transfert, nettoyage, changement de statut des PR ou déploiement sur Forge. Le pilote et les sauvegardes sont conservés.
