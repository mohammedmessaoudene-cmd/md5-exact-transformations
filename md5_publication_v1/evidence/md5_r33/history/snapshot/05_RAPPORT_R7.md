# R7 — Objectif corrigé : retrouver une entrée à partir du hash

**Mohammed Messaoudene — 1er novembre 2026 — dossier privé**

## 1. Ce qui est corrigé

La mission n'est plus l'accélération ou la simplification du calcul direct de
MD5. Elle est la construction de préimages : recevoir un digest Y et obtenir
un texte m tel que MD5(UTF8(m))=Y. Une formule directe peut aider, mais sa seule
existence ne suffit pas à déclarer l'inversion réalisée.

Le dossier R6 reconnaissait explicitement ne pas avoir réalisé d'inversion
cryptographique. Ses mesures de vitesse ne répondaient donc pas au but précisé
par Mohammed. Aucun résultat numérique ancien n'a été importé comme preuve
d'inversion R7. Les programmes de cette campagne ont été créés et exécutés ici.

## 2. Résultat principal, avec toutes ses limites

Une vraie fonction polynomiale inverse Q(Y), de degré 255, est calculée et livrée
pour les MD5 complets des 256 textes de quatre caractères sur l'alphabet
`A`, `é`, `ش`, `🙂`. Elle restitue exactement tous les textes du domaine.

Exemple exécuté par le programme livré :

```text
Hash cible : d7094984a3e2fd8863eb606bd089c8a7
Texte retrouvé : Aéش🙂
Entier du texte : 19343412634041210523219522
Vérification MD5 complet : identique au hash cible
```

Il ne s'agit ni d'un hash tronqué ni d'une version réduite : les 128 bits et
les 64 étapes MD5 sont utilisés. Cependant les 256 correspondances ont été
calculées en préparation. Cette fonction est une inversion exacte d'un domaine
fini entièrement préparé, pas une méthode générale pour des hashes nouveaux.
Le polynôme inverse contient 256 coefficients sur le corps p=2^521-1. Une
représentation brute de ces coefficients prend 16 896 octets (66 octets chacun),
sans compter les fichiers et le code. Aucun gain sur une table de recherche
n'est revendiqué.

Les sources exécutent aussi l'approche demandée dans le sens direct puis inverse :
construire P(X)=Y, puis résoudre P(X)=Y_cible en l'intersectant avec le polynôme du
domaine. Seize résolutions par PGCD donnent chacune le bon texte, sans racine
étrangère au domaine. Les coefficients et tous les résultats sont conservés.

## 3. Généralisation de l'interpolant inverse

Quatre polynômes inverses partiels ont été construits, toujours sur les hashes
entiers et les entiers Unicode complets, avec une arithmétique exacte.

| Paires de construction | Autres textes du même domaine | Préimages retrouvées |
|---:|---:|---:|
| 4 | 252 | 0 |
| 16 | 240 | 0 |
| 64 | 192 | 0 |
| 128 | 128 | 0 |

Tous les points de construction sont reproduits. Les jeux se recouvrent; les
quatre lignes ne sont pas quatre expériences indépendantes. Sur un test de
256 textes de cinq caractères, le polynôme complet de 256 points ne donne aucune
préimage vérifiée. Un témoin cubique, lui, est retrouvé exactement sur 256 points.
Ces résultats rejettent la généralisation de ces candidats, pas l'interpolation
en tant que théorie ni toute autre formule inverse.

## 4. Le théorème d'existence que les avis cités omettent

Pour chaque hash y appartenant à l'image réelle de MD5 sur les textes, choisir
une préimage dont l'encodage entier est minimal, notée x_y. L'image étant finie,
le polynôme de Lagrange

    Q(T)=somme_y x_y * produit_{z != y}(T-z)/(y-z)

est une expression mathématique finie qui retourne une préimage choisie pour
chaque hash de cette image. Le degré est au plus 2^128-1. L'injectivité de MD5,
la continuité et une surjectivité sur tous les entiers de 128 bits ne sont pas
nécessaires. La preuve est dans DERIVATIONS_R7.md.

