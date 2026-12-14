# Architecture H0D V2

Mise à jour : 2026-12-14. Architecture fonctionnelle prescrite dans H0D-01 V2 et décisions confirmées par H0D-01B V1. La cible n'est pas une description de fonctionnalités déjà en production.

## Responsabilités

| Module / dépôt | Responsabilité cible validée | État du chantier transversal |
|---|---|---|
| [Catalogue](https://github.com/freeberserk/H0D-catalogue) | Canon des Items, munitions, ressources et composants ; registre des références de profils détenus par les Builders ; enrichissement documenté via GitHub avec arbitrage MJ | Pilote Shared consultatif en PR ; registre et enrichissement H0D-02 non engagés |
| [Template Manager](https://github.com/freeberserk/H0D-template-manager) | Structures CSB, intégrité, audit, maintenance, Check-up, sauvegarde / vérification / restauration ; correction individuelle et groupée | Templates et maintenance historiques ; pas de nouveau Check-up H0D-03 |
| [Visuels](https://github.com/freeberserk/H0D_Visuels) | Bibliothèque commune de portraits, tokens, illustrations et variantes ; unicité et personnalisation | API historique |
| [Machine Builder](https://github.com/freeberserk/h0d-machine-builder) | Profils machines et composants, génération / maintenance spécialisée | P0 en PR |
| [Creature Builder](https://github.com/freeberserk/h0d-creature-builder) | Profils faune, mutations, génération / maintenance spécialisée | P0 en PR |
| [Faction Builder](https://github.com/freeberserk/h0d-faction-builder) | Profils factions, dotations, PNJ uniques, génération / maintenance spécialisée | P0 en PR ; Conseil existant inchangé |
| [Equipment Builder](https://github.com/freeberserk/h0d-equipment-builder) | Fabrication d'Items à partir du canon et livraison aux Actors | API historique |
| [Encounter Builder](https://github.com/freeberserk/h0d-encounter-builder) | Orchestration de rencontres, budgets, instances génériques, références persistantes, archivage / nettoyage | Contrats futurs H0D-12 |
| [Loot](https://github.com/freeberserk/h0d-loot) | Butin, transferts, commerces, stocks et journal transactionnel durable | Risques ouverts H0D-10/11 |
| [Health Manager](https://github.com/freeberserk/h0d-machine-health-manager) | Intégrité et dégâts machines | Rôle historique conservé |
| [Token Tooltip](https://github.com/freeberserk/h0d-token-tooltip) | Consultation des caractéristiques, sans mutation métier | Rôle historique conservé |
| [Shared](https://github.com/freeberserk/H0D-Shared) | Utilitaires techniques purs, schémas, contrats et documentation transversale | 1.0.0-rc.1, seul pilote Catalogue non fusionné |

## Principes de communication

```mermaid
flowchart TD
  C[Catalogue : canon et références] --> E[Equipment Builder]
  C --> T[Template Manager : contrôle]
  T --> B[Builders : structures CSB]
  V[Visuels] --> B
  E --> B
  B --> N[Encounter : orchestration]
  C --> N
  E --> L[Loot / commerce]
  N --> L
  T --> H[Health / Tooltip]
  S[Shared : code embarqué] -. contrats .-> C
  S -. contrats futurs .-> B
  S -. contrats futurs .-> N
  S -. contrats futurs .-> L
```

Diagramme conceptuel, pas une matrice de dépendances runtime obligatoires. Les profils complets ne doivent pas être dupliqués dans Catalogue. Le propriétaire métier garde la décision et l'écriture. Préparation et consultation sans écriture ; exécution après relecture des références, plan, permissions et vérification. Pas de service central Foundry, socket ou stockage dans Shared. Le journal effectif appartient à Loot. La protection des Actors existants, des macros personnalisées, des UUID, des flags et des données individuelles prime sur une régénération.

## Contrats et identité

La spécification détaillée et les signatures cibles demeurent dans [CONTRATS.md](CONTRATS.md). Ne pas les recopier ni les présenter comme des API disponibles. Cible : module.api + alias historiques, versions distinctes, état et capacités effectives, dépendances facultatives ou indispensables, délais bornés, résultats partiels explicites. Identités stables et clés historiques ; association d'Items par identité, jamais par position. Aucun zéro inventé. Token lié cible pour uniques et marchands ; politique générique non arbitrée. L'archivage et le nettoyage automatique conditionnel sont validés comme objectifs, non implémentés. Aucune suppression sans sauvegarde et vérification des références.

## Réalisation technique

[INTEGRATION.md](INTEGRATION.md) documente le vendoring figé Git + lock SHA-256 ; [COMPATIBILITE.md](COMPATIBILITE.md) distingue les baselines, les contrats et les observations BAC. [DECISIONS.md](DECISIONS.md) est le registre des arbitrages. [P0.md](P0.md) décrit les garde-fous temporaires et les risques résiduels. Shared ne contient aucune donnée mécanique ou narrative dans son code et n'est pas un douzième module Foundry.
