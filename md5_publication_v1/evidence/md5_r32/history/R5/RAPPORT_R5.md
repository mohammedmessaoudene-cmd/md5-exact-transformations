# MD5 — Campagne R5 : fonctions locales, interactions et certificat global de famille

**Mohammed Messaoudene — 1er novembre 2026 — recherche privée**

## Résultat principal

La campagne a réellement avancé de deux à **trois étapes exactement représentées
par deux fonctions de morceaux du texte**. Le regroupement décisif n'est pas
caractères 1–2 / 3–4, mais **1–3 / 2–4**. L'état complet, et pas seulement un bit,
est reconstruit sur les 65536 textes de quatre caractères de l'alphabet @..O.
Le calcul des 61 étapes restantes produit les digests attendus.

Une deuxième avancée ferme par une preuve une famille de formules laissée
indécise en R4 : une composition précise à deux rotations partagées ne peut
produire que 16 différences pour un incrément fixe. La cible en produit 144.
Dix-sept témoins suffisent pour réfuter toutes les constantes et rotations de
cette famille.

**La fonction globale simplifiée de MD5 n'est pas établie.** Le petit gain initial
mesuré sous GCC ne se confirme pas au second chronométrage. La formule locale
ne remplace pas les 64 étapes pour toutes les chaînes. Aucune réussite finale
n'est donc déclarée.

## 1. La chaîne entière reste un nombre

Le codage de R4 est conservé : chaque valeur scalaire Unicode devient un chiffre
en base B=2^21, précédé du chiffre 1. Ainsi X=B^n+Σc_jB^(n−1−j). Le décodage
conserve longueur, caractères nuls, accents, arabe, chinois et emoji. MD5 porte
sur les octets UTF-8 du texte, non sur l'écriture décimale de X. Le résultat Y
est l'entier de 128 bits représenté par le digest [S1].

Le programme `src/fonction_complete.py` expose effectivement f(X). Il possède
le nouveau chemin local pour @..O^4, et un chemin de référence pour les autres
textes. Ce second chemin ne doit pas être présenté comme une simplification
universelle nouvellement découverte.

Exemple exécuté :

    Texte : ABCD
    X : 19343412633306733565968452
    Y : 269878924467116814086909519674523200679
    MD5 : cb08ca4a7bb5f9683c19133a84872ca7

Commande : `python src/fonction_complete.py --text ABCD`.

## 2. Une boucle de recherche a réellement changé d'hypothèse

R5 commence par le fichier NEXT_PROMPT_R5 de R4, puis consigne ses hypothèses
avant les nouvelles expériences. Les étapes effectives sont :

| Boucle | Hypothèse / calcul | Conséquence |
|---|---|---|
| 1 | Interactions entre 1,2,3,4 caractères | B3 ne mélange que les couples 1–3 et 2–4. |
| 2 | Deux tables selon ces couples | État complet après trois étapes exact sur 65536 entrées. |
| 3 | Prolongation à quatre étapes | Des interactions réunissant les seize bits sont nécessaires dans la forme additive étudiée. |
| 4 | Recherche de constantes à rotations fixées | 217 cas de la passe partielle restent indécis ; ne pas confondre délai et réfutation. |
| 5 | Remplacement de cette recherche par un invariant | Borne de 16 différences ; 17 témoins excluent la famille entière shared. |
| 6 | Variante avec masque | Deux nouvelles requêtes restent UNKNOWN. |
| 7 | Coût et contre-examen | Exactitude confirmée ; avantage global non confirmé. |

Ce sont des travaux exécutés, pas des échanges simulés entre experts externes.
Les vérifications séparées restent celles du même assistant et du même environnement.

## 3. La nouvelle formule exacte

Notons S3(a,b,c,d) l'état de quatre mots après trois mises à jour MD5 pour le
texte abcd. Chaque lettre appartient à l'alphabet @ABCDEFGHIJKLMNO. Alors :

    S3(a,b,c,d) = S3(a,@,c,@) + S3(@,b,@,d) − S3(@,@,@,@).

L'addition et la soustraction sont réalisées séparément sur les quatre mots,
modulo 2^32. Après trois étapes, l'état est (B0,B3,B2,B1), donc un mot est
constant et seuls trois mots par entrée doivent être stockés.

