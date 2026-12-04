# R14 — Certificats algébriques pour des groupes de messages

**Mohammed Messaoudene · 3 novembre 2026 · dossier privé**

## Verdict

Des groupes conditionnels de **1 024 messages** sont maintenant exclus par des
identités polynomiales exactes dans les sept fonctions complètes. **Ce résultat
n'est pas une méthode efficace d'inversion générale.** Les groupes sont obtenus
en supposant **118 des 128 bits libres** d'un texte de 32 caractères. Le candidat
est plus lent que l'énumération native des mêmes groupes dans toutes les mesures
de confirmation. Aucune préimage n'est retrouvée dans le domaine complet de 2^128
textes. Les 14 préimages effectivement retrouvées concernent des domaines de
256 textes, explicitement distincts.

## 1. Reprise et changement de méthode

R13 conservait surtout des égalités/oppositions de bits et rejetait des groupes
de deux après 127 hypothèses. Le rapport, les dérivations et la décision R13 ont
été relus. Les sources de graphes et de réseaux sont réellement reprises depuis
l'archive fournie; les chiffres anciens ne sont pas présentés comme réexécutés.

La nouvelle phase A ajoute des relations XOR générales et une élimination creuse
limitée à 64 termes par ligne. Les contraintes de majorité des retenues restent
présentes. Les conséquences trop longues sont ignorées, jamais utilisées pour
supprimer des solutions. Les 28 essais (7 familles, racine ou deux bits restants,
2 méthodes) n'écartent aucun de ces groupes de quatre et ne fixent aucun bit
du message à la racine. Les faits internes supplémentaires ne sont pas comptés
comme des messages éliminés.

La boucle adopte ensuite une représentation plus riche: chaque bit intermédiaire
est un polynôme exact dans les k bits restant inconnus, dans l'algèbre booléenne
x_i^2=x_i. Cela conserve les produits de variables. Aucune approximation par
troncature de degré n'est utilisée.

## 2. Ce qui constitue une preuve d'exclusion

Chaque bit de sortie fournit Q_i(x)=P_i(x)+y_i=0. Le programme calcule, par
élimination sur GF(2), une identité de la forme:

    somme_i h_i(x) Q_i(x) = 1   modulo x_j^2+x_j.

Les multiplicateurs h_i sont ici des constantes ou des combinaisons de variables
simples. Si tous les Q_i étaient nuls, le membre gauche serait nul, contradiction.
L'identité exclut donc toutes les valeurs du groupe, sans supposer les bits restants.
Chaque reçu fournit les polynômes de sortie et la liste des termes du certificat.
Un vérificateur séparé recompose l'identité et vérifie qu'elle vaut exactement 1.

La phase B examine 28 groupes (k=2,4,6,8, sept fonctions). La multiplication de
certaines équations par une variable permet de conclure lorsque leur seule
combinaison linéaire ne suffit pas. Trois essais MD5 prolongent ensuite k à 9 et
10. Ce procédé est apparenté aux méthodes classiques de linéarisation étendue;
aucune nouveauté de l'algèbre booléenne, de Gauss ou de XL n'est revendiquée.

Le sous-solveur R10 de rotations translatées n'est PAS utilisé dans ces essais.
Les résultats ne lui sont pas attribués.

## 3. Confirmation après gel

Les sources candidates et les exécutables sont gelés AVANT la génération des
28 cibles de confirmation. Les sources des textes sont stockées séparément.
Le résolveur ne lit que la cible, la longueur, l'alphabet et les hypothèses du
groupe. Un garde d'accès refuse l'ouverture du dossier private_control. Cela
reste une séparation locale, pas un aveugle organisé par un tiers.

Deux cibles par famille concernent des textes de 32 caractères dans @..O:
128 bits libres au départ. Un groupe choisi indépendamment du texte source
suppose 118 bits et en laisse 10 inconnus. Les groupes sont donc presque
certainement faux; leur rejet ne mesure PAS une probabilité de retrouver le
message caché. Les 14 groupes sont effectivement faux et leur exclusion est
vérifiée. Les autres 2^118 groupes restent à traiter pour une recherche exhaustive
par cette partition.

Deux autres cibles par famille proviennent de textes de deux caractères dans
@..O, soit 256 possibilités. Tous les bits du message sont alors inconnus pour
le candidat. Les 14 entrées sont retrouvées puis rehashées. Il s'agit de véritables
petites instances du hash complet, MAIS le calcul manipule une représentation
polynomiale pouvant encoder les réponses de tout ce petit domaine. Aucun gain
général ou non exponentiel ne s'en déduit.

Chaque cas est exécuté trois fois, avec ordre candidat/référence mélangé. Ces
répétitions ne sont pas des cibles indépendantes.

## 4. Coût: le candidat n'est pas compétitif dans cette réalisation

