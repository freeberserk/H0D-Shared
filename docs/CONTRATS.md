> **Archive du 11 décembre 2026.** Les statuts d'exécution de ce document sont historiques. Le dépôt a été importé, le pilote et les PR ont été testés localement. Pour l'état courant et les limites, lire [AVANCEMENT](AVANCEMENT.md) et [transmission 14/12](transmissions/2026-12-14-H0D-01B.md).

# Contrats intermodules — spécification 1.0.0 candidate

## Normes et séparation

- `game.modules.get(moduleId).api` est la cible ; les alias `game.h0d...` restent disponibles. Aucun changement de retour historique sans adaptateur.
- Version de bibliothèque (`1.0.0-rc.1`), version de module, version de contrat (`1.0.0` spécifiée) et version des données sont indépendantes. Les helpers n'annoncent pas à eux seuls la conformité d'un module. `compatible` accepte une version stable de même majeure et >= minimum ; pas de préversions dans les contrats garantis. La bibliothèque est préversion.
- Un fournisseur expose `moduleVersion`, `contractVersion`, `getStatus()`, `getCapabilities()`, `whenReady()` et les méthodes effectivement mises en oeuvre. `describeProvider` construit le statut à partir des fonctions présentes ; le fournisseur doit également vérifier qu'elles sont utilisables dans son état. `getCapabilities()` retourne une copie de `status.capabilities`. `whenReady()` résout un statut ou rejette ; le consommateur vérifie à nouveau après attente. Ne jamais déclarer une capacité future. La bibliothèque n'impose ni état ni injection de méthode à un module existant.
- `resolveProvider` utilise un registre de modules injecté et un alias historique explicite. `legacyMethod` est un opt-in de compatibilité, non un certificat de contrat 1.0.0. Le consommateur choisit le caractère `required`. `awaitProvider` exige un délai borné fourni par l'hôte, par exemple `Promise.race` avec un timer nettoyé dans `finally`. Il ne peut pas découvrir une API qui n'a pas encore été publiée ; l'hôte doit attendre le hook ou reconsulter avec délai maximal. Le helper ne contrôle pas les permissions d'une opération Foundry.
- Les résultats suivent `operation-result.schema.json` : succès strict, échec, blocage, annulation et partiel. Un partiel ne vaut pas succès ; conserver `createdUuids`. Codes normalisés dans `src/index.mjs`, textes pour le MJ. Aucun retour contenant un Document Foundry vivant dans le contrat sérialisable. Les données de résultat doivent être JSON et ne pas inclure de secrets.

## Inventaire des contrats métiers (cible, non implémentés ici)

| Fournisseur | Lecture existante à conserver | Contrats futurs, signatures conceptuelles | Consommateurs |
|---|---|---|---|
| Catalogue | getDefinition(key), resolveDefinition({key,name,kind}), getDefinitions(filters), whenReady() | getProfileReference(profileId), listProfileReferences(filters) | Builders, Encounter, Loot, TM |
| Template Manager | getTemplate(key), registry(), commonStats(actor), audit() | validateRequirements(requirements), auditDocuments(scope), compareCanonicalData(doc,reference), prepareCorrection(request), executeCorrection(plan), restoreCorrection(ref), createBackup(plan) | Builders, MJ, Health, Tooltip |
| Visuels | getChoices(kind,key), pickForBuilder(options), visualUrl(path) | adaptation d'état/contrat, pas de réimplémentation | Builders |
| Builders profils | registres historiques, build/assemble actuels | getProfile(key), prepareGeneration(request), validateGenerationPlan(plan), generateIndependentActor(plan,context), applyLoadout(plan,context) | Encounter, MJ |
| Faction | council.create/adopt/open existants | resolvePersistentActor(uniqueKey), createPersistentActor(plan) | Encounter, Loot |
| Equipment | checkActorDelivery(key), createActorItems(key,actor,{units}) | prepareInventory(request), livraison par contexte avec provenance/opération | Faction, Loot, Encounter |
| Encounter | profiles(), validate(composition), suggest(...) | prepareEncounter(composition), executeEncounter(plan), archiveEncounter(id), prepareCleanup(id), executeCleanup(plan) | MJ |
| Loot | interfaces existantes de loot/commerce | prepareLoot, initializeLoot, claimLoot ; prepareMerchantStock, generateMerchantStock ; preparePurchase, executePurchase ; prepareTransfer, executeTransfer ; journal persistant | MJ, joueurs autorisés |
| Health | intégrité/dégâts et API actuelle | adaptation de disponibilité, cohérence et résultat | MJ, Tooltip |
| Tooltip | lecture de commonStats et fallbacks | adaptation de lecture seule | MJ |

