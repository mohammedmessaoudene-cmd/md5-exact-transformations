# MD5 — R6 : factorisation exacte des interactions et essai sur le digest entier

**Mohammed Messaoudene — 1er novembre 2026 — recherche privée, non publiée**

## Verdict

Une factorisation exacte du quatrième registre mis à jour est construite sur les 65 536 textes de quatre caractères de l’alphabet `@ABCDEFGHIJKLMNO`. Elle contient dix produits de fonctions de deux groupes de caractères. Une variante à sept produits calcule la fonction logique précédant cette mise à jour. Les deux variantes reconstruisent l’état complet après quatre étapes, puis exécutent les soixante étapes restantes. Les digests finaux sont exacts sur tout le domaine.

**Ce n’est pas une nouvelle fonction globale simplifiée pour toutes les chaînes. Les chronométrages du hash complet n’établissent aucun gain.** Une nouvelle recherche directe de récurrence sur les digests entiers donne zéro prévision exacte parmi les 512 valeurs de confirmation. La nouveauté bibliographique de la factorisation locale n’est pas établie.

Ce dossier conserve les résultats positifs, les échecs, les contraintes non résolues et les sources exécutables. Aucune approbation scientifique externe, aucun comité autonome et aucune poursuite invisible ne sont revendiqués.

## 1. La chaîne entière demeure un nombre

Le codage antérieur est conservé. Pour les valeurs scalaires Unicode c0,…,c(n−1), avec B=2^21 :

    X = B^n + Σ c_j B^(n−1−j).

Le premier chiffre 1 préserve la longueur et les caractères nuls. Le hash porte sur les octets UTF-8 du texte décodé, non sur l’écriture décimale de X. Y est le nombre big-endian représenté par les seize octets du digest.

L’interface `src/fonction_complete.py` sépare explicitement deux modes. `candidate` accepte seulement quatre caractères @..O et utilise la nouvelle factorisation. `reference` calcule l’algorithme MD5 connu pour un texte quelconque. Il n’existe pas de retour silencieux à la référence qui ferait passer le candidat pour une découverte universelle.

Exemple exécuté :

    Texte : ABCD
    X : 19343412633306733565968452
    Y : 269878924467116814086909519674523200679
    MD5 : cb08ca4a7bb5f9683c19133a84872ca7

## 2. Changement d’hypothèse par rapport à R5

R5 avait établi une séparation additive après trois étapes, en regroupant les caractères 1–3 et 2–4. Une preuve excluait les simples partages additifs après quatre étapes. R6 ne répète donc pas une recherche de partage sans interaction.

Une exploration des états avant et après les rotations, jusqu’aux 64 étapes, a d’abord confirmé la nécessité d’interactions. Puis la recherche a porté sur le résidu laissé par la somme des deux contributions séparées. La factorisation a été faite en arithmétique rationnelle exacte, puis vérifiée sur des entiers et dans une implémentation compilée.

## 3. La formule exacte obtenue

Pour un texte `abcd`, les valeurs numériques des caractères moins 64 sont dans 0,…,15. On pose p=a+16c et q=b+16d. Chaque groupe a 256 valeurs possibles.

Pour g égal au registre B après quatre étapes, on obtient :

    g(p,q) = [ A(p) + B(q) + (1/24) Σ_{j=1}^{10} U_j(p)V_j(q) ] mod 2^32.

A, B, U_j et V_j sont fournis intégralement dans `results/interaction_factorization.json`. La division par 24 est une division entière exacte du numérateur : tous les 65 536 numérateurs sont divisibles par 24. Il ne s’agit pas d’une division flottante ou d’un inverse de 24 modulo 2^32.

La variante qui calcule la fonction logique F précédant la quatrième mise à jour a la même forme avec sept produits. Elle exécute ensuite la rotation et les additions de cette quatrième mise à jour.

Les anciens registres nécessaires ne sont pas oubliés. Après quatre mises à jour, l’état complet est (B1,B4,B3,B2). B1,B2,B3 sont reconstruits par les contributions séparées de R5; B4 vient de la factorisation. Le calcul se poursuit à l’étape 5, avec les soixante mises à jour restantes et l’addition finale MD5.

### Construction et vérification séparées

| Cible | Produits | Textes de construction | Autres textes vérifiés | Erreurs |
|---|---:|---:|---:|---:|
| F avant l’étape 4 | 7 | 4 032 | 61 504 | 0 |
| B après l’étape 4 | 10 | 5 511 | 60 025 | 0 |

