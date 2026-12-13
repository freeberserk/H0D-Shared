# Bilan de livraison H0D-01B

Commit local exact : `70d96d083dc9cff47df9000d70f6b55f0de62531`

# H0D-01B — Bloc de transmission pour « Prompts »

Statut : implémentation partielle, validation technique locale et CI réussie, validation réelle Foundry absente, aucune production. Dépôt cible freeberserk/H0D-Shared inaccessible (404 ; ne prouve pas l'absence). L'action GitHub de création de dépôt n'est pas exposée malgré les permissions de push sur les onze existants. Livraison en dépôt Git local importable (bundle) + ZIP de sources, version 1.0.0-rc.1, spécification de contrats 1.0.0. Le SHA local exact est à relever dans le bundle/rapport de livraison, aucun SHA distant H0D-Shared. Visibilité et licence à choisir par le propriétaire ; public recommandé pour les consommateurs publics si acceptable. Ne pas publier de release stable.

Structure : src/index.mjs, dix JSON Schemas, tests, outils de vendoring, docs/CONTRATS.md, INTEGRATION.md, COMPATIBILITE.md, P0.md, BAC.md, workflow CI local. Bibliothèque pure, sans module Foundry, sans données mécaniques/narratives, sans dépendance de production. Contrats de disponibilité, résultats/erreurs, identifiants, provenance, génération, reprises, rencontres, Check-up, transactions et nettoyage définis ; seuls les helpers purs sont implémentés. Les contrats métier restent futurs. Aucun module ne revendique le contrat 1.0.0 ni ne consomme Shared à ce stade. Intégration par commit Git immuable, lock SHA-256, vérification offline et inclusion explicite au ZIP. Aucune migration. `flags.h0d` n'est pas validé : scope candidat, usage historique `version` à préserver, BAC nécessaire. Token lié unique/marchand retenu comme cible ; génériques à arbitrer après BAC. Archivage/nettoyage sous conditions spécifiés, non activés. Journal durable appartient à Loot, non implémenté.

Les onze main et releases sont restées aux SHA de H0D-01A lors de la relecture. Trois PR P0 brouillon sur `h0d-01b/p0-protect-existing-actors` : Machine #10 a3086d0f515e7e1dbc4d2197374a3acd43f92566 ; Creature #7 3489ad388d664a1189d79c328e66b6980cf2e6df ; Faction #26 0e3e67f41ce4cd06d5167885978bacd7ea33f5ad (premier ab7aef2cde7acc61720b65a9000121a5cf927dbd). Fichiers scripts principaux et tests batch-dialog/persistent-dialog. Refus conservatoire des modes destructeurs existants avant écritures ; skip protégé ; Faction create indépendant préservé ; Machine remplacement Item bibliothèque existant bloqué. Ne pas fusionner sans BAC et validation MJ : cela suspend aussi l'update complet d'Actors existants. Risques résiduels : maintenance hors chemins protégés, dédoublonnage bibliothèque, créations partielles, concurrence, Loot transfert/persistance, achats multi-marchands, compensation et journal. Pas de refonte Loot anticipée ; proposition et tests dans P0.md.

Résultats : Node 25/25, syntaxe OK, 10 métaschémas validés, 5 contrôles fixtures JSON Schema. Workflows trois PR réussis (Machine 48843654650, Creature 48843755779, Faction 48844013423). Première CI Faction 48843848535 échouée sur assertion textuelle historique ; ajustement sans affaiblissement du test, relance verte. Publications ignorées. BAC 0 test exécuté. Tous les onze modules restent à intégrer ; aucune version minimale future garantie. Aucun merge, aucune publication, aucune écriture Foundry. H0D-00 intégral et ses identifiants originaux ne sont pas entièrement récupérés ; conclusions accessibles + H0D-01A + prompt 01B ont servi de base.

Anomalies : aucune clôture définitive A01–A20. A01/A02/A03 protections partielles en PR, A04/A12 transactionnelles ouvertes ; A05/A06/A07/A08/A09/A10/A11/A13/A14/A15/A16/A17/A18/A19/A20 restent aux chantiers spécialisés (certains helpers préparés, pas de correction métier). Feuille de route inchangée. Prérequis H0D-02 : spécification, identifiants et tests locaux disponibles ; publication/import du dépôt source et décision de compatibilité/adapter Catalogue à effectuer ; validation explicite du MJ et BAC pour les capacités concernées. H0D-01B non clos. Aucune autorisation implicite de déploiement ou de démarrage du chantier H0D-02.

## Empreintes des livrables

```text
781143ded4ec805f4614a5b83edde05b64d48f9900c9695b84c9ea2f42c2bce5  H0D-Shared-1.0.0-rc.1.bundle
0b7a070c7416bc6c8a1fe25337fc7bac2aab50bc62a2cfd7f3d5dda21fe5e572  H0D-Shared-1.0.0-rc.1.zip
```
