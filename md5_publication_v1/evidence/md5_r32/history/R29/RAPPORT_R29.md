# R29 — Peut-on éliminer les inconnues internes sans déplacer toute la difficulté ?

**Mohammed Messaoudene — 10 novembre 2026 — recherche privée**

## Résultat essentiel

Le protocole demandé a été écrit et exécuté. Une projection booléenne exacte a été
implémentée, puis comparée à une substitution classique et au circuit initial.
La méthode générale « hash MD5 complet -> entrée » n'est PAS obtenue. La nouvelle
variante à compatibilités non linéaires ne résout aucune des six nouvelles cibles.
La substitution classique retrouve deux cibles d'un octet ; toutes les méthodes
restent indécises sur les cibles de 16 et128 bits dans les budgets exécutés.

Il n'y a pas de victoire dissimulée dans une diminution de variables : le cas général
d'élimination sans équation unitaire ne s'active dans aucun pivot MD5 retenu. Les
pivots choisis possèdent déjà une définition fonctionnelle. Les compatibilités
supplémentaires n'ont pas établi de meilleur coût.

## 1. Pourquoi cette hypothèse après R28

Le rapport et la preuve R28 ont été lus avec Files. Leur certificat concerne la
linéarisation uniforme en fixant des positions d'ENTRÉE. Il ne couvre pas la
projection NON LINÉAIRE de variables INTERNES. R29 examine cette autre classe.
Aucun calcul de R28 n'est présenté comme réexécuté ici.

Les modules de MD5 et de circuit partagé sont repris d'archives visibles R15,
R22 et R27. Leurs empreintes sont conservées. Les nouveaux programmes de projection,
mesure, reconstruction et audit sont dans src. Ce travail n'a pas fait appel à un
chercheur ou sous-agent externe, ni à un GPU, ni à une API payante.

## 2. Une règle mathématique précise, connue dans la littérature

Pour des équations a_i(u)z+b_i(u)=0 sur des bits, remplacer la variable interne z
par les conditions (1+a_i)b_i=0 et a_i b_j+a_j b_i=0. Ces conditions sont nécessaires
et suffisantes ; elles n'exigent pas de connaître u. La preuve et la reconstruction
z=OR_i b_i sont dans PREUVE.md.

Il s'agit des résultants et contraintes de coefficients étudiés par Greve,
Raddum, Fløystad et Ytrehus (2017). La méthode n'est pas annoncée comme une invention.
Nous n'avons pas reproduit l'ensemble des algorithmes de leur article. Nous testons
une réalisation creuse bornée, conservant toutes les équations originales lorsque
une projection dépasse le budget. Le cap de degré refuse le pivot, il ne supprime
pas les termes du polynôme.

## 3. Boucle réellement exécutée

A. Preuve de correction et tests exhaustifs sur les petits systèmes.
B. Exploration : la version exacte exploite automatiquement une équation unitaire.
   Elle se réduit à la substitution classique sur tous les pivots retenus.
C. Adaptation : conserver également les compatibilités croisées comme contraintes
   supplémentaires après projection. Une politique autorisant 50 % de croissance
   locale a été testée ; sur le cas exploratoire, elle augmente le nombre
   d'équations et ne résout pas la cible dans le délai.
D. Adaptation du coût : au plus trois occurrences par pivot, aucune croissance du
   nombre local de monômes, degré au plus trois. Les conséquences refusées ne
   modifient pas le système.
E. Gel des trois versions avant génération des nouvelles cibles : base,
   functional(occ=5,growth=1), resultant(occ=3,growth=1).
F. Confirmation, audits des transformations et des témoins, références énumératives,
   puis deux replays dans un dossier sans les sources privées.

Le protocole initial et le mandat d'adaptation sont fournis. Les fonctions de
construction, critique et vérification ont été exercées par cet assistant dans
ce même environnement, et non par une équipe de scientifiques simulée.

## 4. Domaines et informations reçues

L'exploration utilise deux cibles sur l'alphabet @..O, aux longueurs deux et trois,
soit 8 et12 bits libres. Deux autres cibles exploratoires préparées n'ont pas été
recherchées et ne sont pas comptées.

La confirmation utilise des nombres BRUTS de 8,16,128 bits, avec 2 cibles par taille.
Tous les bits de ces entrées sont libres. L'entier est converti en octets
little-endian de longueur fixée. La sortie est le vrai MD5 entier. Ces octets ne
sont pas forcément un texte UTF-8. Aucun hash de notation décimale n'est substitué.

Le programme de recherche lit seulement la cible, la longueur, la convention et
ses paramètres publics. Les messages sources synthétiques restent séparés dans
private_control ; ils ne sont lus ni par la construction des équations ni par le
solveur. Cette séparation de code n'est pas une sandbox ou un aveugle externe.

## 5. Résultats de confirmation

| Bits d'entrée libres | Cibles | Circuit initial | Substitution classique | Compatibilités croisées |
|---:|---:|---:|---:|---:|
| 8 | 2 | 0/2 | **2/2** | 0/2 |
| 16 | 2 | 0/2 | 0/2 | 0/2 |
| 128 | 2 | 0/2 | 0/2 | 0/2 |