Cela confirme l'existence d'une fonction inverse de sélection, sans promettre
le message historique original lorsqu'il existe plusieurs antécédents.
Mais les coefficients globaux ne sont pas calculés : les x_y représentent les
préimages encore à déterminer. Cette formule d'existence ne résout donc pas la
mission générale. La construction finie du paragraphe 2 est, elle, entièrement
calculée et exécutable. Le théorème est une conséquence classique de Lagrange,
pas une découverte scientifique revendiquée.

## 5. Remonter les processus : formule inverse vérifiée

Une étape, pour un mot de message w connu, est une bijection de l'état de quatre
mots. L'inverse exact est écrit dans md5_math.py et dans les dérivations. Les
64 contrôles symboliques ont rendu UNSAT pour la négation de l'identité, et
10 000 essais numériques aléatoires concordent. La fonction Phi, prise seule,
n'a pas besoin d'être injective : ses arguments sont conservés dans l'état.

Pour un mot inconnu, l'équation permet de l'isoler. Le même mot réutilisé à
plusieurs étapes doit alors satisfaire toutes ses occurrences. Trois modèles
ont été exécutés : circuit direct contraint par le digest, équations inversées,
et système d'états où les mots de message sont éliminés depuis leurs premières
apparitions. Les fichiers SMT-LIB sont fournis.

## 6. Une inversion analytique sur la variante H16

H16 est explicitement la variante ne conservant que les 16 premières étapes,
avec le remplissage et l'addition finale. Pour 16 octets variables, elle possède
un inverse exact : soustraire l'IV, remonter les douze dernières étapes dont les
mots sont connus, puis isoler les quatre mots variables à partir de l'état après
quatre étapes. La preuve vaut pour tous les 128 bits de cible.

| Vérification | Résultat |
|---|---:|
| Cibles de 128 bits choisies sans message source préalable | 4 096 / 4 096 préimages H16 |
| Ces mêmes préimages vérifiées sous MD5 complet | 0 / 4 096 |
| Messages de longueurs connues 0 à 16 octets | 544 / 544 récupérés |
| Textes Unicode du test, jusqu'à 16 octets UTF-8 | 256 / 256 récupérés |

L'inverse n'appelle pas le calcul direct et n'utilise pas de table. Pour les
cibles libres, les préimages sont des octets arbitraires, pas nécessairement un
texte. H16 n'est pas MD5 complet, et aucune nouveauté de l'inverse H16 n'est
revendiquée. Cette expérience valide réellement la démarche de remontée d'étapes,
mais ne remplace pas le test de 64 étapes.

## 7. Préimages réellement retrouvées pour MD5 complet

Les solveurs reçoivent le digest cible, la longueur et l'alphabet annoncé. Ils
ne reçoivent ni le message source ni ses états intermédiaires. Les cibles sont
synthétiques et les fichiers contenant les sources sont distincts des entrées
publiques des solveurs. Cette séparation n'est pas une évaluation par un tiers.

| Hash cible complet | Texte retrouvé | Domaine autorisé |
|---|---|---:|
| 3a3ea00cfc35332cedf6e5e9a32e94da | `E` | 16 textes d'un caractère |
| 9ecbcd39b050d9b7afdcc7e4a4f5b2fb | `@F` | 256 textes de deux caractères |
| d60433b278363da21329557992b65fef | `MEB` | 4 096 textes de trois caractères |

Chaque caractère est choisi dans `@ABCDEFGHIJKLMNO`. Les trois résultats sont
vérifiés avec hashlib MD5. Les temps de solveur de la forme inversée sont environ
0,281 s, 0,461 s et 3,443 s sur cette machine. Ils n'incluent pas toutes les phases
et ne constituent pas une démonstration de supériorité sur une recherche exhaustive.
Les contraintes sont résolues par Z3; ses recherches internes ne sont pas décrites
comme exemptes d'énumération.

La forme éliminée a aussi retrouvé `E`, déjà compté : c'est une quatrième
vérification de témoin, pas une quatrième cible distincte. Les modèles directs
ont rendu UNKNOWN sous 3 s dans les quatre essais initiaux. Cela ne démontre
pas que la forme inversée est généralement meilleure : le nombre de cibles est
très faible. Le cas à trois caractères a été ajouté après les essais initiaux.