Médianes des temps de noyau sur les deux groupes de confirmation par famille
(médiane des trois répétitions pour chaque cible):

| Fonction | Groupes certifiés | Taille de chaque groupe | Polynômes + élimination | Énumération native complète |
|---|---:|---:|---:|---:|
| md5 | 2 | 1 024 | 234.72 ms | 0.169 ms |
| sha1 | 2 | 1 024 | 242.51 ms | 0.097 ms |
| sha256 | 2 | 1 024 | 266.76 ms | 0.122 ms |
| sha512 | 2 | 1 024 | 319.65 ms | 0.235 ms |
| blake2s | 2 | 1 024 | 240.47 ms | 0.238 ms |
| blake2b | 2 | 1 024 | 250.51 ms | 0.311 ms |
| sha3_256 | 2 | 1 024 | 267.52 ms | 0.353 ms |

La référence C++ appelle OpenSSL pour TOUS les 1 024 messages du groupe, même
après une correspondance éventuelle. Elle ne reçoit aucune réponse cachée.
Son code énumère explicitement les entrées: ses performances ne sont pas
présentées comme une invention.

Le temps du candidat dans cette table inclut la simulation polynomiale C++ et
l'élimination Python, mais exclut la compilation du graphe, les lancements,
la génération de la petite table de produits et l'audit indépendant. Les coûts
totaux sont aussi enregistrés; ils sont supérieurs. Même cette mesure favorable
du noyau ne montre pas de gain. Le mélange C++/Python et une seule machine
interdisent d'en tirer une borne sur tout algorithme optimisé possible.

Le tableau ne mesure pas une accélération cryptanalytique: augmenter la taille
d'un groupe rejeté ne suffit pas, si son traitement coûte davantage. Les codes
complets partagent le même alphabet, longueur, digest et hypothèses.

## 5. Où se trouve le coût exponentiel

Pour k bits inconnus, chaque signal possède jusqu'à **2^k coefficients**. La
représentation est compacte par rapport à un développement textuel, pas par
rapport au nombre de bits inconnus. À k=10, on réserve jusqu'à 1 024 coefficients
par signal; à k=128, cette représentation serait inutilisable dans notre
implémentation. Le programme refuse explicitement k>10, au lieu de faire croire
qu'il traite le domaine général.

La multiplication utilise une identité de décomposition booléenne et une table
locale de produits de polynômes à trois variables. Cette table de 65 536 octets
ne contient aucun hash. Ce calcul algébrique partage du travail, mais sa taille
reste exponentielle. Il est étroitement relié à la simulation symbolique par
évaluation/interpolation; il ne constitue pas une façon démontrée d'éviter le
travail combinatoire global.

Pour n=128 et k=10, resterait jusqu'à 2^118 groupes avec cette stratégie. Comparer
1 024 à 2 et annoncer un gain de 512 serait donc incorrect.

## 6. Comptage et audits

- 28 exécutions exploratoires de propagation (7 familles x 2 conditions x 2 modes).
- 31 exécutions exploratoires polynomiales (28 initiales et 3 extensions).
- 28 cibles nouvelles de confirmation: 84 exécutions candidates et 84 références
  énumératives, trois répétitions chacune. Les 14 cibles de deux caractères sont
  résolues; les 14 groupes larges sont exclus, pas les domaines complets.
- 59 reçus polynomiaux distincts vérifiés; **22 092 évaluations hashlib** servent
  à reconstruire indépendamment tous leurs coefficients par Möbius. Ces calculs
  exhaustifs sont des AUDITS, pas des données fournies au candidat.
- 45 certificats de contradiction relus par identité exacte.
- 64 petits réseaux aléatoires vérifiés contre toutes leurs solutions pour la
  phase Gauss; 119 tests scalaires des standards, dont plusieurs blocs.
- Mutants détectés: certificat vide, terme nécessaire supprimé, expansion de
  128 bits refusée, tentative d'accès aux sources privées refusée.
- 14 reçus reconstruits depuis les sources dans un autre répertoire, sans copie
  des sources privées, identiques sur tous les champs déterministes retenus.

Les requêtes longues R13 ne sont pas rejouées. Les audits et relectures R14 sont
internes, sur le même hôte. Aucun comité externe, agent invisible ou solveur de
preuve indépendant n'est revendiqué.

## 7. Conclusion sans changement d'objectif

Le but demeure hash complet -> texte compatible, efficacement. R14 élargit
réellement les certificats conditionnels, mais démontre aussi le coût de cet
élargissement dans cette réalisation. **La condition finale n'est pas atteinte.**
L'absence de gain ici ne prouve pas l'impossibilité d'un autre mécanisme.

Il n'y a pas d'exécution continuant après cette livraison. Les sources, les
preuves et le protocole de reprise sont livrés sans nécessiter de relai manuel
entre outils pour comprendre ou reproduire cette campagne.
