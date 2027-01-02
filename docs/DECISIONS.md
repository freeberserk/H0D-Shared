# Décisions et arbitrages MJ

Mise à jour : 2026-12-14. Les décisions ci-dessous proviennent du prompt utilisateur H0D-01B V1, §3 et §5, qui atteste la validation explicite de H0D-01A et des D01–D06. La correspondance exacte de chaque identifiant D01–D06 avec son libellé original doit être retrouvée dans « Prompts » ; elle n'est pas réinventée. Voir aussi H0D-01 V2, §3.

| Décision confirmée par le MJ | État de réalisation |
|---|---|
| Conserver les onze modules Foundry ; dépôt distinct H0D-Shared sans module Core ni module Foundry supplémentaire | Dépôt importé ; aucun nouveau manifeste Foundry |
| Bibliothèque technique pure versionnée et embarquée dans les consommateurs ; contrats communs et versions indépendantes | Helpers / schémas RC ; seul pilote Catalogue |
| Adopter flags.h0d sous réserve de compatibilité technique ; préserver les flags et API historiques | BAC concluant pour accès directs dans les cas testés ; choix final de convention à consigner |
| Tokens liés pour PNJ uniques et marchands permanents | Cible validée, non mise en œuvre ici ; tests métier T-BAC-07 restant |
| Politique de liaison des Tokens génériques à déterminer après validation technique | Ouverte |
| Actors indépendants pour ennemis génériques | Cible ; Faction create historique testé ; Machine/Creature refontes futures |
| Conserver les créations valides lors d'un échec partiel | Helpers préparés ; exécution métier et reprise non implémentées |
| Archivage et nettoyage automatique conditionnel, configurable MJ, sauvegarde exploitable | Spécification ; conditions exactes H0D-12, aucune suppression active |
| Journal de transactions persistant sous responsabilité Loot | Schéma ; stockage, autorité, verrous, reprise et compensation futurs |
| Corrections individuelles et groupées des données historiques avec sauvegarde | Spécification ; pas de migration massive ni de suppression anticipée de « Migrer données sûres » |
| P0 anticipés autorisés lorsque risque confirmé ; BAC réel avant déploiement | Trois PR ouvertes ; validations limitées ; aucune autorisation de merge/release |
| Aucune migration automatique du monde de campagne | Respectée dans les travaux rapportés |
| Aucune donnée mécanique inventée ; MJ tranche les contradictions ; références canoniques persistées dans GitHub | Exigence permanente |
| Renommer « Adopter » en « Adapter » dans l'interface du Conseil | Demande explicite du MJ le 13/12 ; pas encore modifiée. Ne pas renommer l'API adopt() sans décision de compatibilité |
| Documentation durable dans Shared, à chaque clôture/interruption | Demande du 14/12 ; ce registre et transmissions. Aucun nouveau chantier fonctionnel |

## Choix techniques retenus dans les livrables (pas une nouvelle approbation MJ)

- Vendoring depuis SHA Git immuable, lock SHA-256, vérification hors ligne et inclusion explicite au ZIP. Raisons et alternatives rejetées : [INTEGRATION](INTEGRATION.md). Pas de npm publié, de sous-module obligatoire ni de téléchargement en jeu.
- Pilote Catalogue de diagnostic distinct : contractCertified:false, API historiques inchangées. PR #28.
- P0 conservatoires : suspendre update/replace d'un Actor correspondant plutôt qu'introduire une reconstruction destructrice ou un rollback non validé. Préserver skip et Faction create indépendant. [P0](P0.md).
- Garde-fou sharedFlagPatch : bacValidated:false par défaut ; prépare seulement un patch, aucune écriture. Les flags d'un Actor appartenant à un joueur ne sont pas une preuve d'autorisation.

## Arbitrages à ne pas considérer comme acquis