Deux tables de 256 entrées suffisent. La construction nécessite 511 textes
distincts : le texte de base est partagé. Une construction indépendante utilise
1533 mises à jour de référence (trois par texte), sans calculer de digest complet.
La charge utile des tables est **6144 octets**, hors conteneur NPZ et objets Python.

Vérifications exécutées :

- 65536 états complets corrects, par calcul vectoriel puis référence scalaire ;
- 65536 digests complets corrects après continuation des 61 étapes restantes ;
- égalité de toutes les sorties des cinq noyaux C, pour GCC et Clang ;
- recherche symbolique de contre-exemple : UNSAT, puis même résultat au rejeu.

Le modèle a été choisi après exploration du domaine. Les 65025 entrées hors
construction sont une validation exhaustive, **pas une réserve aveugle**. Le
résultat formalise une propriété locale ; son antériorité n'est pas établie
par une recherche bibliographique exhaustive.

La séparation fonctionne aussi après reconstruction de tables pour l'alphabet
0x60..0x6f, mais échoue pour 0x30..0x3f. L'extension à cinq caractères échoue
sur 3004 des 8192 textes de confirmation. Des contre-exemples existent également
sur quatre octets arbitraires. Toutes ces limites sont conservées dans
`results/three_step.json`.

## 4. De vrais petits polynômes, avec leur portée exacte

La représentation multilinéaire arithmétique sur les seize bits libres donne :

| Registre visé | Nombre de termes non nuls | Degré maximal |
|---|---:|---:|
| B après une étape | 17 | 1 |
| B après deux étapes | 25 | 4 |
| B après trois étapes | 230 | 8 |
| B après quatre étapes | 18463 | 16 |

Les trois premiers polynômes sont fournis intégralement dans
`results/sparse_polynomials.json`. Une évaluation différente du calcul des
coefficients vérifie 1024 valeurs pour chacun. La transformée inverse vérifie
également l'ensemble du domaine dans l'analyse des interactions.

La fonction de deuxième étape n'est donc pas seulement une table : elle a ici
une représentation exacte avec 25 coefficients. Mais son évaluation directe
n'est pas démontrée moins coûteuse que les opérations de mots de MD5. Ces
polynômes ne donnent pas la sortie finale sur des textes arbitraires.

## 5. Pourquoi un autre simple partage ne résout pas la quatrième étape

La décomposition ancrée sépare les contributions d'un, deux, trois ou quatre
caractères. Pour B4, même en ajoutant toutes les interactions entre trois
caractères, 15454 des 50625 combinaisons non utilisées dans cette construction
restent fausses. Pour le digest entier, les 50625 valeurs hors construction
sont toutes fausses avec cette forme d'ordre au plus trois.

Une preuve plus générale examine les seize bits indépendants. On relie les
bits qui apparaissent ensemble dans un terme polynomial non nul. Après trois
étapes, ce graphe possède deux composantes : caractères 1–3 et 2–4. Après quatre
étapes, il est connecté.

Cela exclut **tout découpage additif en deux groupes disjoints des seize bits**,
non seulement les trois regroupements naturels de caractères. Des coefficients
témoins forment un arbre couvrant ; ils sont recalculés séparément de la
transformée qui a découvert le graphe.

Cette preuve ne dit PAS qu'une formule courte avec interactions est impossible.
Elle indique qu'un candidat doit calculer ces interactions, et ne peut simplement
les supprimer par un autre partage des mêmes bits.

## 6. Une famille entière sort de l'incertitude

La famille examinée est :

    t = rotation_r(x+C)+B
    h(x) = A+t+rotation_s(t+D) modulo 2^32.

Toutes les constantes A,B,C,D et les rotations r,s sont libres. Pour un incrément
fixe δ, une rotation ne peut produire que quatre différences de sortie au plus.
La famille ci-dessus ne peut donc en produire que seize au plus.

Pour B2 réel, δ=0x01010101 augmente chaque caractère de un. Les 50625 paires
valides dans @..O^4 donnent **144 différences distinctes**. Dix-sept paires
concrètes suffisent pour contredire la borne de seize. Les textes, entrées et
sorties de ces témoins sont fournis.

La preuve algébrique figure dans DERIVATIONS_R5.md. Une vérification exhaustive
sur 8 bits contrôle 2048 couples (rotation,δ), et une vérification symbolique
sur 32 bits variables confirme l'identité de différences ; elle a été rejouée.