À quatre caractères (65 536 candidats), la forme inversée reste UNKNOWN sous
le paramètre de délai de 15 s. Le système éliminé reste UNKNOWN sous 12 s.
À seize caractères ASCII imprimables, les deux formes initiales restent UNKNOWN
sous 3 s. Un paramètre de délai n'est pas un chronomètre strict : une interruption
peut dépasser légèrement la durée demandée. Ces cas ne sont ni UNSAT, ni une
preuve d'impossibilité; on sait qu'ils ont une solution puisqu'ils sont synthétiques.

## 8. Contre-examen

- Le modèle direct scalaire de référence concorde avec hashlib sur 265 cas,
  y compris les frontières de blocs et des messages multiblocs.
- Les 256 inversions polynomiales sont rejouées depuis les coefficients enregistrés.
- Les seize résolutions de racines sont recalculées et rehashées.
- Les 4 096 préimages H16 enregistrées sont rejouées.
- Les quatre témoins SMT SAT, correspondant à trois cibles, sont vérifiés hors Z3.
- Seize contrôles du modèle avec message fixé donnent les verdicts attendus :
  SAT pour le vrai hash et UNSAT pour un hash modifié. Ce sont des contrôles,
  pas des succès d'inversion supplémentaires.
- Les encodages Unicode invalides sont rejetés et les cas limites sont contrôlés.

Les identités de pas ont été traitées par un seul moteur Z3, sans certificat
vérifié par un autre prouveur. Les audits sont réalisés par le même assistant,
sur le même hôte : aucune revue indépendante externe n'est simulée.

## 9. Erreurs précises dans les avis cités

L'interpolation de Lagrange n'exige pas la continuité. Les coordonnées doivent
être distinctes dans le corps utilisé. La continuité intervient dans d'autres
questions d'approximation, pas dans l'existence de l'interpolant fini [S2,S3].

La non-injectivité ne démontre pas l'impossibilité de sélectionner une préimage.
Elle interdit de retrouver tous les originaux par un unique inverse à gauche.

Une description exacte de MD5 ne doit pas nécessairement avoir la taille de la
table complète : l'algorithme public constitue déjà une description compacte [S1].
Le degré ou la taille d'une expansion développée n'est pas la taille minimale
d'une expression factorisée ou d'un circuit.

XOR et rotations sont linéaires sur les vecteurs binaires. AND et les retenues
introduisent des interactions, mais aucune de ces observations ne constitue une
preuve d'impossibilité générale.

Une diffusion moyenne proche de 50 % ne suffit pas à prouver la difficulté de
l'inversion. Le contre-contrôle R7 construit une matrice inversible 32x32 dont la
variation moyenne est 15,6875 bits et dont 4 096 inversions passent. Ce n'est pas
une réalisation du critère strict d'avalanche, ni une preuve sur la sécurité de MD5.

L'exemple numérique MD5 des chaînes "0" à "4" cité dans les échanges est erroné :
les premiers octets réellement obtenus sont [207,196,200,236,168]. Le cubique exact
sur les quatre premiers donne 321 au cinquième point, non 18,7333. Le hash ne dépend
pas de la machine lorsque les octets d'entrée sont identiques.

Enfin, l'affirmation « aucun raccourci de préimage même en théorie » est fausse.
RFC 6151 rapporte déjà historiquement une attaque plus rapide que l'exhaustif [S4].
Un article EUROCRYPT 2026 annonce des améliorations théoriques sur MD5 complet [S5].
Ces attaques n'ont pas été exécutées ici et leur existence n'est pas une preuve
que la proposition d'interpolation résout la préimage générale.

## 10. Décision

Succès locaux réels : inverse polynomial fini, résolution de racines dans ce
domaine, inverse analytique H16 et trois cibles restreintes de MD5 complet.

**Une fonction inverse générale calculée pour des hashes MD5 non préparés,
sans restriction de ce type, n'est pas obtenue dans cette campagne.**

La continuation pertinente porte sur les équations inversées et les égalités de
réutilisation du message, puis une évaluation sur des cibles nouvelles. Elle ne
revient pas à l'accélération du calcul direct. Le mandat R8 joint est préparé;
aucune de ses nouvelles expériences n'est présentée comme déjà exécutée.
