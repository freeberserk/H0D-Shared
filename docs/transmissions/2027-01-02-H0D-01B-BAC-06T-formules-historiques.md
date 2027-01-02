# H0D-01B · BAC-06T · Formules historiques et DEF

## Périmètre

Rapport local du 29 décembre 2026 analysé le 2 janvier 2027. Foundry 14.368, CSB 6.1.2, monde BAC-06T - Restauration PR45 après correction des deux filtres. Les 25 fiches et le jeton non lié sont restés intacts. Le témoin #45 est inchangé. Aucun transfert, nettoyage, déploiement ou changement de statut des PR.

## Ce que montre l’essai

- 34 simulations, soit 68 préparations temporaires. Aucun échec de préparation ou erreur de calcul enregistré pendant ces simulations. Les erreurs au démarrage sur les fiches persistantes restent un sujet distinct.
- 22 cas sur 26 passent tous les contrôles du rapport. Dans quatre cas de révision 3034657910, les formules seules laissent un calcul d’affichage de DEF supplémentaire non résolu au deuxième passage. Le total de DEF ne varie pas. Le verdict global du rapport reste négatif.
- Avec les compléments nécessaires sur huit cas, les 26 bilans finaux correspondent à la référence et restent stables. Aucun calcul manquant en fin de simulation. Ces essais ne modifient aucune valeur déjà renseignée et ne déterminent aucun porteur de ressource.

## Prochain contrôle local

Dans la seule restauration, créer quatre copies techniques identifiables des cas concernés. Tester ensemble les sept expressions ciblées et les valeurs neutres absentes sur 19 équipements (171 champs), ainsi que deux DD par défaut. Comparer les données enregistrées et les résultats avant et après F5. Vérifier les PV, les défenses, les attaques, les DD, les équipements, les diagnostics et l’intégrité des sources. Distinguer dans le journal les erreurs des originaux de celles des témoins. Un succès sur les copies ne suffira pas à valider le démarrage du monde entier.

Après validation locale complète, appliquer la [décision de transfert avant nettoyage](../DECISIONS.md). Forge de test puis serveur de jeu demeurent des étapes distinctes.

## Références techniques

Fichiers suivis dans H0D-template-manager, `data/templates/H0D_Actor-template-creature-v1.29.json` et `scripts/h0d-equipment-defaults.js`. Les PR restent en brouillon. Aucune exécution GitHub Actions de type push ou pull_request trouvée sur les cinq têtes consultées. Les contrôles locaux du modèle et de son intégration passent sur le candidat #46, ainsi que les 18 tests des valeurs par défaut et champs numériques.

| PR | Branche et révision de base | Branche et révision testée |
| --- | --- | --- |
| [#42](https://github.com/freeberserk/H0D-template-manager/pull/42) | `h0d-01b/bac-creature-v129` · `4696063efba790c92aaeda746d8b74439fbd2cfe` | `h0d-01b/bac-06t-def-attente` · `3ec10529da555a5f1dac9d9249d63b7e176f4836` |
| [#43](https://github.com/freeberserk/H0D-template-manager/pull/43) | `h0d-01b/bac-06t-def-attente` · `3ec10529da555a5f1dac9d9249d63b7e176f4836` | `h0d-01b/bac-06t-profils-creatures` · `cc7938d7395381606b89d63527ee51a236f4bd04` |
| [#44](https://github.com/freeberserk/H0D-template-manager/pull/44) | `h0d-01b/bac-06t-profils-creatures` · `cc7938d7395381606b89d63527ee51a236f4bd04` | `h0d-01b/bac-06t-bonus-equipement` · `22685c2a353c62fea5cdf0eee62f6786d67a49e2` |
| [#45](https://github.com/freeberserk/H0D-template-manager/pull/45) | `h0d-01b/bac-06t-bonus-equipement` · `22685c2a353c62fea5cdf0eee62f6786d67a49e2` | `h0d-01b/bac-06t-portee-delai` · `300a9bb9a973fb510fbd0661645ea87e2a76e602` |
| [#46](https://github.com/freeberserk/H0D-template-manager/pull/46) | `h0d-01b/bac-06t-portee-delai` · `300a9bb9a973fb510fbd0661645ea87e2a76e602` | `h0d-01b/bac-06t-filtre-stockage-ressources` · `30c8efe62f4a74eadb2fbce79b07287cf443f478` |
