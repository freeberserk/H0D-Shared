> **Archive du 11 décembre 2026.** Les statuts d'exécution de ce document sont historiques. Le dépôt a été importé, le pilote et les PR ont été testés localement. Pour l'état courant et les limites, lire [AVANCEMENT](AVANCEMENT.md) et [transmission 14/12](transmissions/2026-12-14-H0D-01B.md).

# Intégration reproductible

## Choix

| Méthode | Bilan |
|---|---|
| Copie manuelle | rejetée : pas de provenance ou contrôle fiable |
| Import depuis main/raw URL | rejeté : mutable, dépendance réseau en jeu |
| Sous-module Git figé | viable mais exige checkout récursif, packaging et droits supplémentaires |
| Paquet npm/registre privé | viable mais registre et authentification supplémentaires, non nécessaires au départ |
| **Vendoring Git immuable + lock SHA-256** | retenu : source exacte par commit, contenu vérifiable localement, pas de réseau au build de release |

Un commit source entier (40 caractères SHA-1 Git) est requis. `tools/vendor.mjs sync` lit uniquement les blobs Git de ce commit (et non le working tree) pour `src/`, `schemas/` et `package.json`. Chaque fichier est copié dans `vendor/h0d-shared/`, avec lock `h0d-shared.lock.json` listant version, commit, chemins et SHA-256. Aucun contenu modifié ou fichier supplémentaire dans la cible n'est écrasé silencieusement : une vérification précède le remplacement. L'étape de sync est réservée à une branche de développement. Vérifier la provenance du clone distant et le commit approuvé ; les empreintes ne protègent pas d'un remplacement simultané malveillant du code et du lock. Le script est un utilitaire de développement ; ne jamais l'exécuter dans Foundry.

## Procédure

1. Créer le dépôt distant `freeberserk/H0D-Shared` vide après choix de visibilité et licence. Le bundle local fourni permet de conserver le SHA. Aucune publication npm. Pour les consommateurs publics, un dépôt public facilite le contrôle, mais même privé le code embarqué sera visible dans les ZIP publics ; ne jamais inclure de données sensibles. Le propriétaire choisit la visibilité.
2. Cloner le dépôt source, vérifier la référence approuvée. Le commit local de livraison est un candidat, pas une release publiée.
3. Dans une branche consommateur, depuis le clone H0D-Shared, exécuter (adapter les chemins) :

```sh
node tools/vendor.mjs sync . <SHA_COMPLET_APPROUVE> ../consumer/vendor/h0d-shared
node tools/vendor.mjs verify ../consumer/vendor/h0d-shared
```

4. Conserver également l'outil `vendor.mjs` au même commit approuvé dans `consumer/tools/h0d-shared-vendor.mjs` et enregistrer son origine/empreinte dans la PR. L'outil ne s'embarque pas dans le ZIP de Foundry. Commit des fichiers vendor et du lock. L'import ESM, depuis `scripts/foo.js`, est `../vendor/h0d-shared/src/index.mjs`. Ne pas ajouter de `relationships` Foundry vers H0D-Shared.
5. Ajouter à la CI consommateur, avant tests :

```yaml
- name: Verify pinned H0D Shared content
  run: node tools/h0d-shared-vendor.mjs verify vendor/h0d-shared
```

Dans le zip de release existant, inclure `vendor/h0d-shared` explicitement et contrôler l'extraction/import. Conserver les conditions qui interdisent la publication sur PR. Pas de changement simultané des onze dépôts. Une future amélioration de CI peut vérifier indépendamment le lock contre le commit approuvé, si le clone est accessible ; le build de release n'a pas besoin de cette connexion.

## Intégration initiale recommandée

Catalogue (H0D-02) : adopter d'abord les utilitaires d'identification, de normalisation et de statut, sans exposer de nouvelle capacité fictive. Conserver `getStatus` historique tel quel jusqu'à décision d'adaptateur (un nouveau nom ou facade contractuelle avec compatibilité), car son format est déjà consommé. Ne jamais remplacer ses retours en place sans tests. Template Manager (H0D-03), Visuels (H0D-04), Builders (H0D-05/06/07/08), Equipment (H0D-09, avant les Builders spécialisés), Loot (H0D-10/11), Encounter (H0D-12), Health/Tooltip (H0D-13). Fixer les versions minimales seulement après validation effective.

## Première publication du dépôt (opérateur)

Créer un dépôt vide sur GitHub (ne pas initialiser avec README). Une fois le fichier `.bundle` téléchargé :

```sh
git clone --branch main H0D-Shared-1.0.0-rc.1.bundle H0D-Shared
cd H0D-Shared
git remote set-url origin https://github.com/freeberserk/H0D-Shared.git
git log -1 --oneline
npm run check
npm test
git push -u origin main
```

Le push ci-dessus n'est à effectuer qu'après choix de visibilité et autorisation. Ne créer aucun tag stable ou release production avant les critères d'acceptation. Le ZIP source fourni constitue une alternative, mais une réinitialisation Git à partir du ZIP produira un nouveau SHA ; utiliser le bundle pour préserver le commit.
