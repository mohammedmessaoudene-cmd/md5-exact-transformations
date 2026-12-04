# R32 — Coordonnées non linéaires, résultat exact

## Domaine

On étudie le MD5 standard à 64 étapes de quatre octets exactement : le message est `x.to_bytes(4, 'little')`, avec 0 ≤ x < 2^32. Les autres mots du bloc après padding sont M1 = 128, M14 = 32, et zéro ailleurs. Ce n'est pas la chaîne décimale représentant x. Aucun résultat ci-dessous ne suppose que tout message arbitraire ait cette forme.

## 1. Bijection algébrique Q1

Toutes les opérations sur les mots sont modulo 2^32. L'état initial est

    A0 = 0x67452301 ; B0 = 0xefcdab89
    C0 = 0x98badcfe ; D0 = 0x10325476.

La première fonction booléenne F(B0,C0,D0) vaut C0. On a A0 + C0 = 0xffffffff et K1 = 0xd76aa478. Donc

    Q1(x) = B0 + ROL7(x + 0xd76aa477).

L'inverse exact est

    D(z) = ROR7(z − B0) − 0xd76aa477.

L'addition d'une constante et une rotation sont chacune une bijection sur les mots de 32 bits. Leur composition est bijective. Par substitution, D(Q1(x)) = x et Q1(D(z)) = z pour chaque mot, sans approximation ni hypothèse statistique. L'audit numérique est un contrôle d'implémentation de cette preuve, pas son remplacement.

Cette coordonnée supprime la première étape du préfixe, car Q1 = z est immédiatement connu. Elle conserve exactement 32 bits inconnus. Il faut encore calculer D(z), puis réinjecter le même mot x aux étapes 20, 42 et 49. Supprimer une étape ne prouve donc pas une accélération nette ; aucun gain de temps d'inversion n'est revendiqué ici.

Attention aux sous-domaines : si l'on impose x < 2^16, la contrainte correcte devient D(z) < 2^16. Imposer z < 2^16 changerait le problème.

## 2. Équation scalaire zéro exactement équivalente

Pour un digest cible Y, le suffixe connu détermine les valeurs Q46, Q47, Q48 et Q49. En remontant les étapes 49, 48 et 47, on obtient les valeurs nécessaires B45(Y,x), B44(Y,x) et B43(Y,x). La référence R30 implémente ces expressions sans recherche.

Posons B46(Y,x) = Q46(Y). L'équation scalaire réalisée dans `exact_equation.py` est

    E_Y(z) = Σ pour i = 43..46 de
             2^(32(i−43)) × [Q_i(D(z)) XOR B_i(Y,D(z))].

Chaque terme entre crochets est compris entre 0 et 2^32−1 ; les quatre champs ne se chevauchent pas. Ainsi E_Y(z) = 0 équivaut à l'annulation des quatre différences. Les quatre mots déterminent entièrement l'état à l'étape 46. Pour le message fixé par D(z), chaque étape MD5 ultérieure est inversible comme transformation de l'état complet : la rotation et l'addition se retirent exactement, tandis que les trois autres mots sont simplement décalés. L'égalité de l'état à cette frontière équivaut donc à l'égalité du digest final, après le feed-forward public.

Il en résulte l'équivalence pour tous les mots z :

    E_Y(z) = 0  si et seulement si  MD5(D(z).to_bytes(4,'little')) = Y.

L'existence de cette équation est acquise. Le changement de variable ne fournit pas à lui seul un algorithme rapide pour ses racines. En particulier, remplacer les quatre composantes par seulement Q43 XOR B43 est un filtre nécessaire de 32 bits, et cesse d'être une équivalence au MD5 complet.

## 3. Expérience non couverte par les coordonnées de bits de R31

Quatre bijections ont été testées : Q1, translation par 0xd76aa477, rotation de cette somme, et z = ROL11(0x9e3779b1 × x + 0x31415927). Le multiplicateur est impair, donc inversible modulo 2^32. Deux nouveaux digests ont été produits après fixation du protocole. Leurs sources sont gardées séparément et ne servent pas à la construction des certificats.

On a examiné, dans chaque nouvelle coordonnée, les identités de séparation du résidu R_X = Q43 XOR B43 et du résidu R_A = Q43 − B43 modulo 2^32. Pour chacune des 31 arêtes de l'étoile de bits (0,j), quatre points forment un rectangle. Leurs différences croisées XOR ont rang 32 ; au moins une différence croisée additive est impaire.

