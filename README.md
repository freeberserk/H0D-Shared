# H0D-Shared — fondations techniques

**Point d'entrée documentaire H0D V2** (actualisé le 15/12/2026). Pour reprendre une conversation, commencer par [AVANCEMENT.md](docs/AVANCEMENT.md), puis la [dernière transmission](docs/transmissions/README.md). Le chantier 01B reste ouvert, reprise BAC ergonomique v1.29 (tirs ciblés depuis fiche, révision panneaux et divergence Attaques ; Equipment ensuite). Ce dépôt n'est pas un module Foundry.

| Registre | Rôle |
|---|---|
| [ROADMAP](docs/ROADMAP.md) | Périmètres et ordre retrouvés de la feuille de route, limites des sources |
| [ARCHITECTURE](docs/ARCHITECTURE.md) | Responsabilités et communications cibles |
| [DECISIONS](docs/DECISIONS.md) | Arbitrages confirmés et questions ouvertes |
| [COMPATIBILITE](docs/COMPATIBILITE.md) | Versions, contrats, dépendances et validations observées |
| [ANOMALIES](docs/ANOMALIES.md) | Suivi des vingt anomalies, risques et nouveaux constats |
| [AVANCEMENT](docs/AVANCEMENT.md) | État actuel, reprise et contraintes |
| [transmissions/](docs/transmissions/README.md) | Journal des bilans successifs et modèle d'entretien |

Documents techniques existants maintenus : [CONTRATS](docs/CONTRATS.md), [INTEGRATION](docs/INTEGRATION.md), [P0](docs/P0.md), [BAC](docs/BAC.md). Le [bilan initial](H0D-01B-Bilan.md) et [TRANSMISSION historique](docs/TRANSMISSION.md) sont conservés ; leurs statuts antérieurs sont dépassés par le bilan actuel. Les prescriptions de mise à jour du dépôt source vide dans INTEGRATION décrivent l'import initial déjà réalisé. Ne pas les rejouer sur main.

**La documentation ne constitue pas un changement de code, une validation de release ou une autorisation de déploiement.** Ne pas inclure de données de campagne privées. À chaque interruption/clôture, suivre le protocole dans AVANCEMENT.

## Présentation et état historique d'origine (11/12/2026)

Le texte suivant est conservé comme présentation de la livraison d'origine ; ses affirmations temporelles ne décrivent pas l'état courant.

**Version candidate : 1.0.0-rc.1.** Contrat cible 1.0.0, non revendiqué par les modules existants. H0D-01B. Bibliothèque JavaScript ESM pure, sans dépendance de production, sans `module.json`, sans code narratif ou mécanique. Elle ne s'installe pas dans Foundry. Aucune écriture au monde, aucun socket, aucun service, aucun téléchargement en partie.

## Démarrer

Node 22+ et Git. Depuis ce dépôt :

```sh
npm run check
npm test
# Facultatif : métaschémas JSON Schema (outil de développement déjà testé en 4.26.0)
python tools/check-schemas.py
```

- `src/index.mjs` : helpers et validations de base, résolution de clés/API, plans de reprise, classification, état interrompu, garde-fou de flags.
- `schemas/` : dix schémas JSON Schema Draft 2020-12 pour les objets de contrat. Les contraintes transversales (unicité d'identité, non-chevauchement des capacités, cohérence entre documents) restent à contrôler par le consommateur et les helpers.
- `tests/` : tests Node natifs, y compris vérification du vendor à partir d'un commit Git immuable.
- `tools/` : vérification et vendoring ; pas de dépendance de production.
- `docs/` : contrats, intégration, état des modules, BAC, P0 et transmission.

## Statut et limites

Les fonctions pures sont testables hors Foundry. Les API métier décrites dans `docs/CONTRATS.md` constituent des spécifications, non des capacités opérationnelles. Le contrat complet d'un fournisseur ne sera annoncé qu'après ses tests et sa validation BAC. Aucun module consommateur n'est intégré à ce commit ; aucun changement automatique de flags ni de données. Le dépôt distant doit être créé par le propriétaire si l'accès à la création n'est pas disponible. Le journal de transactions appartient exclusivement à Loot. Les actions de suppression ne sont pas implémentées.

`docs/INTEGRATION.md` décrit l'installation par copie contrôlée d'un commit immuable, incluant la version et les empreintes des fichiers. Les ZIP de modules devront embarquer les fichiers vendored ; aucune dépendance runtime à GitHub.

Licence : à choisir par le propriétaire avant publication publique ; aucune licence nouvelle n'est imposée par cette préparation.
