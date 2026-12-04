# MD5 numérique — création et nouveaux examens

**4 novembre 2026 — calcul local, sans publication externe**

## Ce qui a été créé

Une fonction `f(x)` qui prend un entier positif ou nul et retourne un entier de
128 bits. Son noyau peut utiliser exclusivement des additions, soustractions,
multiplications, puissances, divisions entières et restes. Aucun texte, objet
octet ni appel à une bibliothèque de hash ne produit sa réponse.

Il s'agit du MD5 standard appliqué à la représentation numérique déclarée,
pas d'un hash nouveau plus facile. Le sens direct est complètement spécifié
par FORMULE_COMPLETE.md. Une inverse générale n'a pas été construite.

## Vérification de l'implémentation

- 66 048 comparaisons de la convention minimale avec hashlib, dont tous les
  entiers 0,…,65 535, puis 512 entiers de tailles variées.
- 338 comparaisons à longueur explicite, dont les frontières de blocs,
  le message vide, les zéros, les messages longs et les vecteurs de référence.
- 338 comparaisons du mode strictement arithmétique, séparées des deux lignes précédentes.
- Les sept vecteurs officiels de RFC 1321 sont reproduits.
- Six entrées invalides sont rejetées.

Ces catégories se recouvrent. Ce ne sont pas autant de cas indépendants,
ni une preuve de toutes les entrées possibles. La justification mathématique
est la correspondance des opérations avec la spécification.

## Interpolation exacte, sans arrondis

Première famille : f(x) pour 0≤x≤255. La longueur vaut toujours un octet :
les échecs ne sont pas dus à un changement de longueur des données.
Deuxième famille : f_4(x), tous les nombres stockés sur quatre octets.
Cette variante élimine aussi tout changement de longueur.

Pour les degrés 1,3,7,15,31,63, le programme apprend sur les premiers d+1 entiers.
Les tests portent sur 128,…,255 (un octet) ou 128,…,1151 (quatre octets).
Pour le degré 127, il apprend sur les 128 entrées paires de 0 à 254,
et teste les 128 impaires de 1 à 255 : les tests sont à l'intérieur de
l'intervalle de construction, pas seulement en extrapolation.

Toutes les opérations sont exactes : entiers et fractions rationnelles.
La totalité des 128 bits du résultat est comparée. Les ensembles de test
se recouvrent entre modèles : aucun nombre de tests indépendants n'est revendiqué.

| Convention | Degré effectif | Points de construction exacts | Tests distincts de la construction | Réponses exactes |
|---|---:|---:|---:|---:|
| minimal_one_byte | 1 | 2 | 128 | 0 |
| minimal_one_byte | 3 | 4 | 128 | 0 |
| minimal_one_byte | 7 | 8 | 128 | 0 |
| minimal_one_byte | 15 | 16 | 128 | 0 |
| minimal_one_byte | 31 | 32 | 128 | 0 |
| minimal_one_byte | 63 | 64 | 128 | 0 |
| minimal_one_byte | 127 | 128 | 128 | 0 |
| fixed_four_bytes | 1 | 2 | 1024 | 0 |
| fixed_four_bytes | 3 | 4 | 1024 | 0 |
| fixed_four_bytes | 7 | 8 | 1024 | 0 |
| fixed_four_bytes | 15 | 16 | 1024 | 0 |
| fixed_four_bytes | 31 | 32 | 1024 | 0 |
| fixed_four_bytes | 63 | 64 | 1024 | 0 |
| fixed_four_bytes | 127 | 128 | 128 | 0 |

La réduction modulo 2^128 a aussi été appliquée aux prévisions des six premiers
modèles de chaque famille; elle ne donne pas de correspondance supplémentaire.
Les prédictions et premiers contre-exemples sont conservés dans resultats.json.

Témoin positif : la fonction 7x^3−4x+11 est retrouvée depuis quatre points,
puis prédit exactement 1 024 autres valeurs. Ce témoin n'est pas MD5.

## Une fonction polynomiale complète sur un petit domaine

P_255(X)=sum c_k binom(X,k) reproduit exactement les 256 valeurs de f sur 0,…,255.
Le degré effectif est 255. Les coefficients sont calculés, sauvegardés et testés.
Les 256 réponses ont toutes été utilisées; ce n'est ni une réserve d'apprentissage,
ni une compression démontrée, ni un inverse. Aucune affirmation d'impossibilité
générale ne découle des tests partiels.

## Exemple : la droite sur les deux premiers nombres

    f(0) = 196354609347928108891364980146585313137
    f(1) = 113842407384990359002707962975597223745

La droite L(x)=f(0)+(f(1)−f(0))x donne :

    L(2) = 31330205422052609114050945804609134353
    f(2) = 210560868767879795243978844860269121727

La sortie unique par entrée définit une fonction, pas nécessairement une droite.
Ce contre-exemple concerne cette droite; il ne réfute pas toutes les expressions.

## Portée

Les anciens dossiers ne sont pas des données de ces nouvelles mesures.
Pas de prétention de nouveauté, de comité indépendant, de test de toutes les
méthodes mathématiques ou d'inversion générale. La recherche du sens inverse
reste distincte de la construction réussie du système numérique.

Sources primaires : RFC 1321 et NIST DLMF §3.3 (références dans FORMULE_COMPLETE.md).
