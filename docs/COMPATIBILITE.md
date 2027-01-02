# Mise à jour opérationnelle — 14 décembre 2026

La matrice historique du 11/12 ci-dessous est conservée. Ses mentions « BAC non fait » décrivent cette date et sont remplacées, pour l'état courant, par les observations suivantes. Voir [AVANCEMENT](AVANCEMENT.md) et [transmission 01B](transmissions/2026-12-14-H0D-01B.md).

- Les onze main ont été revérifiés dans GitHub au cours de la préparation du bilan 14/12 : mêmes SHA que la matrice. Versions de référence = celles de la matrice, non promesse de compatibilité future.
- Shared 1.0.0-rc.1, contrat spécifié 1.0.0. Source vendor immuable 70d96d083dc9cff47df9000d70f6b55f0de62531 ; main technique avant actualisation documentaire 430849254052879952ea0298640514d08d8a0d88 (fix Windows tests/outils uniquement). Pas de release Shared ; package private.
- BAC local : Foundry 14.368, CSB 6.0.2, monde h0d-test. Les sept modules actifs : Catalogue 0.1.37 PR #28, Machine 0.14.0 PR #10, Creature 0.3.3 PR #7, Faction 0.6.17 PR #26, Template Manager 1.7.47, Equipment 0.2.9, Visuels 0.2.3. SHA exacts dans la transmission. Les quatre PR gardent leurs versions manifestes historiques.
- Catalogue : game.h0dCatalogueSharedPilot.getStatus() retourne libraryVersion 1.0.0-rc.1, specificationVersion 1.0.0, contractCertified:false ; candidate ready, getDefinition/resolveDefinition/getDefinitions. Pas de certification fournisseur 1.0.0. Equipment désactivé : Catalogue ready, 285 références, 150 protégées, bridge non_execute. Les dépendances incompatibles/indispensables absentes et échecs de données réels restent non testés sur Foundry.
- Flags : accès direct et update ciblé, persistance, isolation et témoin validés sur Actor mondial, Item mondial/embarqué, RollTable, Tokens lié/non lié et Actors correspondants. getFlag/setFlag('h0d',...) refusés par Foundry. Second client : propriétaire peut écrire, observateur ne peut pas ; serveur confirme. Ne pas considérer flags comme preuve d'autorité ; ne pas activer sharedFlagPatch en production. Arbitrage final et tests de liaison métier encore à consigner.
- CSB 6.1.2 : installé selon MJ, comparaison BAC-06F–Q réalisée ; calculs DEF/ATK/DMG corrects sur Items réparés, défaut d'initialisation persistant sur nouveaux Items. Compatibilité générale non certifiée. Voir [ticket 541](https://gitlab.com/custom-system-builder/custom-system-builder/-/work_items/541) et [changelog](https://gitlab.com/custom-system-builder/custom-system-builder/-/blob/main/CHANGELOG.md).
- Les autres consommateurs et API métier de contrat 1.0.0 ne sont pas intégrés ; pas de nouveaux minima. Les contrats et méthodes cibles sont dans [CONTRATS](CONTRATS.md). Les observations n'autorisent ni publication ni migration.

---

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

## Candidats de stabilisation (14/12)

