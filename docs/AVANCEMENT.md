# Avancement H0D V2 — point de reprise

État arrêté au 14 décembre 2026. **H0D-01B en cours. Reprendre à BAC-06F**, pas à l'import Git ou aux tests P0 déjà réussis. Aucun nouveau chantier fonctionnel autorisé. Les résultats BAC sont des observations du MJ dans le monde local h0d-test, pas des tests sur Forge.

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
| H0D-01B | Bibliothèque importée ; 25 tests ; pilote et 3 P0 en brouillons, CI vertes, recette locale ciblée réussie ; stabilisation CSB et décisions finales ouvertes |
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

## Prochaines étapes ordonnées (plan de reprise, pas modification de ROADMAP)

1. Lire [transmission 01B](transmissions/2026-12-14-H0D-01B.md) et relever versions réellement installées. L'utilisateur n'a pas encore confirmé la sauvegarde ou mise à jour CSB. Vérifier snapshot/restauration du monde local, CSB 6.0.2 ; conserver Foundry 14.368 et sept modules aux SHA indiqués. Pas d'Update All.
2. BAC-06F : tester CSB 6.1.2 sur copie locale après sauvegarde, si compatible au manifeste ; relever version et comparer sans modifier les fiches. Aucun changement Forge. Vérifier Brok (armure initialisée), Eron, Rat, Sang-neuf et une nouvelle création jetable ; mesurer champs bruts, calculés, lignes de conteneur, agrégats, attaques et console. Ne pas confondre absence en source d'un total calculé avec anomalie. Si échec, diagnostiquer ordre/calcul et initialisation séparément ; ne pas injecter de zéro dans une valeur inconnue.
3. Démontrer les améliorations actives/non actives, les valeurs non nulles documentées ou de test, conservation de traits, PV, inventaire et Token. Vérifier les 41 formules de visibilité séparément ; traiter les anomalies résiduelles via correctif isolé si autorisé, tests avant/après, aucune refonte H0D-03.
4. Examiner les 55 avertissements du Catalogue et préparer le libellé Adapter ; ne pas modifier la mécanique ou l'API historique. Vérifier tests restants du protocole BAC (voir transmission et BAC.md) selon leur périmètre ; documenter les risques différés plutôt que prétendre tout testé.
5. Arbitrage MJ sur accès directs flags.h0d, politique Tokens et correctifs éventuels ; conserver bacValidated:false jusqu'à décision et portée de validation explicite. Refaire les tests pertinents après changement de CSB ou de code. Ne pas considérer les tests sur 6.0.2 comme preuve de compatibilité 6.1.2.
6. Consolider le bilan de clôture H0D-01B, faire valider par le MJ les résultats et limites et transmettre à Prompts. Rapprocher les sources manquantes de ROADMAP et ANOMALIES.
7. Fusion des PR fonctionnelles uniquement sur autorisation explicite et preuves suffisantes ; main déclenche une release pour les consommateurs. Vérifier CI, ZIP, versions/manifeste, restauration et rollback avant toute publication.
8. Sauvegarder sur Forge, vérifier sur BAC-à-SABLES hébergé avant campagne ; jamais de migration automatique. Le test local n'est pas une validation Forge. Ne lancer H0D-02 qu'après clôture/autorisations adéquates.

## Entretien de la documentation

À chaque fin de session de développement significative, interruption ou clôture, mettre à jour ce fichier, [DECISIONS](DECISIONS.md), [COMPATIBILITE](COMPATIBILITE.md), [ANOMALIES](ANOMALIES.md) si concernés, puis créer une transmission datée dans [transmissions/](transmissions/README.md). Ne modifier ROADMAP que sur décision du MJ. Vérifier le head distant, créer un commit docs-only non forcé, relire les fichiers et les preuves, signaler toute impossibilité d'écriture. Ne pas écraser les transmissions anciennes ; ne jamais publier de secrets, données de campagne privées, exports de monde ou identifiants personnels. Cette obligation de travail s'applique lors des prochaines interventions ; aucune automatisation d'arrière-plan n'est activée.