Les cellules comptent uniquement les préimages vérifiées. Les autres essais sont
UNKNOWN, pas UNSAT. Les délais moteurs sont de 3,6,8 secondes selon la largeur,
identiques entre méthodes d'une même taille. Les durées réelles dépassent parfois
ces paramètres. La préparation et le parsing sont ajoutés au temps total.

Les deux préimages nouvelles sont :

| x (un octet numérique) | MD5 complet |
|---:|---|
| 34 | b15835f133ff2e27c7cb28117bfae8f4 |
| 225 | 2eece4376cee1433d0e9f200deb75408 |

La substitution les retrouve en environ 6,60 et7,22 secondes, préparation comprise.
Les références exhaustives parcourent les 256 entrées en médianes d'environ
0,435 ms et0,141 ms, sur trois répétitions. Le candidat est donc beaucoup plus
lent que la référence sur ces petits cas. Une cible unique par expérience et un
hôte non isolé ne permettent pas une comparaison statistique générale.

La référence exhaustive trouve aussi les deux préimages de 16 bits, en environ
57,2 ms et51,2 ms pour le domaine COMPLET. Ses réponses ne sont pas fournies au
candidat et ne sont pas créditées comme des inversions algébriques.

## 6. Plus compact ne signifie pas plus facile

Sur le premier cas de 128 bits :

| Version | Variables présentes | Équations | Monômes cumulés | Degré maximal |
|---|---:|---:|---:|---:|
| Initiale | 32 045 | 32 045 | 113 445 | 2 |
| Substitution | 9 081 | 9 081 | 56 303 | 3 |
| Compatibilités croisées | 23 376 | 30 382 | 101 538 | 3 |

Les trois versions conservent les mêmes préimages. Toutes restent indécises sur
cette cible. Les 128 bits d'entrée ne sont pas devenus connus ; seules des
variables de représentation ont disparu. Les résultats ne démontrent pas une
réduction du travail de recherche nécessaire.

Le compteur de pivots sans coefficient unitaire est ZERO dans toutes les recherches
MD5 enregistrées. Il est de 762 dans les petits systèmes aléatoires de l'audit.
Ne pas attribuer ces activations de contrôle à une découverte sur le hash.

## 7. Comptages exacts

24 recherches achevées sur 8 hashes distincts : 4 SAT vérifiés et20 UNKNOWN.
Les 4 SAT couvrent 3 hashes : un cas exploratoire résolu deux fois, et les deux
nouvelles cibles d'un octet. La confirmation seule compte 18 recherches sur6 hashes,
avec2 SAT et16 UNKNOWN. Les méthodes partagent les cibles ; aucun compte d'essais
indépendants ou de «pourcentage d'inversion» n'en est déduit.

Une exécution interrompue avant son reçu, au plafond d'une commande groupée, est
comptée séparément. Elle a été relancée seule. Aucun verdict d'impossibilité
n'a été substitué à l'interruption ou aux limites de solveur.

## 8. Audit et reproduction

- 1 364 cas exhaustifs de valeurs des coefficients des identités locales.
- 384 petits systèmes, 17 350 valuations, projection et reconstruction vérifiées.
- Deux mutants : omission d'une contrainte de solvabilité, puis de compatibilité.
- 56 comparaisons du MD5 du graphe avec hashlib et un scalaire distinct, aux
  longueurs 1,2,16,55,56,64,125 octets. Les frontières multiblocs sont couvertes.
  Ces audits multiblocs ne sont pas des inversions multiblocs.
- 24 empreintes de requêtes contrôlées et4 reçus SAT rehashés.
- 29 655 projections individuelles rejouées avec une autre implémentation du
  produit polynomial ; leurs ensembles finaux d'équations concordent exactement.
- Références exhaustives effectuées seulement sur les4 domaines de confirmation
  de 8/16 bits, trois répétitions. Coût compté séparément des recherches.
- Dans une copie sans private_control ni résultats initiaux, l'audit unitaire est
  identique,2 requêtes sont reconstruites à l'identique et2 préimages sont retrouvées.
  Le budget du rejeu est10 secondes au lieu de3, explicitement indiqué. Les temps
  ne sont pas comparés comme des performances améliorées.

Les décisions SMT proviennent du même libz3 4.13.3.0. Les recherches UNKNOWN ne
sont pas toutes rejouées. Les preuves locales ne sont pas des certificats de
résolution MD5 contrôlés par un prouveur indépendant.

## 9. Conclusion

Le mécanisme d'élimination est exact, mais cette réalisation ne produit pas de
bénéfice général d'inversion MD5. Son apport ici est un test et un diagnostic de
l'applicabilité des projections, pas une nouvelle inverse efficace.

Pour qualifier une prochaine proposition de mécanisme complet, il faudra une
méthode de résolution, pas seulement de transformation : un résultat sur des
cibles nouvelles, un domaine substantiel et un coût total favorable. La créativité
peut proposer cette structure ; seule une preuve ou une expérience correctement
contrôlée peut l'établir. Cette campagne n'a pas fourni cette pièce manquante.

Aucune impossibilité générale n'est démontrée. Aucune découverte future n'est
garantie. Aucun calcul ne se poursuit après la livraison.
