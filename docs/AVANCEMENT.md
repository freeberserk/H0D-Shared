# Avancement H0D V2 — point de reprise

**29 décembre 2026 — H0D-01B et BAC-06T restent ouverts sur le pilote local.** [Jalon Conseil du 28 décembre](transmissions/2026-12-28-H0D-01B-BAC-06T-conseil.md). Les trois témoins du Conseil passent 30 contrôles sur 30 après F5. Les dix réaffectations persistent sur ces copies. Les trois originaux restent inchangés.

**DD de Tarek reproduit et corrigé sur copies temporaires.** [Bilan Tarek](transmissions/2026-12-28-H0D-01B-BAC-06T-tarek.md). Avec Faction #27, six équipements corrects après F5, DD absent et six erreurs `addScalar` au rechargement. La fonction de la [PR Faction #28](https://github.com/freeberserk/h0d-faction-builder/pull/28) passe les 18 contrôles locaux sur copies. Le DD conseillé est utilisé par défaut et le DD explicite est conservé. La fiche initiale reste inchangée.

**Création de Nerys avec Faction #28 validée sur le pilote.** [Bilan Nerys](transmissions/2026-12-28-H0D-01B-BAC-06T-nerys.md). Les 18 contrôles passent, DD 16 et six équipements stables après F5. Le journal montre 19 occurrences `addScalar` à la création et quatre autres pour Nerys après F5.

