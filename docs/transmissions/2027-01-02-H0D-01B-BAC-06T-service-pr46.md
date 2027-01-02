# H0D-01B · BAC-06T · Fichier #46 servi et modèle enregistré

## Résultats du 2 janvier 2027

**PASS pour le fichier du module local. Mise à jour du modèle du monde à tester.** Restauration PR45, Foundry 14.368, CSB 6.1.2 et H0D Template Manager 1.7.47. Rapport privé `BAC-06T-PR46-Service.json`. Les PR #41 à #46 sont ouvertes en brouillon. Les [références des branches](2027-01-02-H0D-01B-BAC-06T-formules-historiques.md) restent inchangées.

- Le module fournit `data/templates/H0D_Actor-template-creature-v1.29.json` de [TM #46](https://github.com/freeberserk/H0D-template-manager/pull/46) au commit `30c8efe62f4a74eadb2fbce79b07287cf443f478`. Lecture habituelle et lecture sans cache donnent le même SHA-256 après normalisation des fins de ligne, `ae9a199a79e949c34d083038a7e4063ba419c47233c01b110a19a6db7a3e162b`.
- Via `getTemplate("actor-creature")`, le modèle du monde est encore à la révision 3034657913. Son bloc `system` a la même empreinte canonique que celui de [TM #41](https://github.com/freeberserk/H0D-template-manager/pull/41) au commit `4696063efba790c92aaeda746d8b74439fbd2cfe`. L’empreinte du bloc est `0b157629cb1d63497670ae9356ef078a8af5502672ca3f64d94a7ea1501680f5`.
- Le fichier #46 porte la révision 3034657918. L’écart porte sur huit expressions du corps de fiche et la révision. Le nom et le chemin de la barre de PV concordent. Les 25 fiches et le jeton non lié donnent les mêmes bilans qu’au [contrôle précédent](2027-01-02-H0D-01B-BAC-06T-redemarrage-pr46.md). Les témoins et la liste des documents sont conformes.
- L’export de console contient le script de lecture et son résultat. Il ne couvre pas le démarrage. La charge totale de l’objet du monde reste absente. Aucun nouveau résultat sur les erreurs transitoires.

## Reprise

Sauvegarder l’état initial du modèle et limiter le test à `system.body` et `system.templateSystemUniqueVersion` sur le seul modèle Créature de la restauration. Vérifier la concordance avec le fichier du module, la conservation des fiches, du jeton et des témoins, puis la persistance après rechargement. Ne pas synchroniser l’ensemble des acteurs. Le remplacement du fichier dans le module local est commun aux mondes de cette installation. Son retour à #41 ne restaure pas les données d’un monde.

Aucun changement des PR, transfert vers H0D Test, nettoyage ou déploiement sur Forge à ce jalon.
