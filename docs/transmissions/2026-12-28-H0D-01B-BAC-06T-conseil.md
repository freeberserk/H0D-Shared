# H0D-01B — BAC-06T, bilan du 28 décembre 2026

**Pilotage local en cours, Forge Test en attente.** Le [journal détaillé](2026-12-15-H0D-01B-BAC-06T-addScalar.md) conserve les essais et les limites successives. Le [point de reprise](../AVANCEMENT.md) donne la suite du chantier.

## Preuves locales

Sur Foundry 14.368 et Custom System Builder 6.1.2, l’export MJ `BAC-06T-Conseil-F5.json` confirme 30 contrôles sur 30. Les trois témoins ont conservé leurs 15 équipements, dont 10 réaffectés par identité. Leurs PV et leurs inventaires restent stables. Les DEF sont de 15, 15 et 17 et les trois DD effectifs valent 16. Les empreintes des trois sources restent inchangées. Les témoins sont conservés pour vérification.

Les deux scripts de Faction Builder correspondent à #27. Le modèle TM #43 a été reconstruit sur la base de #41 avec les corrections #42 et #43. Les témoins ont été créés directement. Ce résultat est distinct du test de création d’un nouveau conseiller via le générateur. L’export seul ne permet pas de confirmer l’absence d’erreurs transitoires dans la console. La restauration du monde reste à démontrer.

## Candidats GitHub examinés

Les six PR de ce tableau sont ouvertes en brouillon. Les exécutions GitHub Actions sont celles observées aux révisions indiquées. Aucune fusion ou livraison Forge pour ce jalon.

| PR | Branche | Base | Révision | GitHub Actions |
|---|---|---|---|---|
| [H0D-template-manager #41](https://github.com/freeberserk/H0D-template-manager/pull/41) | `h0d-01b/bac-creature-v129` | `558fffa978033648052499599f40c3bb1ab48c5c` | `4696063efba790c92aaeda746d8b74439fbd2cfe` | [Réussite](https://github.com/freeberserk/H0D-template-manager/actions/runs/49619881568) |
| [H0D-template-manager #42](https://github.com/freeberserk/H0D-template-manager/pull/42) | `h0d-01b/bac-06t-def-attente` | `4696063efba790c92aaeda746d8b74439fbd2cfe` | `3ec10529da555a5f1dac9d9249d63b7e176f4836` | Aucune exécution trouvée |
| [H0D-template-manager #43](https://github.com/freeberserk/H0D-template-manager/pull/43) | `h0d-01b/bac-06t-profils-creatures` | `3ec10529da555a5f1dac9d9249d63b7e176f4836` | `cc7938d7395381606b89d63527ee51a236f4bd04` | Aucune exécution trouvée |
| [h0d-equipment-builder #8](https://github.com/freeberserk/h0d-equipment-builder/pull/8) | `h0d-01b/csb-equipment-defaults` | `5b775e87344ae5d4b27fa549c586ee6083b37b78` | `815d486d59275c3283c03f1c6f8d02389b5d09ee` | [Réussite](https://github.com/freeberserk/h0d-equipment-builder/actions/runs/49583841062) |
| [h0d-faction-builder #27](https://github.com/freeberserk/h0d-faction-builder/pull/27) | `h0d-01b/csb-equipment-defaults` | `492ce87a1bc943c7c841db85d73829460c193588` | `42831e73a68d4cbc5b649faf3c6d2dfa1b3ec53a` | [Réussite](https://github.com/freeberserk/h0d-faction-builder/actions/runs/49418424102) |
| [h0d-creature-builder #8](https://github.com/freeberserk/h0d-creature-builder/pull/8) | `h0d-01b/csb-equipment-defaults` | `ac9be07519a2c3bece746a61531a8fb2edcdb07a` | `8e50aa21fd08c92178a6a311873c4da777d95dd3` | [Réussite](https://github.com/freeberserk/h0d-creature-builder/actions/runs/49501697996) |

## Ordre de reprise

1. Sur le pilote sauvegardé, vérifier le parcours de création du Conseil avec Tarek s’il est absent. Contrôler les six objets, les calculs, la protection des autres fiches et le journal avant et après F5. Résultat local attendu.
2. Traiter les erreurs de préparation, le stockage, la charge unitaire et les contrôles de protection des PV. Qualifier les autres cas du plan H0D-01B, dont les machines et la réparation historique avec prévisualisation et restauration. Health Estimate est exclu du pilote par décision MJ.
3. Vérifier les versions candidates ensemble, les sauvegardes et le retour arrière, puis présenter les résultats et les limites au MJ. Respecter les décisions de fusion et de publication. Après validation, tester en priorité sur le bac hébergé Forge avant toute intervention sur la campagne.