1. Confirmer explicitement l'usage de flags.h0d via lecture directe et update ciblé (getFlag/setFlag refusés en BAC), portée des écritures autorisées et maintien des garde-fous. Les « ok » de poursuite ne constituent pas une autorisation de fusion, de publication ou d'activation en production.
2. Choisir la politique de liaison générique et vérifier uniques/marchands dans leurs usages réels.
3. Définir les conditions du nettoyage (H0D-12), le stockage physique du journal (H0D-10), la compatibilité effective et les versions minimales futures.
4. Arbitrer le traitement des anomalies CSB avant production. Test comparatif CSB 6.1.2 réalisé sur BAC local ; voir décision de stabilisation et limites ci-dessous.
5. Validation MJ finale des P0, du pilote et des releases. Licence de Shared non retrouvée comme arbitrée ; dépôt public constaté, package privé, pas de release.
6. Rapprocher le texte exact de la roadmap et les vingt anomalies de l'audit original dans Prompts/H0D-00.

Toute nouvelle décision doit porter date, demandeur/validateur, formulation, source, impact et état. Une proposition reste une proposition jusqu'à accord explicite. Ne jamais corriger silencieusement une décision antérieure.

## Arbitrage de stabilisation du 14/12/2026 — validé MJ

Le MJ a répondu « c'est tout bon de mon coté » à la demande explicite de validation des principes : initialisation structurelle centralisée dans Template Manager ; appel commun des Builders concernés ; réparation ciblée sauvegardée sans recréer ; conservation intégrale des améliorations et personnalisations ; aucune modification mécanique ; affichage de la formule effective des dégâts et cartes chat sombres/dorées lisibles sans HTML parasite. Autorisation de développement en branches dédiées et PR brouillons, pas de fusion/release/Forge. Implémentation partielle : TM #39 et Faction #27, CI success, BAC candidat restant. Voir [transmission](transmissions/2026-12-14-H0D-01B-stabilisation.md). Ce n'est pas une validation finale de flags.h0d ni une ouverture des chantiers suivants.

## Retour MJ du 15/12/2026 — ergonomie validée, politique Tokens proposée

Le MJ valide l'ergonomie générale PNJ v1.29 et demande l'ouverture par défaut des catégories Combat (implémentation #41 1531778b, CI verte, template actualisé et conservation Maela testée). Le MJ indique ne pas être censé utiliser de Tokens non liés et suggère la liaison automatique des nouvelles créations PNJ/créatures/machines. Proposition technique à arbitrer : liaison par défaut à la création, identité indépendante par individu, pas de relink automatique existant. Ne pas assimiler cette suggestion à une autorisation de migration ou à une décision finale sur tous les cas. [bilan ciblé PNJ v1.29](transmissions/2026-12-15-H0D-01B-BAC-PNJ-bilan.md).

## BAC-06T — 28 décembre 2026

Consignes MJ reprises du suivi BAC-06T. Stabiliser d’abord le pilote local, puis vérifier le serveur de test Forge et enfin sécuriser la campagne. Health Estimate est volontairement hors périmètre sur ce pilote. Les remontées dans H0D-Shared portent sur les jalons significatifs. Aucune autorisation de fusion, publication ou migration ne découle de ces essais.

[Jalon Conseil du 28 décembre](transmissions/2026-12-28-H0D-01B-BAC-06T-conseil.md).

## Nettoyage des mondes locaux après validation · Décision MJ du 29 décembre 2026

Après validation de l’ensemble des tests locaux, conserver **H0D Test** comme unique monde de test H0D. Retirer alors les trois mondes locaux **BAC-06T - Restauration PR45**, **H0D Test - Pilote securite PV** et **H0D Test - PNJ v1.29**. **BAC à sable**, sous worldbuilding, est explicitement exclu. Cette consigne ne vise ni les archives de sauvegarde ni Forge. Aucune suppression effectuée à ce jalon.

### Transfert préalable au nettoyage · Précision du MJ consignée le 2 janvier 2027

**H0D Test** doit recevoir les données du **pilote sécurité PV** après validation locale. Conserver les deux mondes et leurs sauvegardes jusqu’à vérification du transfert. Comparer les inventaires et les références avant import pour identifier les doublons, les conflits et les témoins techniques. Préserver les données propres à H0D Test, sans écrasement implicite. Vérifier la réouverture, les références et les calculs dans H0D Test avant de retirer les trois mondes indiqués ci-dessus. **BAC à sable** reste exclu. Transfert et nettoyage en attente.