**Dix erreurs addScalar reproduites puis évitées sur copies de Nerys et Tarek.** [Bilan des bonus CSB](transmissions/2026-12-28-H0D-01B-BAC-06T-bonus.md). Les totaux d’amélioration manquaient lors de la première lecture. La [PR TM #44](https://github.com/freeberserk/H0D-template-manager/pull/44) reprend les trois formules testées.

**Modèle complet de #44 vérifié sur copies.** Six scénarios conformes, y compris les améliorations non nulles et la désactivation d’une protection. Aucune erreur addScalar aux douze passages observés. Le DD historique de Tarek reste absent.

**Comparaison élargie de TM #44 sur copies.** Sur 25 acteurs et un jeton non lié, les erreurs addScalar attribuées aux attaques et à la DEF passent de 185 à zéro à la construction et de 78 à zéro à la seconde préparation. Huit cas conservent des calculs manquants.

**Modèle complet de TM #45 sur copies.** [Bilan portée et Eron](transmissions/2026-12-29-H0D-01B-BAC-06T-portee.md). Huit scénarios, 40 contrôles réussis, y compris les traits positifs. Les deux attaques du Rat et de son jeton reviennent après initialisation des emplacements sur copies. Seul l’original d’Eron reste marqué comme conseiller unique.

**Recette sur les 26 cas du pilote.** [Recette du pilote](transmissions/2026-12-29-H0D-01B-BAC-06T-recette.md). Avec le modèle seul, 213 résultats de calcul manquent dans huit cas par passage. Avec les entrées complétées sur copies, les 28 simulations passent les 338 contrôles. Les deux porteurs historiques restent inconnus.

**TM #45 après F5.** [Contrôle après F5](transmissions/2026-12-29-H0D-01B-BAC-06T-f5-pr45.md). Le témoin passe les sept contrôles avant et après rechargement. Deux autres acteurs échouent à la préparation au niveau du filtre des batteries sans porteur.

**TM #45 après redémarrage.** [Redémarrage et filtre des ressources](transmissions/2026-12-29-H0D-01B-BAC-06T-redemarrage.md). Neuf contrôles conformes, 26 empreintes stables, 127 fichiers identiques en sauvegarde et recopie isolée. L’ouverture de cette recopie reste à vérifier.

**TM #46 en mémoire.** [Essais du filtre de stockage](transmissions/2026-12-29-H0D-01B-BAC-06T-filtre-stockage.md). Les deux cas réels sans champ passent. Verdict strict de 10/12, avec deux écarts sur la présence de la propriété préparée pour les valeurs null injectées.

**TM #46 après F5.** [Persistance du filtre de stockage](transmissions/2026-12-29-H0D-01B-BAC-06T-f5-pr46.md). Les trois essais ciblés expliquent les deux écarts sur null. Huit contrôles conformes avant et après rechargement sur une copie sans stockage. Les deux sources historiques échouent encore.

**Restauration locale vérifiée.** [Ouverture de la restauration](transmissions/2026-12-29-H0D-01B-BAC-06T-restauration.md). Les douze contrôles passent sur la copie de la sauvegarde antérieure à #46. Les 26 empreintes concordent. Les deux échecs de stockage sont reproduits.

**Filtre #46 sur la restauration après F5.** [Filtre sur les deux fiches restaurées](transmissions/2026-12-29-H0D-01B-BAC-06T-filtre-restauration.md). Les deux échecs de préparation disparaissent. Il reste 190 messages addScalar et cinq messages larger.

**2 janvier 2027 · [Persistance de la DEF](transmissions/2027-01-02-H0D-01B-BAC-06T-def-f5.md)** — Les quatre copies ciblées passent les 20 contrôles après F5 avec les mêmes bilans qu’avant. Les 26 sources contrôlées restent intactes. Le chargement comporte toujours 190 erreurs `addScalar` et cinq `larger` pendant les préparations historiques.

**2 janvier 2027 · [Essai intégré sur la restauration](transmissions/2027-01-02-H0D-01B-BAC-06T-restauration-lot.md)** — Après F5, le stockage des 25 fiches historiques de la restauration est conforme. Leurs calculs et ceux du jeton non lié correspondent aux 26 références. Une charge totale reste absente sur un objet du monde, hors du lot.

**2 janvier 2027 · [Journal de chargement après correction](transmissions/2027-01-02-H0D-01B-BAC-06T-chargement-lot.md)** — Sur les 46 mêmes documents au chargement local, les occurrences de `addScalar` passent de 190 à zéro et celles de `larger` de cinq à zéro. Un seul avertissement de calcul incomplet demeure, sur un objet du monde.

**2 janvier 2027 · [Relecture et modèle complet #46](transmissions/2027-01-02-H0D-01B-BAC-06T-redemarrage-pr46.md)** — Les 26 bilans relus concordent avec le relevé après F5. Le modèle complet de TM #46 passe les 52 préparations en mémoire. Le fichier v1.29 servi par le module local correspond à #41. Le journal fourni couvre le script et ses simulations.

**2 janvier 2027 · [Fichier #46 servi et modèle du monde](transmissions/2027-01-02-H0D-01B-BAC-06T-service-pr46.md)** — Le fichier v1.29 servi par le module local correspond à #46 avec et sans cache. Le système du modèle Créature enregistré dans la restauration correspond à #41. Les 26 bilans sont inchangés.

**2 janvier 2027 · [Modèle Créature #46 enregistré dans la restauration](transmissions/2027-01-02-H0D-01B-BAC-06T-modele-monde-pr46.md)** — La révision 3034657918 persiste après F5. Les 26 bilans et les sources sont inchangés. Sur les 46 mêmes documents, aucune erreur `addScalar` ou `larger` observée. Le calcul de charge de l’objet indépendant reste à traiter.

**2 janvier 2027 · [Inventaires des trois mondes H0D](transmissions/2027-01-02-H0D-01B-BAC-06T-inventaires-locaux.md)** — Les 69 identifiants de documents inventoriés dans H0D Test sont présents dans le pilote. 65 empreintes identiques et quatre écarts, dont une scène avec quatre jetons non liés supplémentaires dans H0D Test. Le pilote contient aussi 14 documents absents de la cible.

**Reprise immédiate** — Préserver la scène de H0D Test. Comparer les fiches et les jetons divergents, vérifier le compendium local et tester le modèle #46 sur copies temporaires avant toute écriture. Aucun transfert ou nettoyage à ce stade. Appliquer ensuite la [décision de consolidation](DECISIONS.md) après validation locale. BAC à sable reste exclu.

**Forge Test en attente.** Terminer les contrôles locaux, qualifier les limites de la protection des PV et les autres anomalies, vérifier la restauration et faire valider les versions candidates avant tout déploiement. La campagne vient après le test hébergé. Aucun changement de feuille de route.

## Historique du 15 décembre, avant les corrections du pilote

[Transmission addScalar et DEF](transmissions/2026-12-15-H0D-01B-BAC-06T-addScalar.md) : pilote TM #41 4696063e intégré et recette ciblée positive selon transmission précédente ; stockage PJ et quantité5 des deux piles, PV12 et inventaire12 conservés après F5, redémarrage conforme (contrôle SHA Equipment installé à rapprocher). Erreur addScalar reproduite, total amélioration attaque absent sur Item malgré 9 inputs présents, puis calculs finaux conformes à bonus nul. Test +2 attaque : 4→6, persistant. **Nouveau blocage : amélioration DEF +2 calculée sur Item et lignes DEF_Aff/Hid, mais agrégat0 et DEF11 au lieu de 2/13, défaut persistant après F5.** Prochaine action : inspecter lookup local CSB6.1.2 et son contexte d'évaluation ; arbitrer avant correctif. BAC-06T ouvert, aucun nouveau chantier, Forge bloqué.

## Statuts et preuves

- PROPOSÉ : idée/spécification sans autorisation ou sans réalisation.
- VALIDÉ MJ : décision explicite ; ne signifie ni implémenté ni publié.
- IMPLÉMENTÉ : code présent à un SHA identifié ; préciser branche/main.
- TESTÉ : résultat effectivement observé, portée, environnement, SHA.
- VALIDÉ BAC : PASS pour les contrôles nommés, sans extrapolation ; échecs et limites conservés.
- PUBLIÉ : release de production identifiable, distincte d'un commit Git ou d'une PR. La documentation peut être sur main sans release.
- NON EXÉCUTÉ / BLOQUÉ / INCONNU : ne pas assimiler à PASS. Une CI verte ne certifie pas Foundry.

| Chantier | État |
|---|---|
| H0D-00 | Audit réalisé selon les sources ; rapport original incomplet ici ; 20 anomalies non closes |
| H0D-01A | Architecture et D01–D06 validés selon prompt H0D-01B V1 ; formulation originale détaillée à rapprocher |
| H0D-01B | En cours. Tests locaux ciblés du pilote, des protections P0 et de la stabilisation CSB. Persistance du Conseil vérifiée sur trois témoins. Génération de Tarek vérifiée partiellement. DD validé sur copies et à la création de Nerys avec #28. Correction ciblée des erreurs de préparation sur copies. Comparaison de #44 sur 26 cas, huit scénarios ciblés de #45 et 28 simulations conformes sur copies complétées. Persistance après F5 et redémarrage confirmée sur un témoin #45. Persistance après F5 confirmée sur une copie #46. Restauration locale vérifiée. Le filtre #46 corrige les deux échecs de préparation dans la copie restaurée. Après correction ciblée, les 26 bilans concordent et le journal après F5 ne montre plus d’erreur addScalar ou larger. Le modèle complet de #46 passe 26 comparaisons temporaires. Le module sert #46 et le modèle Créature de la restauration correspond à #46 après F5. PR fonctionnelles en brouillon. |
| H0D-02 | Non lancé |
| H0D-03 | Non lancé comme chantier V2 ; défauts CSB historiques diagnostiqués dans la recette 01B |
| H0D-04 | Non lancé |
| H0D-05 | Non lancé |
| H0D-06 | Non lancé ; garde-fou anticipé PR #10 |
| H0D-07 | Non lancé ; garde-fou anticipé PR #7 |
| H0D-08 | Non lancé ; garde-fou anticipé PR #26 |
| H0D-09 | Non lancé |
| H0D-10 | Non lancé ; risques Loot ouverts |
| H0D-11 | Non lancé |
| H0D-12 | Non lancé |
| H0D-13 | Non lancé |
| H0D-14 | Non lancé |
| H0D-15 | Non lancé |

« Non lancé » signifie aucun démarrage V2 attesté, pas absence de fonctionnalités historiques.

## Plan de reprise et historique

Les points 1 à 3 décrivent les essais du 15 décembre. Pour le stockage et la DEF, suivre le [journal BAC-06T actualisé](transmissions/2026-12-15-H0D-01B-BAC-06T-addScalar.md).

1. Lire [bilan initial](transmissions/2026-12-14-H0D-01B.md) et [suite stabilisation](transmissions/2026-12-14-H0D-01B-stabilisation.md). CSB 6.1.2 installé selon MJ ; sauvegarde préalable non attestée. 06F–Q montrent que génération reste défectueuse mais réparation explicite permet DEF/ATK/DMG, jets indépendants et combinés testés. Ne pas répéter ces essais sans raison de non-régression.
2. BAC-06R : recette ciblée réalisée, [bilan BAC-06R](transmissions/2026-12-15-H0D-01B-BAC-06R.md). Maela conforme après F5, doublons 7/7 et non-régression P0 12/12 (un Token). Générique validé au head initial ; Conseil et protections au head 42831e73a68d4cbc5b649faf3c6d2dfa1b3ec53a. Erreurs CSB de création et tests complémentaires restent ouverts. Kael conservé comme témoin. Ne pas fusionner.
3. BAC-06S ciblé réussi (Creature #8). [bilan ciblé PNJ v1.29](transmissions/2026-12-15-H0D-01B-BAC-PNJ-bilan.md) : TM #41 head 1531778b installé ; révision Maela et conservation Actor/Token 7/7, simulations verdict 6/6 et portée 10/10. Retour TM #39 confirmé par MJ. [candidat Equipment / BAC-06T](transmissions/2026-12-15-H0D-01B-equipment.md) : PR #8 head 89779e19, CI verte, installée ; génération, P0, stock, livraison et refus ciblés réussis. [diagnostic BAC-06T](transmissions/2026-12-15-H0D-01B-BAC-06T-diagnostic.md) : clamp PV démontré (max0 alors que maximum calculé absent), stockage candidat 815d486d CI verte non installé ; sécuriser bornes et refaire recette ciblée avant clôture BAC-06T. Puis vérifier Machine. Divergence macro/fiche, tests complémentaires et politique Tokens restent ouverts. Ne pas refaire les recettes ciblées sans raison de non-régression.
4. Développer réparation historique ciblée (snapshot source, prévisualisation, validation, relecture, vérification, restauration), jamais recréer les Items, ni remplacer une valeur existante. Traiter les 41 visibilityFormula suspectes, affichage Armure/dégâts, chat sombre/doré et HTML brut, 55 avertissements Catalogue, libellé Adapter. Aucune de ces corrections n'est encore implémentée. Refaire les tests pertinents sur CSB 6.1.2.
5. Arbitrage MJ sur flags.h0d et Tokens ; garder bacValidated:false et contractCertified:false jusqu'à validation explicite. Risques P0 transactions, concurrence et autres tests résiduels restent ouverts.
6. Consolider le bilan de clôture H0D-01B, faire valider les résultats et limites, transmettre à Prompts. Rapprocher les sources manquantes de ROADMAP et ANOMALIES.
7. Fusion des PR fonctionnelles uniquement sur autorisation explicite et preuves suffisantes ; main déclenche une release pour les consommateurs. Vérifier CI, ZIP, versions/manifeste, restauration et rollback avant toute publication.
8. Sauvegarder sur Forge, vérifier sur BAC-à-SABLES hébergé avant campagne ; jamais de migration automatique. Ne lancer H0D-02 qu'après clôture/autorisations adéquates.

## Entretien de la documentation

À chaque fin de session de développement significative, interruption ou clôture, mettre à jour ce fichier, [DECISIONS](DECISIONS.md), [COMPATIBILITE](COMPATIBILITE.md), [ANOMALIES](ANOMALIES.md) si concernés, puis créer une transmission datée dans [transmissions/](transmissions/README.md). Ne modifier ROADMAP que sur décision du MJ. Vérifier le head distant, créer un commit docs-only non forcé, relire les fichiers et les preuves, signaler toute impossibilité d'écriture. Ne pas écraser les transmissions anciennes ; ne jamais publier de secrets, données de campagne privées, exports de monde ou identifiants personnels. Cette obligation de travail s'applique lors des prochaines interventions ; aucune automatisation d'arrière-plan n'est activée.