Preuve de portée : toute bipartition non triviale des 32 bits sépare le bit 0 d'au moins un bit j. Si une projection XOR-linéaire non nulle de R_X était une somme XOR de deux fonctions des blocs séparés, sa différence croisée sur cette arête serait nulle pour tous les rectangles. Un rang 32 l'exclut. Si un multiple non nul aR_A était une somme de fonctions des blocs séparés modulo 2^32, toutes les différences croisées multipliées par a seraient nulles. Une différence impaire étant une unité modulo 2^32, cela imposerait a = 0, contradiction.

Résultat : 8 cas, 248 arêtes, 7 936 lignes de certificat, soit 32 vecteurs indépendants par arête. Les huit cas excluent ces identités de séparation sur toutes les bipartitions dans les coordonnées testées. Une seconde implémentation a recalculé les 31 744 points, les résidus par inversion littérale des étapes, les rangs et les digests avec hashlib. Le certificat indépendant est PASS.

Ce résultat ne concerne que les valeurs des résidus désignés. Il n'exclut ni une autre représentation de leurs zéros, ni des coordonnées non linéaires arbitraires, ni un algorithme d'inversion efficace sans séparation de cette forme. Il ne constitue pas une preuve de difficulté générale.

## 4. Q2 et Q3 ne sont pas des coordonnées bijectives à elles seules

Un mot interne ultérieur ne peut pas être supposé bijectif parce que Q1 l'est. Des recherches exactes très courtes ont produit les contre-exemples suivants :

La revue historique effectuée ensuite retrouve déjà en R4 (§7) une preuve de non-injectivité de Q2, avec les messages `qE^8` et `Og<Z`, donnant le même mot B2 = 29772783. Le témoin Q2 ci-dessous est donc une nouvelle vérification d'un fait déjà présent dans ce dossier, pas une nouvelle découverte. La présente comparaison ajoute un témoin Q3, sans revendication d'antériorité scientifique.

| Mot | x | x' distinct | Valeur interne commune |
| --- | ---: | ---: | ---: |
| Q2 | 781549171 | 1927389889 | 1886621722 |
| Q3 | 3140888488 | 1220225171 | 1932280479 |

Les paires sont recalculées dans une implémentation indépendante. Leurs MD5 complets sont différents : ce sont des collisions d'un mot interne, pas des collisions MD5. Une coordonnée Q2 ou Q3 seule perd donc de l'information ; un indice de branche ou d'autres données seraient nécessaires pour retrouver x sans ambiguïté. Une recherche Q4 limitée à trois secondes a renvoyé UNKNOWN. Aucune conclusion sur Q4 n'en découle, et aucune prolongation n'a été lancée.

## 5. Ce qui reste réellement ouvert

1. Des coordonnées non linéaires autres que ces quatre familles, accompagnées d'un inverse exact peu coûteux et d'une réduction prouvée du coût de résolution. Une simple bijection ne réduit pas le nombre de candidats.
2. Une équation ayant le même ensemble de zéros que le MD5 complet et une structure exploitable absente des valeurs du résidu R43. Les certificats de séparation ne statuent pas sur cette possibilité.
3. Une représentation avec états auxiliaires dont le coût total reste faible : par exemple un automate de retenues ou une élimination de variables avec frontière mesurée. Le nombre d'états, les contraintes restantes et les reconstructions doivent être comptés ; une nouvelle notation ne vaut pas une réduction.
4. Des coordonnées dépendant de la cible. Elles doivent pouvoir être construites à partir du digest seul, sans préimage ni états cachés, et leur coût de construction doit entrer dans le bilan.

Une nouvelle campagne de rangs sur des décalages similaires aurait peu d'intérêt. La prochaine expérience doit mesurer un mécanisme de résolution différent, par exemple une taille de frontière d'élimination qui reste bornée, ou une réduction des branches certifiée sur une équation équivalente. Ce travail n'a trouvé ni inverse général praticable ni accélération nouvelle d'inversion.

## Reproduction

    python3 md5_r32/coordinates/nonlinear_coordinates.py
    python3 md5_r32/coordinates/verify_certificates.py
    python3 md5_r32/coordinates/exact_equation.py

La première commande crée deux nouvelles cibles, donc remplace les certificats par une nouvelle instance. Pour reproduire uniquement les témoins livrés, exécuter les deux dernières commandes. `SUMMARY.json`, `INDEPENDENT_AUDIT.json`, `EQUATION_AUDIT.json` et `INTERNAL_NONBIJECTIONS.json` donnent les contrôles séparés.
