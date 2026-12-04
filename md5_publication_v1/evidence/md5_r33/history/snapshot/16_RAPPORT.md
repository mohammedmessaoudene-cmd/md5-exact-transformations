# R18 — Chercher des relations inversantes non linéaires

**Mohammed Messaoudene — 4 novembre 2026 — recherche privée**

## Verdict

Une boucle adaptative a été exécutée après lecture de R17. Elle recherche des
relations entre les bits du nombre représentant l'entrée et ceux du digest
entier. Le but reste le sens **hash → entrée compatible**, pas l'accélération
du calcul direct.

Le dispositif apprend effectivement un inverse pour une famille témoin non
linéaire de 128 bits, cachée par deux mélanges linéaires : **512 nouvelles sorties
sur 512 sont inversées**, à partir des coefficients appris seulement. Une preuve
d'espace de relations justifie ce résultat sur toute la famille non nulle.

**Il ne produit aucune nouvelle préimage de MD5 ou de SHA-256.** Dans les huit
configurations de hashes testées, les matrices ont toutes le rang plein : aucune
relation non nulle ne subsiste dans leurs supports annoncés. Ce sont des
certificats d'exclusion de familles, pas une démonstration d'impossibilité générale.
La condition de réussite finale demeure **non satisfaite**.

## 1. Changement réel par rapport à R17

R17 avait examiné des changements affines visant une résolution bit par bit.
La campagne présente cherche des identités mixtes entrée-sortie :

    c + Σ a_i x_i + Σ b_j y_j + Σ C_ij x_i*y_j = 0, sur GF(2).

Une fois la sortie y connue, cette équation devient linéaire dans les bits x.
Un ensemble suffisant de telles relations pourrait donc permettre de retrouver
l'entrée, même lorsque la fonction directe est de degré élevé.

La méthode ne suppose pas que toutes les fonctions possèdent ces identités.
Elle cherche leur espace exact à partir de couples observés. Elle est apparentée
aux méthodes classiques de relations bilinéaires et de cryptanalyse algébrique;
aucune priorité scientifique n'est revendiquée. Les travaux primaires consultés
sont référencés dans SOURCES.md, pas présentés comme un comité personnellement
consulté.

## 2. Le texte entier reste correctement représenté

Le codage Unicode est conservé : E(m)=B^L+Σ c_j B^(L-1-j), B=2^21, avec un
marqueur initial 1. Il couvre les valeurs scalaires Unicode, préserve les zéros
et n'introduit aucune normalisation.

Les expériences sur hashes utilisent le sous-domaine de 32 caractères @..O,
soit **128 bits d'entrée réellement libres**. L'index x et E(m) sont en bijection
sur ce domaine. Les calculs portent sur les octets UTF-8 du texte, jamais sur
les chiffres décimaux de x. Les sorties sont les 128 bits de MD5 ou les 256 bits
de SHA-256; aucune étape ou partie du digest n'est supprimée.

## 3. Le témoin que le programme a réellement appris à inverser

Le générateur construit F(x)=L((U(x))^(-1)) XOR b dans GF(2^128), pour x non nul.
Les matrices U,L et la constante b ne sont pas transmises à la routine qui apprend
les relations ni à la routine qui résout les nouvelles cibles.

| Mesure | Résultat |
|---|---:|
| Couples de calibration | 16 737 |
| Coefficients possibles dans le support | 16 641 |
| Relations indépendantes apprises | 384 |
| Sorties réservées hors calibration | 512 |
| Préimages correctes et vérifiées | 512 |
| Cible hors domaine explicitement rejetée | Oui |

Le domaine possède 2^128−1 entrées et n'a pas été énuméré. La calibration n'est
pas gratuite : les évaluations, la matrice et l'élimination sont enregistrées.
L'inversion utilise le hash témoin y et les coefficients appris, sans appeler
l'oracle direct pendant sa résolution; le contrôle direct intervient ensuite.

### Pourquoi ce n'est pas seulement 512 bons exemples

L'audit charge les paramètres du générateur après la récupération, puis écrit
indépendamment les relations uv=1, u²v=u et uv²=v, avec u=U(x) et
v=L^-1(y XOR b). Les 384 équations obtenues engendrent exactement l'espace appris.
Leurs identités valent dans tout le domaine non nul. Comme uv=1 détermine u de
façon unique lorsque v est non nul, le système appris détermine bien x.

**Ce témoin est construit, n'est pas un hash standard et n'établit aucune attaque
MD5.** La fonction inverse de corps fini et ses relations ont des antériorités.
Les paramètres sont publiés pour l'audit, sans revendiquer un aveugle organisé
par une équipe extérieure.

## 4. Résultats exacts sur les hashes

| Fonction et coordonnées | Support de relations | Coefficients | Rang | Noyau |
|---|---|---:|---:|---:|
| MD5, index et digest d'origine | Bilinéaire x-y | 16 641 | 16 641 | 0 |
| MD5, mêmes coordonnées | Précédent + tous les y_j y_k | 24 769 | 24 769 | 0 |
| MD5, mêmes coordonnées | Tous les termes de degré total ≤2 | 32 897 | 32 897 | 0 |
| SHA-256, mêmes coordonnées | Bilinéaire x-y | 33 153 | 33 153 | 0 |
| MD5, inverse de corps fini appliqué au digest | Bilinéaire dans les nouvelles coordonnées | 16 641 | 16 641 | 0 |
| MD5, T(x),T(y), T(z)=z+2z² | Idem | 16 641 | 16 641 | 0 |
| MD5, cisaillement quadratique du digest | Idem | 16 641 | 16 641 | 0 |
| SHA-256, T_128(x),T_256(y) | Idem | 33 153 | 33 153 | 0 |