TM 1.7.47 [#39](https://github.com/freeberserk/H0D-template-manager/pull/39) c39646baf7c592b8dc9544c348ef5934c9363bf6 expose deux méthodes additives. Faction 0.6.17 [#27](https://github.com/freeberserk/h0d-faction-builder/pull/27) 65963920248ced338e67d658a331296cd50b8213 requiert la capacité planEquipmentImprovementDefaults à l'exécution pour les armes/armures ; parent P0 #26. CI vertes, BAC candidat restant. Pas de modification des minima historiques ou de nouvelle version publiée. Les autres consommateurs n'utilisent pas encore l'API. Pas de modification Shared ni de certification flags/contrat ; [transmission](transmissions/2026-12-14-H0D-01B-stabilisation.md).

## BAC-06R — actualisation

Sur TM #39 c39646ba et Faction #27 65963920, API et génération générique validées (CSB 6.1.2, Foundry 14.368), Conseil non validé. Nouveau head Faction 42831e73a68d4cbc5b649faf3c6d2dfa1b3ec53a, CI completed; success, non testé en BAC ; TM inchangé. [Transmission](transmissions/2026-12-15-H0D-01B-conseil.md).

## BAC-06R — résultats ciblés définitifs de cette série

TM c39646ba + Faction 65963920 : générique et defaults persistés. TM inchangé + Faction 42831e73 : Maela conforme après F5, doublon 7/7, P0 12/12 dont un Token. Foundry 14.368 / CSB 6.1.2. Non-certification générale, erreurs de génération ouvertes, aucune release. [bilan BAC-06R](transmissions/2026-12-15-H0D-01B-BAC-06R.md).

## Candidat Creature — BAC-06S

Creature 0.3.3 [#8](https://github.com/freeberserk/h0d-creature-builder/pull/8), 8e50aa21fd08c92178a6a311873c4da777d95dd3, parent P0 #7. Requiert capacité TM planEquipmentImprovementDefaults pour arme/armure, TM #39 déjà testé. CI [49501697996](https://github.com/freeberserk/h0d-creature-builder/actions/runs/49501697996) success, BAC restant, aucune release. [transmission Creature / BAC-06S](transmissions/2026-12-15-H0D-01B-creature.md).

## BAC-06S et candidat ergonomique

Creature #8 8e50aa21 : BAC ciblé serpent et P0 réussi sous 14.368 / 6.1.2 avec TM #39. TM #41 7719ce10 combine #39 et template v1.29 de #40 ; CI 49507581720: completed, success ; non installé, non validé BAC, non publié. Manifestes inchangés. [bilan BAC-06S et candidat v1.29](transmissions/2026-12-15-H0D-01B-BAC-06S.md).

## BAC ergonomique v1.29 — état intermédiaire

TM #41 7719ce10 installé dans environnement local 14.368 / 6.1.2, copie h0d-test-v129, template 3034657911. Maela synchronisée, conservation ciblée et persistance validées ; tirs depuis fiche et macro distincts. Nouveau head 1531778b (3034657912), [CI 49515140073](https://github.com/freeberserk/H0D-template-manager/actions/runs/49515140073) success, non installé. Aucune release. [recette PNJ v1.29 et divergence Attaques](transmissions/2026-12-15-H0D-01B-BAC-PNJ-v129.md).

## BAC PNJ v1.29 — révision panneaux

TM #41 1531778b790d35b20209fea67aa5ec3b9adcbc18, template 3034657912, CI success, installé BAC local ; synchronisation Actor Maela 7/7, Token non lié préservé. Version synthétique et synchronisation directe non certifiées ; pas de release. [bilan ciblé PNJ v1.29](transmissions/2026-12-15-H0D-01B-BAC-PNJ-bilan.md).

## Candidat Equipment — BAC-06T

Retour TM #39 c39646ba vérifié localement. Equipment 0.2.9 [#8](https://github.com/freeberserk/h0d-equipment-builder/pull/8) head 89779e190d36f4e128464837f43129a24b9cc5a0, requiert capacité planEquipmentImprovementDefaults pour armes/armures. [CI 49527920405](https://github.com/freeberserk/h0d-equipment-builder/actions/runs/49527920405) success, non installé, BAC et compatibilité usages Catalogue/Loot restants. Pas de release ni de minima modifiés. [candidat Equipment / BAC-06T](transmissions/2026-12-15-H0D-01B-equipment.md).

## BAC-06T — blocage runtime

Equipment #8 89779e19 et TM #39 c39646ba installés sous 14.368 / 6.1.2 ; contrôles ciblés réussis mais perte persistante des PV et stockage ressource absent. Compatibilité générale non validée ; pas de release. [diagnostic BAC-06T](transmissions/2026-12-15-H0D-01B-BAC-06T-diagnostic.md).

### Candidat stockage BAC-06T
Equipment #8 815d486d59275c3283c03f1c6f8d02389b5d09ee, CI 49583841062 success, non installé ; TM #39 inchangé. Clamp NumberField confirmé sous CSB6.1.2, risque potentiel sur 22 champs audités. Pas de certification générale, release ou migration. [diagnostic BAC-06T](transmissions/2026-12-15-H0D-01B-BAC-06T-diagnostic.md).

## BAC-06T — actualisation locale après pilote PV

Foundry 14.368 / CSB 6.1.2, h0d-test-pv-pilot, TM #41 4696063e, révision 3034657913 observée. Equipment #8 815d486d CI success ; stockage/persistance ciblés positifs, contrôle SHA local exact non reproduit dans la conversation de reprise. addScalar reproduit ; attaque +2 effective et persistante, DEF +2 non agrégée malgré valeurs individuelles conformes après F5. Compatibilité générale non validée. [Transmission](transmissions/2026-12-15-H0D-01B-BAC-06T-addScalar.md).

## BAC-06T — 28 décembre 2026

Pilote local Foundry 14.368 et CSB 6.1.2. Les deux scripts contrôlés de Faction Builder correspondent à #27. Sur la base contrôlée de Template Manager #41 et Equipment Builder #8, la structure de TM #43 a été reconstruite et vérifiée sur trois témoins après F5. Ces mesures ne certifient ni une installation intégrée de #43 ni la compatibilité Forge.

[Jalon Conseil du 28 décembre](transmissions/2026-12-28-H0D-01B-BAC-06T-conseil.md).

## Faction Builder — création du Conseil, 28 décembre 2026

Sur le pilote local, Faction #27 avec la révision Créature 3034657913 a créé Tarek. Six équipements conformes et persistants, 45/45 PV, DEF 19, DD manquant. Faction #28 a passé les contrôles GitHub, sans publication. La fonction d’initialisation de #28 passe 18/18 contrôles dans Foundry sur copies temporaires de Tarek. Le script Conseil de #28 a ensuite été vérifié en création et après F5 sur Nerys. [Bilan Tarek](transmissions/2026-12-28-H0D-01B-BAC-06T-tarek.md).


[Bilan Nerys](transmissions/2026-12-28-H0D-01B-BAC-06T-nerys.md). 18 contrôles sur 18, DD 16 et six équipements persistants. Les erreurs intermédiaires CSB restent ouvertes. Forge Test en attente.

## Template Manager #44 — 28 décembre 2026

Les trois formules substituées sur 3034657913 passent les contrôles ciblés sous Foundry 14.368 et CSB 6.1.2. La révision complète 3034657916 basée sur #43 passe six scénarios sur copies temporaires, avec et sans améliorations. Comparaison étendue à 26 cas en mémoire. Les erreurs addScalar d’attaque et de DEF disparaissent, la portée et le délai restent à traiter. Persistance en attente. [Bilan des bonus CSB](transmissions/2026-12-28-H0D-01B-BAC-06T-bonus.md).

## Template Manager #45 — 29 décembre 2026

Sur trois copies du pilote avec #44, les deux formules de portée et de délai de #45 passent les 15 contrôles. La révision complète 3034657917 passe ensuite huit scénarios sur copies, y compris les traits positifs et la récupération des attaques du Rat avec le plan d’initialisation. Persistance à vérifier. [Bilan portée et Eron](transmissions/2026-12-29-H0D-01B-BAC-06T-portee.md).

Sous Foundry 14.368 et CSB 6.1.2, 28 simulations conformes sur les 26 cas du pilote avec le modèle de TM #45 et les entrées complétées en mémoire. Aucun calcul manquant sur les 56 passages de ces variantes. La persistance et la restauration restent à démontrer. [Recette du pilote](transmissions/2026-12-29-H0D-01B-BAC-06T-recette.md).

**TM #45 après F5, 29 décembre 2026.** Sous Foundry 14.368 et CSB 6.1.2, les sept contrôles de la copie Créature 3034657917 passent avant et après F5. Cinq équipements et empreinte inchangés. Le redémarrage du serveur reste à tester. [Contrôle après F5](transmissions/2026-12-29-H0D-01B-BAC-06T-f5-pr45.md).

**Redémarrage du 29 décembre 2026.** Sur le pilote Foundry 14.368 et CSB 6.1.2, le témoin Créature 3034657917 est conforme après redémarrage. Le filtre candidat de TM #46, révision 3034657918, a passé les contrôles structurels. Essai réel sous CSB en attente. [Redémarrage et filtre des ressources](transmissions/2026-12-29-H0D-01B-BAC-06T-redemarrage.md).

**TM #46, 29 décembre 2026.** Sous Foundry 14.368 et CSB 6.1.2, les deux cas historiques sans champ de stockage passent en mémoire. Dix scénarios conformes sur douze. Les valeurs null injectées restent à examiner séparément après préparation. Persistance en attente. [Essais du filtre de stockage](transmissions/2026-12-29-H0D-01B-BAC-06T-filtre-stockage.md).

**TM #46 après F5, 29 décembre 2026.** Sous Foundry 14.368 et CSB 6.1.2, les huit contrôles du témoin Créature 3034657918 passent avant et après F5. Trois scénarios ciblés en mémoire passent 24 contrôles. Vérification du témoin après arrêt complet encore à faire. [Persistance du filtre de stockage](transmissions/2026-12-29-H0D-01B-BAC-06T-f5-pr46.md).

**Restauration du 29 décembre 2026.** La copie isolée de la sauvegarde antérieure à #46 s’ouvre sous Foundry 14.368 et CSB 6.1.2. Les douze contrôles passent, dont la comparaison de 26 empreintes et du témoin #45. Les dépendances locales sont partagées. Ressources externes et Forge hors périmètre. [Ouverture de la restauration](transmissions/2026-12-29-H0D-01B-BAC-06T-restauration.md).

**Filtre de TM #46 sur révision 3034657910, 29 décembre 2026.** Les deux fiches du monde restauré terminent leur préparation sous Foundry 14.368 et CSB 6.1.2 après F5. Seul le filtre des ressources est adapté. La révision, les objets, les PV et les porteurs absents sont conservés. [Filtre sur les deux fiches restaurées](transmissions/2026-12-29-H0D-01B-BAC-06T-filtre-restauration.md).

### BAC-06T · 2 janvier 2027 · Simulation des révisions historiques

Sous Foundry 14.368 et CSB 6.1.2, 18 cas atteignent le bilan attendu avec les formules ciblées seules et huit avec des valeurs par défaut pour les entrées absentes. Les 26 bilans finaux sont stables en mémoire. Quatre essais intermédiaires divergent. Persistance à contrôler. [Formules historiques et DEF](transmissions/2027-01-02-H0D-01B-BAC-06T-formules-historiques.md).

### BAC-06T · 2 janvier 2027 · Persistance des quatre témoins de DEF

Sous Foundry 14.368 et CSB 6.1.2, les sept expressions ajustées par fiche et les entrées manquantes complétées sur quatre copies ont donné des bilans strictement identiques avant et après F5. Les 19 équipements concernés sont conformes. [Persistance de la DEF](transmissions/2027-01-02-H0D-01B-BAC-06T-def-f5.md).

### BAC-06T · 2 janvier 2027 · Essai intégré sur la restauration

Foundry 14.368 et CSB 6.1.2. Les 25 fiches des trois révisions historiques passent les contrôles de stockage avant et après F5. Les 25 bilans et celui du jeton non lié correspondent aux références après F5. La persistance des corrections ciblées est établie sur cette restauration. Le journal de démarrage reste à vérifier. [Essai intégré sur la restauration](transmissions/2027-01-02-H0D-01B-BAC-06T-restauration-lot.md).

### BAC-06T · 2 janvier 2027 · Journal de la restauration après F5

Foundry 14.368 et CSB 6.1.2. Les mêmes 46 préparations se terminent avant et après correction. Aucun `addScalar` ni `larger` observé au dernier rechargement. TM affiche 1.7.47 sur les six branches #41 à #46. Cette version ne suffit pas pour identifier le fichier de modèle servi. [Journal de chargement après correction](transmissions/2027-01-02-H0D-01B-BAC-06T-chargement-lot.md).

### BAC-06T · 2 janvier 2027 · Modèle complet de TM #46 en mémoire

Foundry 14.368 et CSB 6.1.2, restauration locale. Les 26 bilans relus concordent avec ceux du F5. La version complète de #46 passe les 52 préparations temporaires avec les entrées complétées. Le fichier du module local est celui de #41. [Relecture et modèle complet #46](transmissions/2027-01-02-H0D-01B-BAC-06T-redemarrage-pr46.md).

### BAC-06T · 2 janvier 2027 · Fichier #46 servi par le module local

Foundry 14.368, CSB 6.1.2 et Template Manager 1.7.47. Les deux lectures du fichier v1.29 donnent l’empreinte de #46. Les données système du modèle enregistré dans la restauration restent à la révision 3034657913 de #41. Les 26 bilans relus restent conformes. [Fichier #46 servi et modèle du monde](transmissions/2027-01-02-H0D-01B-BAC-06T-service-pr46.md).

### BAC-06T · 2 janvier 2027 · Modèle Créature enregistré dans la restauration

Foundry 14.368, CSB 6.1.2 et Template Manager 1.7.47. La mise à jour ciblée du corps du modèle Créature et de sa révision passe les huit contrôles immédiats puis les huit contrôles après F5. Les 26 bilans restent identiques. [Modèle Créature #46 enregistré dans la restauration](transmissions/2027-01-02-H0D-01B-BAC-06T-modele-monde-pr46.md).

### BAC-06T · 2 janvier 2027 · Comparaison des mondes locaux

Les trois mondes utilisent Foundry 14.368 et CSB 6.1.2 avec les mêmes sept modules H0D actifs et les mêmes versions déclarées. Les révisions enregistrées du modèle Créature diffèrent entre H0D Test (3034657910), PNJ v1.29 (3034657912) et le pilote (3034657913). La restauration est le seul monde vérifié à la révision 3034657918. [Inventaires des trois mondes H0D](transmissions/2027-01-02-H0D-01B-BAC-06T-inventaires-locaux.md).
