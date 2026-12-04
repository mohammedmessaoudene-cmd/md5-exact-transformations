# R35 — Recherche d’une réduction effective des candidats MD5

**4 décembre 2026 — Campagne R35_EXCLUSION_AFFINE_CONDITIONNELLE.**

**Le prompt directeur est écrit et exécuté. Aucun gain d’inversion MD5 n’est
établi par cette campagne.** Un mécanisme d’exclusion collective a été validé
sur un circuit synthétique, puis appliqué au MD5 complet sur des domaines
contrôlés. Six essais initiaux et six essais après une adaptation justifiée
n’ont exclu aucun groupe. Cinq essais adaptés atteignent un point fixe ; le
sixième atteint le plafond de douze passages.

## 1. Mandat et livrables

Le travail demandé consiste à écarter beaucoup d’entrées à un coût inférieur
à leur évaluation directe, tout en conservant toutes les contraintes du vrai
MD5. Le fichier `PROMPT_DIRECTEUR_REDUCTION_REELLE_MD5.md` fournit un programme
de recherche de 2 647 mots : invariant, coût total, protocole, contrôles,
contre-revue, adaptation et conditions strictes de succès. Il sépare un résultat
synthétique, une amélioration de représentation, un bénéfice local et une
méthode générale.

Le coordinateur de cette conversation a écrit le moteur, son adaptation et
l’intégration MD5. Luna a contrôlé les précédents ; Sol a fourni la formulation
mathématique et le circuit de contrôle ; Terra a vérifié les règles et les
résultats par des oracles indépendants. La délégation d’implémentation à Sol
s’est interrompue avec une erreur de plateforme signalant un risque cyber
possible ; elle n’a pas été relancée. Seul le travail réellement livré lui
est attribué. Aucun comité humain ou autre compte Pro n’a été consulté.

## 2. La piste a passé un contrôle de non-répétition

L’idée générale de rejeter des sous-cubes n’était pas nouvelle dans le projet.
R15 avait déjà des exclusions par contradiction et R33 une propagation exacte
sur les facteurs. Cette première formulation a donc été rejetée comme répétition.

La variante admise maintient un système **global** d’équations binaires et le
confronte aux tables **non linéaires exactes**, puis réinjecte les conséquences.
Elle est distincte des domaines unaires, des seules égalités binaires et de la
compression de témoins après jointure. Le principe des parités n’est pas présenté
comme une invention ; c’est le comportement de cette boucle précise qui est testé.

L’audit ciblé et sa couverture sont dans `history/`. Huit rapports précédents
pertinents sont copiés avec leurs empreintes. Le résumé de la reprise programmée
R34 est également conservé ; son paquet intégral n’a pas été récupéré dans cet
environnement. Sa conclusion sur les témoins compacts est utilisée avec cette
limite documentaire. Les anciennes expériences ne sont pas toutes réexécutées.

## 3. Le mécanisme et sa portée logique

On représente chaque opération par l’ensemble exact des valeurs autorisées
sur quelques fils booléens. Un système global E contient des équations de
parité nécessaires. Pour chaque facteur :

1. Calculer les conséquences de E sur ses quelques fils.
2. Écarter de sa table les lignes qui contredisent ces conséquences.
3. Si la table devient vide, conclure à une contradiction.
4. Sinon, ajouter seulement des équations vraies sur toutes les lignes restantes.
5. Répéter lorsque le système affine s’enrichit.

Toute solution réelle doit rester dans les supports conservés et satisfaire E.
Cette propriété justifie les rejets. Une enveloppe affine peut cependant contenir
des affectations qui ne satisfont pas les relations non linéaires. Une relaxation
cohérente donne donc UNKNOWN, jamais SAT. Le programme ne remplace pas les tables
exactes par leur seule enveloppe et continue de les consulter.

