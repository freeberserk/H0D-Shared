# Matrice de compatibilité — 11 décembre 2026

Baselines des onze main et tags latest vérifiées par GitHub. Les SHA concordent avec H0D-01A ; le manifeste à chaque SHA est celui examiné dans 01A, donc inchangé. Les versions déclarées ne sont pas des minima garantis par H0D-01B. Foundry 14 déclaré, CSB 6.0.2 minimum déclaré lorsqu'une relation système existe. Loot déclare Catalogue 0.1.16 et Equipment 0.2.8 ; pas de nouvelle dépendance. Template Manager minimum déclaré : Machine 1.7.16, Creature 1.7.22, Faction et Equipment 0.3.0, Health 1.3.0. Catalogue minimum déclaré Faction 0.1.25, Equipment 0.1.13. Pas de changement de manifestes dans ce chantier.

| Module | Version observée / commit main | Version réellement testée par ce chantier | Contrats |
|---|---|---|---|
| Catalogue | 0.1.37 / 88f4abc27ff2b3047845a9fbc66a35e6ea6fd5fd | pas de test exécution module | historique ; registre transversal futur |
| Template Manager | 1.7.47 / 558fffa978033648052499599f40c3bb1ab48c5c | pas de test exécution module | historique ; check-up futur |
| Visuels | 0.2.3 / 199722476de07ee350f6343d5b9c1d72ce726ab4 | pas de test exécution module | historique ; statut commun futur |
| Machine Builder | 0.14.0 / b489c1a0fbf4349e9100bd3fc5147dcad50b01e7 | branche P0 a3086d0, CI réussite, BAC non fait | historique ; génération 1.0.0 future |
| Creature Builder | 0.3.3 / ac9be07519a2c3bece746a61531a8fb2edcdb07a | branche P0 3489ad3, CI réussite, BAC non fait | historique ; génération future |
| Faction Builder | 0.6.17 / 492ce87a1bc943c7c841db85d73829460c193588 | branche P0 0e3e67f, CI réussite, BAC non fait | historique ; uniques/génération futurs |
| Equipment Builder | 0.2.9 / 5b775e87344ae5d4b27fa549c586ee6083b37b78 | pas de test exécution module | historique ; livraison par contexte future |
| Encounter Builder | 0.1.7 / 5428703faabe72414fd5732cbee671e06c37d379 | pas de test exécution module | historique ; orchestration future |
| Loot | 0.6.30 / e602648d3b7e608ae8c12dba9661a948a081a5c5 | pas de test exécution module | historique ; journal et transaction future |
| Health Manager | 0.3.4 / d6e4d6a235ee2eabe9a90f23799f3c8d2c100f1c | pas de test exécution module | historique ; contrat santé futur |
| Token Tooltip | 0.3.0 / d909f3fe70a27a417fc6f36ab6e0d486efe60475 | pas de test exécution module | historique ; contrat lecture futur |

H0D-Shared 1.0.0-rc.1 : Node v22.16.0, 25 tests réussis, contrôle syntaxique, JSON Schema validés localement via jsonschema 4.26.0. Aucun nouveau contrat métier garanti dans un module. Aucune version minimale Foundry/CSB nouvelle garantie. Aucun fournisseur intégré à Shared. Les PR P0 ont passé leur CI mais pas la validation réelle.

## Flags inventoriés (ciblé, non exhaustif)

- Machine : `machineKey`, `blueprint`, `generated`, `kind` sous h0d-machine-builder ; pièces et armes.
- Creature : `creatureKey`, `entryKey`, `generated`, `sourceDataset`.
- Faction : `archetypeKey`, `buildKey`, `loadoutKey`, `factionKey`, `councilKey`, `councilUnique`, `sourceActorId`.
- Equipment : `catalogKey`, `sourceTemplateId`, `generated`.
- Visuels : `selectedVariant`, `source`, `disableAuto`.
- Loot : `resourceId`, `catalogueKey`, état du butin par Token, `merchant` sur Actor propriétaire et reçus.
- Template Manager : flags de sauvegarde/cycles, état audit.
- Encounter : `flags?.h0d?.version` lu dans `scripts/integrations.js` L96 et L103. Analyse ciblée des scripts principaux n'a pas trouvé cet usage direct exact dans les dix autres. Pas de preuve d'absence exhaustive dans scripts secondaires, JSON, macros ou monde.

Doc Foundry officielle : https://foundryvtt.com/api/v14/classes/foundry.documents.Item.html (scope de setFlag/getFlag = identifiant module/système ou world). `flags.h0d` candidat non validé, aucun write réel ; test BAC T01.
