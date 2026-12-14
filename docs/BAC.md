> **Archive du 11 décembre 2026.** Les statuts d'exécution de ce document sont historiques. Le dépôt a été importé, le pilote et les PR ont été testés localement. Pour l'état courant et les limites, lire [AVANCEMENT](AVANCEMENT.md) et [transmission 14/12](transmissions/2026-12-14-H0D-01B.md).

# Protocole BAC-à-SABLES — H0D-01B

Aucun test réel Foundry n'a été exécuté. À réaliser sur une copie de test, pas sur le monde de campagne. Ne pas fusionner/publier les PR P0 avant résultat et validation MJ. Consigner build Foundry, version CSB, module/version/SHA, identité du testeur, date, résultats, logs et captures avant/après. Installer localement les branches de test selon la procédure existante, sans publier un ZIP de production. Vérifier dépendances et version des templates du monde de test. Sauvegarder et vérifier l'accès à une restauration avant tests.

## T-BAC-01 — flags communs (bloquant pour adoption de flags.h0d)

Sur un Actor jetable et un Item jetable, hors campagne :
1. Relever les flags historiques, créer une donnée témoin distincte, notamment `flags.h0d.version` si possible sur document de test.
2. Tester successivement, en notant les exceptions, `doc.getFlag('h0d','identity')`, `doc.setFlag('h0d','identity', {...})` et une mise à jour ciblée `doc.update({'flags.h0d.identity': {...}})`. Les trois opérations ne sont pas présumées équivalentes. Utiliser uniquement des valeurs factices sur documents de test. Relire la donnée réellement persistée via la source du document, recharger le client, vérifier avec un deuxième client autorisé.
3. Vérifier Actor mondial, Item embarqué, Token lié, Token non lié (Actor synthétique), et RollTable qui a le flag historique. Contrôler que les autres flags ne changent pas, que le scope n'est pas rejeté/supprimé, et que les permissions ne sont pas contournées.
4. Nettoyer les seuls documents jetables. Si le scope est refusé ou non garanti, ne pas activer `sharedFlagPatch` ; arbitrer un scope officiellement supporté avec le MJ.

## T-BAC-02 — disponibilité et contrats

Après intégration pilote réelle, démarrer Foundry avec chaque fournisseur actif, absent, désactivé et incompatible. Vérifier les hooks et le chargement asynchrone (Catalogue / Visuels), délai borné, capacité effective, erreur de chargement, ancien macro/API inchangé. Un fournisseur facultatif absent ne bloque pas une fonction qui n'en dépend pas. Une dépendance obligatoire absente ne permet aucune écriture. Aucun fournisseur ne doit afficher un contrat certifié avant ce test.

## T-BAC-03 — Machine Builder PR #10

Sur `a3086d0f515e7e1dbc4d2197374a3acd43f92566` :
- Créer une machine absente, contrôler template, composants, armes, PV et vérification. Altérer les PV et un composant ; ajouter un Item personnalisé, changer image et placer un Token. Relever UUID des documents et inventaire.
- Appeler l'assemblage mode skip, puis update et replace. Skip doit rendre le même Actor sans écritures ; update/replace doivent être refusés avant mutation de l'Actor/de la bibliothèque sur ce chemin. Vérifier les documents, tokens et PV inchangés.
- Tester explicitement bibliothèque : Item existant en replace refusé ; skip préserve ; update et création absente conservent leurs mécanismes. Attention : les opérations de dédoublonnage de la bibliothèque ne sont pas corrigées par ce lot ; inspecter sur copie jetable. Tester réparation ciblée / synchronisation existantes.
- Simuler une erreur de génération sur machine absente : observer les éventuels résidus. Cette PR ne met pas en place la compensation complète ; consigner et nettoyer manuellement les créations jetables.

## T-BAC-04 — Creature Builder PR #7

Sur `3489ad388d664a1189d79c328e66b6980cf2e6df` :
- Générer un profil absent avec sa mutation ; vérifier PV, taille, Items. Placer un Token, modifier PV, inventaire et portrait. Relever UUID/état.
- Tester skip, update, replace. Le premier réutilise sans écrire, les deux derniers bloquent pour l'Actor existant. Vérifier les documents originaux et la scène.
- Tester les synchronisations ciblées de perception, tailles, XP. La nouvelle politique d'Actors indépendants et la correction des associations par index restent H0D-07.

## T-BAC-05 — Faction Builder PR #26

Sur `0e3e67f41ce4cd06d5167885978bacd7ea33f5ad` :
- Créer un profil générique absent, une fiche de référence en mode update si inexistante, puis l'altérer. Vérifier le refus update/replace sur celle-ci et skip sans écriture.
- Créer deux individus via le mode `create` avec variante visuelle et dotation, vérifier leurs UUID, indépendance et images. Aucun changement attendu sur les autres Actors.
- Tester Conseil ouvrir/adopter/créer absent, liens Catalogue, synchronisations ciblées et macros. Le Conseil n'est pas modifié dans ce lot ; pas de changement automatique de politique de Tokens. Un éventuel test d'unicité concurrente reste H0D-08.

## T-BAC-06 — Loot (risques ouverts ; sur état actuel uniquement)

Cas reproductibles à préparer sur copie jetable, pas de test destructif en production :
- Transfert à un PJ puis échec injecté de persistance du Token/card, relecture après rechargement et nouvelle tentative ; vérifier qu'un lot déjà livré ne redevient pas disponible. Enregistrer toute divergence sans relancer en campagne.
- Achat simultané sur deux marchands par un même PJ et même pile de paiement. Deux clients, même MJ primaire ; vérifier quantités, stock, paiement et reçu. Puis deux acheteurs sur une offre unique.
- Interrompre entre paiement, livraison et stock ; injecter échec de compensation et changement de MJ primaire. Examiner l'état persistant avant tout replay. Attendu cible : état certain ou blocage avec journal durable. **Non corrigé dans H0D-01B** ; les tests établissent le risque avant H0D-10/11.

## T-BAC-07 — Tokens liés

Sur un unique/marchand de test, vérifier que les Tokens liés partagent PV, états et stock entre scènes et après rechargement ; vérifier le propriétaire réel du stock. Comparer génériques indépendants avec liaison et non-liaison, notamment santé machine, butin et isolation des états. Ne changer aucun Token de campagne et ne conclure la politique générique qu'après validation.

## Rapport

Pour chaque test : PASS/FAIL/BLOCKED/NOT RUN ; version précise, entrée, attendu, obtenu, écarts, lien logs, état de restauration. En cas d'échec, ne pas publier, conserver la branche/PR et la preuve, corriger sur BAC puis refaire le test. Aucune case n'est prévalidée.