Cette utilisation d’une approximation sûre s’inscrit dans le cadre classique
[d’interprétation abstraite de Cousot et Cousot](https://www.di.ens.fr/~cousot/COUSOTpapers/POPL77.shtml).
La preuve spécifique et ses hypothèses figurent dans `theory/HYPOTHESE_R35.md`.
Aucune nouveauté mondiale de ce cadre n’est revendiquée.

## 4. Contrôle positif : une exclusion groupée existe bien

Le circuit synthétique combine des parités en anneau et une opération de majorité.
Une somme des parités impose a=s. Sur le groupe s=1, cela impose a=1 et b+c=1.
Aucune ligne de la table exacte Maj(a,b,c)=0 ne satisfait ces conditions.
Le groupe est donc vide de solutions. Le groupe s=0 contient le témoin nul.

| Paramètre | Entrées du groupe exclu | Vérification |
|---|---:|---|
| m=3 | 4 096 | Certificat rejoué et contrôle exhaustif indépendant |
| m=8 | 134 217 728 | Certificat constructif rejoué indépendamment |
| m=32 | 2^99 | Certificat constructif rejoué indépendamment |

Ces grandes collections n’ont pas été parcourues pour produire les certificats.
La preuve mathématique creuse combine O(m) équations. Les fichiers de certificat
utilisent toutefois des masques hexadécimaux, donc leur format peut prendre
O(m²) bits ; il ne faut pas lui attribuer la borne du format théorique creux.
Les temps de construction enregistrés excluent sérialisation et rejeu : ils
ne sont pas un bilan complet de coût. Le contrôle montre un mécanisme, pas une
performance cryptanalytique MD5.

La contre-revue a corrigé une phrase : Maj(a,b,c)=0 se décompose en contraintes
binaires interdisant deux bits à 1. Cela n’invalide ni la contradiction globale,
ni l’échec de la propagation unaire et des seules substitutions d’égalité/négation
dans l’encodage déclaré. La portée exacte est conservée dans la preuve.

## 5. Application au MD5 complet

Le calcul conserve les 64 étapes, l’état initial, le bourrage, la longueur,
les rotations, les additions modulo 2^32, le feed-forward et les 128 bits du
digest. Le même M0 est partagé à ses quatre utilisations. Le code de référence
suit [la RFC 1321](https://www.rfc-editor.org/rfc/rfc1321.html). Cette référence
est utilisée pour l’algorithme, pas pour ses anciennes conjectures de sécurité.

Le message a quatre octets, interprétés comme un entier de 32 bits. Une cible
fraîche a été générée après le gel du protocole. Six groupes ont été fixés :
4, 256 et 1 048 576 entrées, avec pour chaque taille un préfixe contenant le
message de contrôle et un préfixe où le bit 31 est inversé. Les bits fixés sont
une information publique de domaine fournie aussi à la référence ; ils ne sont
pas comptés comme des bits retrouvés.

Le programme reçoit le digest et la description du groupe, sans le message
complet source. Cette séparation logique n’est pas un aveuglement externe.
Un groupe opposé aurait pu contenir une collision : son absence de solution
a été vérifiée, et non supposée.

Les groupes de tailles différentes sont imbriqués. Les six audits effectuent
2 097 672 évaluations, sur une union de 2 097 152 messages distincts. Le même
témoin se retrouve dans les trois groupes qui le contiennent. Ce ne sont ni
six domaines indépendants ni trois nouvelles préimages découvertes par le
mécanisme proposé.

## 6. Budgets et référence équitable

Les plafonds par configuration sont : 12 secondes internes, 20 secondes pour
le sous-processus, 512 Mio d’espace d’adressage, 28 millions d’unités de travail
pour le prétraitement, 80 millions pour la clôture affine, 12 passages et quatre
millions d’emplacements de mots de 64 bits pour la base. Dans l’adaptation,
le dernier plafond couvre base et cache de formes normales.

Les unités sont des compteurs définis dans le code, pas des instructions CPU ni
des équivalents MD5. La mémoire RSS est relevée séparément. Aucun plafond n’a
été augmenté pour obtenir un résultat favorable.

La référence utilise les noyaux C R30 aux coupures 43 et 61, sur les mêmes
intervalles et avec le même digest. Trois répétitions sont enregistrées et la
médiane de la meilleure référence est retenue. La recherche s’arrête au premier
témoin lorsqu’il existe ; elle parcourt le groupe entier sinon. Les scans C à
64 étapes et l’énumération `hashlib` servent d’oracles d’audit séparés.

## 7. Résultats initiaux et adaptation

Les six premiers essais ont atteint les 80 millions d’unités lors du premier
passage. Environ 60 à 63 millions étaient consommées par le calcul répété des
formes normales. Le résultat restait UNKNOWN : aucun groupe exclu.

L’adaptation a conservé exactement les mêmes équations mais a partagé leurs
substitutions. Une ligne échelonnée de pivot v ne contient que des colonnes
inférieures : les formes normales peuvent être calculées en ordre croissant
et réutilisées. L’équivalence a été vérifiée indépendamment. Le cache est
compté, sa construction et ses écritures sont débitées ; le budget mémoire
ne s’applique pas uniquement à la base.

| Groupe | Taille | Pilote (s) | Adaptation (s) | Référence C (s) | Passages adaptés | Résultat adapté |
|---|---:|---:|---:|---:|---:|---|
| k2-contains | 4 | 1.615 | 1.803 | 0.00000370 | 11 | UNKNOWN_FIXPOINT |
| k2-opposite | 4 | 1.646 | 1.259 | 0.00000340 | 5 | UNKNOWN_FIXPOINT |
| k8-contains | 256 | 1.530 | 1.133 | 0.00001407 | 4 | UNKNOWN_FIXPOINT |
| k8-opposite | 256 | 1.514 | 0.989 | 0.00002099 | 4 | UNKNOWN_FIXPOINT |
| k20-contains | 1048576 | 1.467 | 1.661 | 0.00907404 | 9 | UNKNOWN_FIXPOINT |
| k20-opposite | 1048576 | 1.442 | 1.886 | 0.05343763 | 12 | UNKNOWN_BUDGET |

Les temps du filtre incluent création du circuit, prétraitement, clôture et
lancement du processus. Ceux de la référence incluent la préparation de sa
requête et son parcours, à bibliothèque native déjà compilée et chargée.
Compilation et contrôles ne sont pas prétendus gratuits dans un coût complet ;
ils sont hors des deux colonnes de résolution. Même les temps internes seuls
n’établissent ici aucun bénéfice pour le filtre. Les microsecondes sur les
petits groupes sont indicatives et ne fondent aucune extrapolation statistique.

L’adaptation termine cinq points fixes, après 11, 5, 4, 4 et 9 passages selon
les cas. Le dernier essai s’arrête au plafond de douze passages. Les tables
perdent de 77 à 364 lignes auxiliaires et les systèmes gagnent des équations,
mais aucun groupe d’entrées n’est exclu. Les pics RSS adaptés vont d’environ
57,3 à 62,3 Mio.

Sur le groupe vide de 1 048 576 messages, le filtre adapté coûte environ
1,886 seconde sans conclure ; la référence exhaustive prend environ 0,05344
seconde. Une procédure combinée devrait encore exécuter la référence après
UNKNOWN : elle serait plus coûteuse sur cet essai. La réduction d’informations
internes n’est donc pas créditée comme réduction des candidats.

## 8. Ce qui a été contrôlé indépendamment

- 4 112 petits systèmes de facteurs, avec toutes leurs affectations énumérées.
  Les 2 284 exclusions sont correctes dans ce corpus ; 1 828 résultats restent
  UNKNOWN, dont une contradiction volontairement invisible à la relaxation.
- 1 000 systèmes affines projetés, comparés à l’existence de prolongements par
  un oracle exhaustif.
- 2 000 systèmes affines pour comparer les formes normales partagées et les
  projections à la version scalaire et à l’oracle.
- 2 500 systèmes de facteurs supplémentaires pour comparer les deux modes ;
  909 exclusions et 1 591 points fixes inconnus, sans faux négatif observé.
- Rejeu indépendant des trois certificats synthétiques.
- Énumération `hashlib` complète des six groupes MD5, puis contrôle des cibles,
  des préfixes, des références C, des médianes et des empreintes.
- Concordance de l’adaptation avec les mêmes groupes et les mêmes vérités
  précédemment vérifiées, sans prétendre à une confirmation sur de nouvelles cibles.

Ces contrôles finis ne sont pas une preuve universelle du programme. Les
compteurs internes ne sont pas tous reproduits par une deuxième implémentation.
Le moteur affine générique ne fournit pas encore une trace compacte permettant
un rejeu indépendant de chaque exclusion MD5. Aucun rejet MD5 n’a été produit ;
le coût d’un tel vérificateur reste donc un préalable à un éventuel gain futur.

## 9. Décision

**Le critère final demandé reste non atteint.** L’expérience établit un mécanisme
valide sur une famille synthétique et des limites mesurées de cette application
au MD5. Elle ne prouve pas l’impossibilité de l’inversion MD5 ni celle de toutes
les méthodes algébriques.

Relancer sans changement les cinq états fixes n’ajoute aucune information selon
ces règles. Pour aller plus loin, il faut transmettre une relation non affine
supplémentaire avec un coût maîtrisé. `NEXT_HYPOTHESIS.md` décrit une proposition
non testée : identifier des fonctions non linéaires équivalentes sous les relations
affines globales, par exemple deux conjonctions qui représentent exactement le
même prédicat. Une illustration distingue cette règle de la seule clôture R35.
Il faut vérifier qu’elle n’est pas déjà appliquée par les anciens constructeurs,
puis en mesurer le coût avant une nouvelle campagne MD5.

L’état scientifique reste OPEN. La campagne expérimentale est terminée et
archivée comme CHECKPOINT. Les résultats négatifs et les états fixes sont
conservés pour prévenir des reprises identiques.

## 10. Reproduction et contenu du dossier

Python 3.12 et sa bibliothèque standard suffisent pour le moteur et les audits.
Un compilateur C est nécessaire pour reconstruire la référence native. Le
binaire compilé, spécifique à la machine, n’est pas inclus ; sa source l’est.
Les reçus et les sources des deux variantes sont préservés.

```text
python -B md5_r35/audit/soundness_checks.py
python -B md5_r35/audit/dag_checks.py
python -B md5_r35/audit/synthetic_cert_checks.py
python -B md5_r35/audit/pilot_receipt_checks.py
python -B md5_r35/audit/adaptation_receipt_checks.py
python -B md5_r35/engine/replay.py scalar k20-opposite
python -B md5_r35/engine/replay.py dag k20-opposite
python -B md5_r35/engine/build_reference.py
```

`replay.py` copie la variante dans un dossier temporaire et n’écrase pas les
reçus. Les durées changent selon la machine. Les scripts d’audit retrouvent les
anciennes sources du pilote dans `engine/baseline/`. Le manifeste SHA-256 couvre
les fichiers livrés. La génération d’un nouveau pilote refuse d’écraser les
cibles conservées ; une nouvelle hypothèse doit disposer de son propre dossier.
