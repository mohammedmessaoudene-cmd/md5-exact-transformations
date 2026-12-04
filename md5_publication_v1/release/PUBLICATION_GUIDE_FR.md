# Préparation GitHub et Zenodo

## Objet de ce dossier

Le dépôt public n'a pas été effectué. Les fichiers sont préparés pour une
dernière revue de l'auteur et une reprise Codex. Le statut du texte est
« rapport de recherche / préprint », sans revue par les pairs annoncée.

La documentation officielle consultée le 4 décembre 2026 est indiquée en fin
de fichier. Les interfaces et schémas doivent être revérifiés au moment
du dépôt effectif.

## Deux objets à distinguer

1. **Le préprint** : le PDF, ses sources LaTeX et éventuellement l'archive
   complémentaire. Son titre est celui du manuscrit. Le type recommandé est
   publication / preprint.
2. **L'artefact logiciel** : le dépôt GitHub contenant code, données et
   instructions de reproduction. Son archivage via une release peut produire
   un enregistrement logiciel distinct.

Les deux objets peuvent être reliés lorsqu'ils possèdent leurs vrais
identifiants. Un DOI d'article ne doit pas être réutilisé comme s'il
identifiait une archive logicielle différente.

## Métadonnées préparées

- **CITATION.cff** : informations de citation du dépôt et citation préférée
  du rapport ; aucun DOI ou lien fictif.
- **.zenodo.json** : proposition de métadonnées pour l'archive logicielle
  liée à GitHub.
- **release/ZENODO_PREPRINT_METADATA.json** : aide à la saisie du préprint,
  conservée à part des métadonnées logicielles.
- **release/ZENODO_DESCRIPTION_EN.md** : description prête à relire.
- **release/RELEASE_NOTES.md** : portée et contenu de cette version.

Selon la documentation Zenodo, si .zenodo.json et CITATION.cff sont présents,
.zenodo.json est utilisé pour l'archivage de la release GitHub. Il faut donc
maintenir ces fichiers cohérents plutôt que compter sur leur fusion
automatique.

## Séquence proposée pour le dépôt

1. Terminer la reprise Codex et relire le PDF final ainsi que les
   affirmations de contribution.
2. Vérifier le nom, l'affiliation, les licences et les métadonnées.
   Aucun ORCID, financement ou coauteur n'a été inventé.
3. Rejouer les commandes de reproduction et générer une archive figée
   avec son manifeste.
4. Créer le dépôt GitHub avec son URL réelle, puis mettre à jour la citation
   et les liens de l'article. Ne pas annoncer de badge de CI sans exécution.
5. Créer un brouillon Zenodo pour le préprint. Un DOI peut être réservé
   pour être ajouté au PDF avant le dépôt final ; il n'est enregistré
   qu'une fois le record publié.
6. Publier la version autorisée, puis vérifier le record visible,
   les fichiers, leur version, la licence et les identifiants.
7. Si une archive logicielle distincte est souhaitée, connecter le dépôt
   dans Zenodo avant la release GitHub à archiver, puis vérifier le résultat.
8. Relier les deux enregistrements avec leurs identifiants réels.

La date de publication est la date réelle de mise à disposition publique.
La date de préparation du présent dossier ne doit pas être automatiquement
présentée comme une date de publication antérieure.

## Formulation de contribution recommandée

Étude reproductible de transformations exactes et de leur coût sur des
domaines MD5 courts : reproduction d'un filtre antérieur, certificats de portée
limitée, contrôle synthétique d'exclusion et expériences négatives explicites
sur les mécanismes implémentés.

Éviter : nouvelle inversion générale de MD5, record mondial, acceptation IEEE,
évaluation extérieure déjà effectuée ou propriété nouvelle du seul fait
qu'elle a été retrouvée dans le projet.

## Sources officielles

- GitHub, About CITATION files :
  https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files
- Zenodo, Create new upload :
  https://help.zenodo.org/docs/deposit/create-new-upload/
- Zenodo, Digital Object Identifier :
  https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/
- Zenodo, Enable a repository :
  https://help.zenodo.org/docs/github/enable-repository/
- Zenodo, Describe software :
  https://help.zenodo.org/docs/github/describe-software/
- Zenodo, Archive a release :
  https://help.zenodo.org/docs/vcs/archive-software/vcs-upload/

