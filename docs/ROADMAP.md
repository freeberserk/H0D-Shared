# H0D V2 — Feuille de route et ordre de travail

Mise à jour : 2026-12-14. Autorité : MJ, conversation centrale « Prompts » du projet JDR Zero Dawn. Ce registre ne remplace pas ses arbitrages. La validation de la feuille de route V2 est attestée par le prompt H0D-01B V1 (§1–3). Le texte intégral de la feuille de route et des prompts futurs n'a pas été retrouvé : les intitulés ci-dessous sont des désignations de périmètre, pas une transcription certifiée.

| Chantier | Périmètre retrouvé | Source / limite |
|---|---|---|
| H0D-00 | Audit transversal des onze modules | Rapport intégral à récupérer |
| H0D-01 | Architecture, contrats intermodules et sécurité | H0D-01 V2 |
| H0D-01A | Spécification, arbitrages D01–D06 | H0D-01B V1 atteste leur validation |
| H0D-01B | Fondations techniques, pilote Shared, protections P0 | [Transmission actuelle](transmissions/2026-12-14-H0D-01B.md) |
| H0D-02 | Catalogue, références canoniques et registre des profils | [INTEGRATION](INTEGRATION.md), [CONTRATS](CONTRATS.md) |
| H0D-03 | Template Manager, structures, audit et Check-up | idem ; sous-lots A–C / D–G retrouvés, intitulés détaillés non récupérés |
| H0D-04 | Visuels | idem |
| H0D-05 | Fondations communes des Builders | idem |
| H0D-06 | Machine Builder | [P0](P0.md) |
| H0D-07 | Creature Builder | [P0](P0.md) |
| H0D-08 | Faction Builder / uniques | [P0](P0.md) |
| H0D-09 | Equipment Builder | [INTEGRATION](INTEGRATION.md) |
| H0D-10 | Loot et journal durable | H0D-01B V1 §5.8, [P0](P0.md) |
| H0D-11 | Commerce / transactions | [P0](P0.md) |
| H0D-12 | Encounter Builder / cycle de vie | H0D-01B V1 §5.6 |
| H0D-13 | Health Manager / Token Tooltip | [INTEGRATION](INTEGRATION.md) |
| H0D-14 | Tests transversaux / intégration | Synthèse antérieure ; intitulé exact à vérifier dans Prompts |
| H0D-15 | Audit final / clôture | Synthèse antérieure ; intitulé exact à vérifier dans Prompts |

## Ordonnancement

Ordre retrouvé dans la synthèse H0D-01A (validation rapportée dans les échanges antérieurs ; texte original à rapprocher de Prompts) :

```text
H0D-00 → H0D-01A → H0D-01B → H0D-02
→ H0D-03 A–C / H0D-04 / H0D-05 / H0D-09
→ H0D-06 / H0D-07 / H0D-08
→ H0D-03 D–G / H0D-10
→ H0D-11 / H0D-12 → H0D-13 / H0D-14 / H0D-15
```

Les barres séparent des lots dont l'ordre interne exact et les possibilités de parallélisation ne sont pas certifiés ici. La documentation d'intégration d'origine mentionne explicitement Equipment avant les Builders spécialisés. Ne pas substituer une ancienne feuille H0D-00 à H0D-10 à la V2. Ne pas créer de nouvelles étapes numérotées ni commencer un lot sur cette seule synthèse. La stabilisation CSB en cours est un travail isolé lié à la recette 01B, pas une ouverture de H0D-03.

Pour les prochaines actions réelles, lire [AVANCEMENT](AVANCEMENT.md). Tout changement d'ordre doit être soumis au MJ et tracé dans [DECISIONS](DECISIONS.md).