Les trois recodages sont explicites, réversibles et calculables sans connaître
une préimage. Le cisaillement conserve la moitié haute et modifie la moitié
basse par XOR avec un produit logique de la moitié haute. L'inverse de corps
fini fixe zéro par convention. Les preuves d'inversibilité sont dans DERIVATIONS.md.

Le dossier contient **32 993 couples MD5 distincts** et **33 249 couples SHA-256
distincts**, soit 66 242 évaluations de calibration des hashes. Les supports et
recodages réutilisent ces couples : huit lignes du tableau ne sont pas huit
échantillons indépendants ni huit campagnes de recherche exhaustive.

### Portée du certificat MD5 le plus large

Sur ce domaine, **aucun polynôme booléen non nul de degré total au plus deux,
sur les seuls 128 bits d'entrée libres et les 128 bits du digest, ne s'annule
pour toutes les entrées**. Les monômes sont réduits par x_i²=x_i et y_j²=y_j.

C'est plus précis qu'un ajustement qui n'a pas convergé : une matrice de rang
plein force tous les coefficients à zéro. Les couples et les indices d'un
sous-ensemble indépendant sont livrés pour rejouer ce constat.

Ce résultat n'exclut ni un degré supérieur, ni des variables intermédiaires,
ni des opérations à parties entières, ni d'autres coordonnées non linéaires,
ni une autre famille d'équations. Il ne prouve pas l'absence d'inverse efficace.

### Pas de fausse comptabilité des inversions

Aucun modèle inverse de ces familles n'ayant été appris pour les hashes,
**aucun candidat de préimage MD5/SHA-256 n'a été produit par elles**. Le tableau
n'est pas présenté comme 66 242 tentatives d'inversion, ni comme 512 inversions
de MD5 : les 512 résultats concernent uniquement le témoin non linéaire.

## 5. La boucle effectivement exécutée

1. Relire R17 et garder les limites de sa conclusion affine.
2. Définir une relation dont la fixation du digest rend l'inconnue soluble.
3. Tester les opérations exactes et le calcul de noyau sur 40 petits cas, avec
   deux moteurs de rang : 80 comparaisons concordantes.
4. Apprendre le témoin, extraire 384 relations, retrouver 512 préimages nouvelles
   et prouver la validité de l'espace appris.
5. Exécuter le transfert MD5 et SHA-256 : noyaux nuls.
6. Agrandir réellement le support MD5, d'abord en sortie puis en entrée-sortie.
   Les deux supports agrandis restent de rang plein.
7. Changer les coordonnées par trois recodages non linéaires publics, et tester
   également le recodage triangulaire sur SHA-256 : noyaux nuls.
8. Auditer les rangs, les preuves, les opérations de corps, les cibles et les
   limites; reconstruire les principaux certificats dans un autre répertoire.

Le script run_campaign.py organise ces passages et leurs décisions. Son mode
--resume a été exécuté pour vérifier la reprise des reçus et les audits. Une
reprise de reçus est identifiée comme telle, pas comptée comme nouvelle recherche.

## 6. Audit, reproduction et incidents

Tous les 66 242 couples de hashes sont décodés et rehashés. Une référence MD5
scalaire distincte contrôle 256 couples de calibration ainsi que 151 cas Unicode,
zéros et frontières de remplissage. L'irréductibilité du corps est vérifiée
par le critère de Rabin et 64 inverses par une exponentiation séparée.

Les 384 relations du témoin sont réévaluées sur 128 couples d'apprentissage et
512 couples réservés, soit 245 760 égalités. Une constante de relation altérée
est détectée. Un faux ajustement sur un seul point échoue sur le suivant.

Un second algorithme de rang, à pivots descendants plutôt que par blocs,
confirme les supports maximaux et les recodages. Pour MD5, le rang plein du
support quadratique entraîne celui de ses sous-supports inclus.

Dans un répertoire distinct, des certificats constitués uniquement des **32 897
lignes MD5 sélectionnées** et des **33 153 lignes SHA-256 sélectionnées** sont
reconstruits depuis les messages, et leur indépendance confirmée. Le témoin est
regénéré, ses coefficients sont identiques octet pour octet et les 512 mêmes
préimages sont rejouées. Ces replays ne sont pas de nouvelles cibles.

Des lots cumulés ont atteint un plafond externe et une tentative d'exécution
interactive n'était pas prise en charge. Les phases terminées sont conservées;
les calculs manquants ont été achevés séparément. Aucun rang interrompu n'a été
présenté comme un résultat. Le reçu final et les incidents sont conservés.

L'audit utilise le même environnement. Trois processus C++ ont effectué en
parallèle certains contrôles de rang; ce ne sont pas des agents scientifiques
indépendants. Aucun contact extérieur, service payant ni téléchargement de
modèle n'a eu lieu. Les chronométrages ne démontrent aucun avantage d'attaque.

## Conclusion

La méthode transforme réellement certains couples entrée-sortie en un système
inverse calculable : le témoin le démontre. **Elle ne trouve pas cette structure
sur MD5 ou SHA-256 dans les familles examinées.** Le résultat est une construction
conditionnelle et des exclusions mathématiques ciblées, pas une avancée mesurée
vers une inversion générale ni une impossibilité de celle-ci.

Le critère final reste inchangé et non atteint. Les autres cinq familles de hash
ne sont pas réévaluées dans R18; aucun bénéfice inter-hash n'est revendiqué.