Une seconde construction interroge uniquement les lignes, colonnes et points de base sélectionnés, sans charger la table exhaustive. Elle reproduit exactement les coefficients. Ensuite une référence scalaire vérifie toutes les entrées. Les pivots avaient été choisis pendant l’exploration du domaine complet : ces autres points ne sont donc pas qualifiés de réserve aveugle.

Le nombre de messages de construction comprend tous les points utiles aux tables des trois étapes précédentes. Le programme de construction exécute quatre mises à jour par message, soit 16 128 ou 22 044 mises à jour selon la variante, sans calculer de hash complet à ce stade. Les coûts de découverte et d’audit exhaustifs s’ajoutent à cette construction; ils ne sont pas cachés.

Les charges utiles des constantes tabulées, avec les tables antérieures, sont respectivement de 18 944 et 23 552 octets. Les tailles des fichiers JSON et des objets Python sont supérieures. Les variantes de base entière/Hermite/LLL sont conservées comme explorations : elles ne sont pas substituées aux facteurs de dénominateur 24 utilisés dans les programmes chronométrés.

## 4. Exactitude mathématique et limites du rang

Le résidu est relevé dans l’intervalle centré [-2^31,2^31−1]. Pour ce résidu précis, la factorisation à sept ou dix produits est vérifiée sur les entiers, et un mineur non nul prouve que son rang rationnel est exactement sept ou dix.

Pour B4, le mineur 10×10 a pour déterminant :

    26916866914644546426302092970676977664

Son reste modulo 65537 est 60353, non nul. Le mineur 7×7 de F4 a pour déterminant −420576045541321037910970202666827776, de reste 81. Les preuves et le calcul des facteurs figurent dans `DERIVATIONS_R6.md`.

À la cinquième étape, le rang mesuré modulo 65537 atteint 253. Il donne une borne inférieure du rang rationnel de ce résidu, pas une borne de coût de tout programme. Sur plusieurs étapes ultérieures, la valeur atteint 255, maximum possible pour la matrice ancrée.

Pour le digest entier, le résidu centré modulo 2^128 a exactement le rang rationnel 255 : le mineur 255×255 a pour déterminant 58778 modulo 65537, non nul; deux éliminations codées séparément concordent.

**Limite essentielle :** ces rangs ne prouvent pas la difficulté intrinsèque du hash. Un contre-contrôle très simple, center_256(pq mod 256), utilise une seule multiplication modulaire, mais sa matrice relevée présente un rang 135 modulo 65537. Le rang de la représentation et la complexité de la fonction ne sont pas interchangeables. Aucun théorème d’impossibilité générale n’est tiré du rang 255.

## 5. Essai direct sur les sorties entières, pas seulement sur les étapes

Une branche distincte cherche une récurrence linéaire à coefficients constants parmi les digests entiers. Elle utilise l’algorithme de Berlekamp–Massey, méthode connue de synthèse d’une récurrence pour une suite finie [S4].

Les textes sont `abc` suivi du caractère U+1000+i. Les nombres X canoniques sont consécutifs. Tous les messages contiennent six octets UTF-8 : aucun changement de longueur d’encodage ne sépare construction et confirmation. Les sorties Y sont les valeurs entières complètes de 128 bits, dans le corps de module 2^521−1, plus grand que toutes ces sorties.

| Valeurs de construction | Ordre de la récurrence trouvée | Prévisions exactes supplémentaires |
|---|---:|---:|
| 64 | 32 | 0 / 512 |
| 128 | 64 | 0 / 512 |
| 256 | 128 | 0 / 512 |
| 512 | 256 | 0 / 512 |
| 1 024 | 512 | 0 / 512 |
| 2 048 | 1 024 | 0 / 512 |

Les fenêtres sont imbriquées et partagent des textes : ce ne sont pas six essais indépendants. La fenêtre principale de confirmation suit les 2 048 valeurs de construction. Les prédictions à un pas reçoivent les vraies sorties précédentes, y compris celles de la fenêtre de confirmation : c’est un test plus favorable qu’une extrapolation récursive, pas une évaluation autonome de f(X).

Le témoin positif cubique est retrouvé avec une récurrence d’ordre quatre et prédit exactement 992 nouvelles valeurs sur 992. L’audit vérifie aussi la primalité du module par le test déterministe de Lucas–Lehmer, 519 itérations pour l’exposant premier 521, résidu final nul.

Aucun raccourci prédictif de cette famille n’est établi. Ce résultat ne réfute ni les récurrences non linéaires ni toutes les fonctions mathématiques.

## 6. La famille avec masque