Toute préparation, consultation ou prévalidation est sans écriture. Les fonctions futures `prepare*` produisent un plan avec dépendances, références, versions, blocages, empreinte et données ; le propriétaire revalide l'empreinte avant toute écriture. Toute exécution est autorisée par le domaine responsable. Les noms sont réservés par la spécification, pas exposés facticement. Les options concrètes et contrats précis de domaines seront finalisés dans les chantiers correspondants.

## Génération et identité

Profil = `machine:<clé>`, `creature:<clé>`, `faction:<clé>` ; clé préexistante exacte. Les alias explicites ne remplacent pas la clé ; ambiguïté bloque. UUID Foundry opaque, jamais dérivé du nom. `uniqueKey` stable fourni par le propriétaire. `encounterId + entryId` identifie un individu attendu ; `operationId` identifie une tentative. Le propriétaire crée et persiste les identifiants (UUID/identifiant Foundry) ; la bibliothèque ne génère pas d'identifiant global et ne garantit pas de verrou distribué.

`generation-plan.schema.json` définit les informations de préparation. `identity`, `provenance`, `generation`, `encounter` définissent les métadonnées et le registre. Association des Items par `(kind, entryKey, occurrence)` ; identités dupliquées bloquantes, jamais ordre de retour. `resumeEntries` classe préserver/inspecter/préparer/ignorer ; **le consommateur doit relire les documents réels**, vérifier leur état et l'unicité sous autorité avant de créer. Un état incertain ne doit pas être rejoué. Les créations réussies restent en place lors d'un partiel. PNJ unique et marchand permanent : Token lié cible, test BAC préalable. Génériques : Actors distincts, politique de lien à décider après BAC ; pas de migration.

## Flags

`flags.h0d.identity`, `.provenance`, `.generation` sont candidats, jamais écrits par la bibliothèque. H0D est un nom de scope commun proposé, pas un package Foundry enregistré. Les docs Foundry v14 recommandent l'ID de module pour setFlag/getFlag ou `world` pour un monde. L'usage historique `flags?.h0d?.version` existe dans Encounter Builder (`scripts/integrations.js`, L96/L103). La lecture directe de données historiques n'établit pas la compatibilité des écritures via API Foundry. Test BAC obligatoire (voir BAC.md). `sharedFlagPatch` prépare un patch ciblé sous attestation BAC injectée ; ne valide ni le scope ni le contenu à lui seul. Si échec, arbitrer un scope natif par module avec namespace H0D commun en lecture ou un namespace `world` après validation MJ ; ne pas créer un module Core.

## Check-up

Classification : canonical, structural, individual, custom, historical, computed, unknown, not-applicable. `numeric` distingue absent, inconnu, non applicable, invalide et connu ; pas de conversion de `1+`, vide ou null en 0. `snapshotValue` conserve présence/absence et refuse les données non JSON. `compareValues` est une comparaison sémantique de valeurs JSON à trois états ; `obsolete-candidate` et `custom-candidate` ne sont pas des autorisations d'écrire. `correction.schema.json` définit un plan avec empreinte, références, changements, protections, warnings/blocages. Le Template Manager possède les sauvegardes, contrôles et restaurations. Prévisualiser, relire, sauvegarder, vérifier, restaurer sur échec. Pas de suppression du bouton « Migrer données sûres ».

## Transactions et nettoyage

`transaction.schema.json` définit journal, états, étapes, résultat, données de reprise/compensation. `interrupted` détecte les états non conclus ; ne rejoue rien. Loot définit stockage, autorité MJ, verrouillage des sources ET destinataires, idempotence, journal durable, relecture, compensation et vérification. Pas de second journal, pas de verrou local présenté comme garantie multijoueur.

`cleanupEligibility` n'est qu'un filtre conservatoire : rôle individuel, activation MJ, sauvegarde vérifiée, toutes les références explicitement absentes. Une valeur inconnue bloque. Aucun delete. H0D-12 définira l'autorité, le délai de conservation, la fréquence, les contrôles concrets et la restauration. Le registre de rencontres ne contient ni programme de nettoyage automatique ni plan de purge actif.
