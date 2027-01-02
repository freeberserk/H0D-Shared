# H0D-01B · BAC-06T · Relecture et modèle complet de TM #46

## Contrôle local du 2 janvier 2027

**PASS pour la relecture des 26 cas et la comparaison en mémoire.** Restauration PR45, Foundry 14.368, CSB 6.1.2, Template Manager 1.7.47. Rapport privé `BAC-06T-Redemarrage-PR46.json` et journal de console associé.

- Les 25 fiches historiques et le jeton non lié donnent les mêmes bilans qu’[après F5](2027-01-02-H0D-01B-BAC-06T-chargement-lot.md). Concordance des PV, DEF, DD et nombres d’attaques et de protections. Révisions et nombres d’objets attendus.
- Sur chaque copie temporaire, deux préparations avec le modèle complet de #46 donnent des bilans stables et conformes aux références. Les 26 séries de sept contrôles passent. Aucune entrée existante modifiée. Les témoins, le jeton, les sources et la liste des documents sont intacts dans le périmètre contrôlé.
- Les traces confirment 26 identifiants temporaires distincts et deux préparations par identifiant. Aucune erreur de calcul observée dans cette fenêtre. L’export débute au script. Il ne prouve ni le redémarrage du processus ni l’absence d’erreur à son initialisation. La charge totale d’un objet du monde reste absente, hors des 26 cas.

## Versions et limites

Les [références des PR #42 à #46](2027-01-02-H0D-01B-BAC-06T-formules-historiques.md) restent inchangées. Les PR #41 à #46 sont ouvertes en brouillon. La [comparaison GitHub](https://github.com/freeberserk/H0D-template-manager/compare/4696063efba790c92aaeda746d8b74439fbd2cfe...30c8efe62f4a74eadb2fbce79b07287cf443f478) couvre sept commits. Deux fichiers changent, le modèle et son test `tests/creature-v1-29-combat-sheet.mjs`.

Empreintes SHA-256 du fichier `data/templates/H0D_Actor-template-creature-v1.29.json` après normalisation des fins de ligne en LF, recoupées avec les sources GitHub.

| Usage | PR et commit | Empreinte |
| --- | --- | --- |
| Fichier servi par le module local | [#41](https://github.com/freeberserk/H0D-template-manager/pull/41) · `4696063efba790c92aaeda746d8b74439fbd2cfe` | `f4bc86c1738114359c8fce14b5e95afc290d140298281c8dcab0c3c7f14161fe` |
| Modèle complet en mémoire | [#46](https://github.com/freeberserk/H0D-template-manager/pull/46) · `30c8efe62f4a74eadb2fbce79b07287cf443f478` | `ae9a199a79e949c34d083038a7e4063ba419c47233c01b110a19a6db7a3e162b` |

## Reprise

Sauvegarder le fichier #41 et la restauration à l’arrêt. Tester de manière réversible le seul fichier de modèle #46 dans le module local, commun aux mondes de cette installation. Contrôler le fichier servi, le modèle enregistré dans le monde et le journal de chargement. Aucune synchronisation générale, aucun transfert, nettoyage, déploiement sur Forge ou changement de statut des PR à ce jalon.