Ainsi le modèle shared à rotations libres laissé UNKNOWN en R4 est désormais
**exclu par un certificat mathématique**, pas par une limite de temps.

La famille avec masque `t+rotation_s((t AND M)+D)` n'est pas couverte par cette
preuve. Les nouvelles synthèses à 16 et 64 exemples ont utilisé des budgets
solveur de 10 et 15 secondes et restent UNKNOWN. Aucun résultat négatif général
n'est déduit de ces délais. La synthèse guidée par contre-exemples est une méthode
connue ; le programme ici est spécifique, pas une exécution de Brahma [S3].

## 7. Coût réel : le second chronométrage corrige la première impression

Les références C et les candidats utilisent la même longueur, le même alphabet,
les mêmes constantes et le même format d'entrée. Les premiers calculs connus
sont simplifiables depuis longtemps ; ils ne sont pas traités comme une invention
nouvelle [S2]. Chaque série comporte 41 répétitions appariées, à ordre mélangé,
de 262144 messages par répétition. Les sommes de contrôle sont comparées.

Le rapport temps-référence / temps-candidat est supérieur à 1 quand le candidat
est plus rapide :

| Noyau complet, trois étapes remplacées | Série initiale | Deuxième série |
|---|---:|---:|
| GCC | 1,0266 | 0,9782 |
| Clang | 1,0143 | 1,0236 |

L'intervalle bootstrap initial GCC exclut 1, mais ce signal ne se confirme pas
à la deuxième mesure. Les intervalles du noyau complet Clang englobent 1 dans
les deux séries. Les timings bruts et intervalles sont conservés dans les deux
fichiers benchmark.

Le noyau isolé des trois premières étapes bénéficie d'un gain sous Clang dans
ces deux mesures. Cela ne suffit pas : la cible est le hash complet, et les
61 étapes restantes dominent encore le calcul.

Les mesures sont faites sur le même hôte, cache chaud. Elles excluent de façon
symétrique le décodage du texte, et n'incluent pas la construction des tables
ni le dispatch de l'interface générale. Aucun gain total de la fonction générale
n'est donc revendiqué. Une variante arithmétique exacte de F a également été
compilée et comparée, sans gain stable établi.

## 8. Contre-examen et reproduction

Une construction indépendante des tables à partir de 511 entrées concorde
avec celles extraites de la campagne vectorielle. Une référence scalaire
recalcule les 65536 états. L'interface texte/entier est comparée à hashlib
sur 1308 textes comprenant les frontières de blocs, des caractères nuls et
des textes multilingues.

Quatre mutations ont été effectivement évaluées et détectées : mauvais partage,
oubli de la soustraction du point de base, échange de B1/B2, et corruption d'une
valeur de table. Leur nombre d'erreurs est sauvegardé, sans les présenter comme
quatre attaques cryptographiques.

Une nouvelle exécution de cinq programmes dans un répertoire temporaire produit
six fichiers de résultats dont tous les champs déterministes concordent.
Trois requêtes formelles décisives ont aussi été relues et rejouées. Les recherches
avec timeout et le scan partiel de rotations ne sont pas prétendus rejoués dans
cette reproduction numérique. Le benchmark a sa seconde exécution distincte.

Ce travail ne constitue pas une revue externe. Les réponses UNSAT sont des
verdicts de libz3, pas des certificats contrôlés par un autre outil. Les preuves
algébriques, témoins et programmes sont fournis pour permettre la vérification.

## 9. Décision et suite adaptée

**EXACT_LOCAL_THREE_STEP_CONSTRUCTION.**
**SHARED_ROTATION_FAMILY_EXCLUDED.**
**GLOBAL_SIMPLIFIED_FUNCTION_NOT_ESTABLISHED.**

La mission n'est ni déclarée impossible ni déclarée résolue. La recherche
n'a pas exploré toutes les fonctions possibles, toutes les mathématiques ou
toutes les architectures. Elle a fait progresser deux questions précises et
réfuté des extensions concrètes.

Le mandat R6 cible les interactions de retenues de la quatrième étape et la
synthèse avec masque restée indécise. Il interdit de refaire les mêmes partages
additifs ou de relancer la famille shared déjà exclue. Il demande un coût total
équitable, et non une formule seulement plus impressionnante à écrire.

Les sources publiques consultées sont détaillées dans SOURCES.md. Le protocole,
les expériences réelles et leurs décisions sont distingués dans LOOP_LEDGER.json.