La famille examinée est :

    t = ROL_r(x+C)+B
    h(x) = t+ROL_s((t AND M)+D) mod 2^32.

Sur 64 entrées structurées et pseudo-aléatoires du domaine déclaré, les requêtes suivantes ont été exécutées :

| Paramètres libres | Verdict du solveur |
|---|---|
| M,D; constantes de première étape et rotations réelles fixées | UNSAT |
| C,B,M,D; rotations fixées à 7 et 12 | UNSAT |
| C,B,M,D,r,s | UNKNOWN — limite de temps |

Une famille incapable de satisfaire ces 64 exemples ne peut représenter la cible sur tout le domaine. En revanche, le résultat UNKNOWN n’exclut rien. Les deux restrictions résolues sont incluses l’une dans l’autre, pas deux découvertes indépendantes.

Les deux exclusions et une identité élémentaire de masque ont été rejouées. Il s’agit des décisions de libz3 4.13.3, pas de certificats vérifiés par un second système de preuve. La représentation par vecteurs de bits modélise explicitement les mots de 32 bits [S3].

## 7. Vérification complète et coût réel

Les références et les candidats C reçoivent les mêmes entrées indexées, les mêmes constantes et le même domaine. GCC 14.2.0 et Clang 17.0.0 compilent les variantes avec les mêmes options. Toutes les sorties des noyaux complets sont comparées aux 65 536 digests de hashlib; toutes concordent. Les états à quatre étapes sont également vérifiés.

Deux séries de 25 répétitions appariées sont effectuées, à ordre mélangé, avec 131 072 messages par répétition. Le rapport ci-dessous est temps de référence / temps du candidat : une valeur supérieure à 1 indique un candidat plus rapide.

| Hash complet | Série 1 | Série 2 |
|---|---:|---:|
| GCC, sept produits | 0,9660 | 0,9666 |
| GCC, dix produits | 0,9557 | 0,9413 |
| Clang, sept produits | 0,9431 | 0,9626 |
| Clang, dix produits | 0,9482 | 0,9505 |

Toutes ces médianes sont défavorables au candidat. Les intervalles appariés sont conservés; un intervalle comprend 1. L’exactitude ne se transforme donc pas en gain établi.

Sur le noyau des quatre premières étapes seulement, la variante à dix produits sous Clang est plus rapide dans les deux séries, rapports 1,6478 et 1,6552. Ce résultat local ne s’étend pas au hash complet. Sous GCC, même ce préfixe est plus lent.

Ces mesures concernent un hôte, des caches chauds et un noyau scalaire. Conversion Unicode, sélection du mode et construction des tables sont exclues symétriquement. Elles ne prouvent pas un coût total réduit ni une supériorité sur les implémentations MD5 publiques les plus rapides. Les optimisations classiques des fonctions logiques sont connues [S2,S5].

## 8. Contre-examen et reproduction

L’audit réalise 1 024 contrôles scalaires du candidat et du digest complet, 540 contrôles du mode général et du codage Unicode, les frontières de remplissage, les caractères nuls et cinq rejets hors périmètre. Quatre erreurs introduites volontairement sont détectées : suppression de la correction, diviseur erroné, coefficient corrompu et mauvais regroupement des caractères. Les nombres de désaccords figurent dans `results/audit.json`.

Une réexécution dans un répertoire temporaire reconstruit quatre fichiers majeurs : facteurs, reconstruction par requêtes, rang du digest entier et récurrences. Tous les champs hors temps concordent. Les trois premiers fichiers sont identiques octet pour octet. Les temps du quatrième varient normalement. Les recherches avec limite de temps ne sont pas qualifiées de reproduites. Les chronométrages disposent de leurs deux séries distinctes.

Les incidents de développement, corrigés avant acceptation des résultats, sont conservés dans `results/development_incidents.json`. La provenance des trois sources reprises de R5 et le contrôle du manifeste initial sont dans `PROVENANCE.json`.

## Conclusion

R6 fournit une factorisation locale exacte avec interactions, vérifie sa poursuite jusqu’au digest final et mesure son coût réel. Elle ajoute une recherche globale de récurrence, une borne limitée de rang et deux exclusions de sous-familles avec masque.

**La condition finale — une fonction autonome générale, exacte et réellement moins coûteuse — n’est pas remplie.** Les résultats ne démontrent pas son impossibilité. Le protocole conserve les hypothèses restantes sans promettre de calcul après cette livraison.

Sources, commandes, données et démonstrations sont joints. Aucun envoi public ni contact externe n’a été effectué.
