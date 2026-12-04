# R13 — Des relations aux exclusions effectives

**Mohammed Messaoudene · 3 novembre 2026 · dossier privé, non publié**

## Verdict

Une réduction effective du branchement est obtenue sur de petits domaines de
hashes COMPLETS, en conservant des relations entre bits encore inconnus. Les
certificats montrent des groupes de deux messages exclus sans calculer explicitement
les deux hashes. Cette réduction est très limitée : sur les 14 cibles réservées
d'un caractère, le nombre total de nœuds de recherche passe de 246 à 131 face au
propagateur à domaines seuls. Le coût total n'est pas amélioré uniformément.
L'énumération triviale de seize messages reste beaucoup plus rapide.

**Aucun bénéfice réutilisable d'inversion sur de grands domaines n'est établi.**
Pour les sept cibles réservées à 2^128 textes, aucun bit du message n'est fixé à
la racine. Des prolongations excluent ensuite des groupes de deux messages dans
chacune des sept familles, après fixation de 127 bits sur 128. Aucune préimage
n'est obtenue. Les budgets de cette campagne ne prouvent pas
l'impossibilité d'une autre méthode.

## 1. But et changement de mécanisme

R12 substituait des expressions équivalentes dans les graphes. R13 construit un
réseau de relations booléennes et conserve des informations telles que x XOR y=1
alors que ni x ni y ne sont connus. Cela peut imposer x AND y=0 sans deviner x.
Le mécanisme calcule les supports des valeurs, fusionne des classes signées,
propage les conséquences et enregistre les contradictions sous hypothèses.

Tous les bits du digest, les étapes standards et le remplissage restent présents.
Les modèles hérités calculent MD5, SHA-1, SHA-256, SHA-512, BLAKE2s, BLAKE2b et
SHA3-256. Les recherches sont monoblocs sur l'alphabet @..O; elles ne couvrent pas
tous les textes Unicode. Aucun état secret n'est fourni aux programmes.

Les méthodes de supports, parités, sondes et recherche sont classiques. Ce dossier
n'établit pas leur nouveauté. Le sous-solveur de rotations R10 n'est pas activé
ni crédité de ces résultats. Il s'agit d'un autre mécanisme, ciblant le verrou
signalé en R12 : tirer des conséquences qui éliminent des affectations.

## 2. Série de mandats et adaptations exécutées

1. **Audit et compilation** : convertir le vrai graphe en contraintes sur bits et
   retenues; vérifier chaque mot et le digest contre le scalaire et hashlib.
2. **Supports puis corrélations** : 42 fermetures, deux méthodes, 21 cibles.
   Des milliers de faits internes peuvent apparaître sans fixer aucun bit du message.
3. **Sondes de valeurs et disjonction constructive** : 42 exécutions supplémentaires.
   Les restrictions communes aux deux valeurs d'un bit sont conservées. Aucun
   littéral du message n'est éliminé à la racine.
4. **Recherche avec exclusions de préfixes** : 28 exécutions. Les relations signées
   permettent les premières exclusions de groupes de deux messages; le traitement
   par domaines seuls rejette des affectations entières dans les parcours observés.
5. **Adaptation par facteurs natifs** : ajout de tables exactes pour petites
   expressions logiques et lignes chi; 21 fermetures et 14 recherches. Elles ne
   produisent pas de groupes d'exclusion plus larges dans les essais réalisés.
6. **Généralisation des conflits** : 77 tentatives de retrait d'une hypothèse,
   sur un conflit de trois caractères par famille. Aucune hypothèse supprimée.
7. **Gel et confirmation** : choix du candidat à parités, gel des sources puis
   création de 28 nouvelles cibles; 56 comparaisons avec domaines seuls. Les sept
   grands cas sont ensuite prolongés (14 recherches) pour atteindre de véritables
   contradictions au-delà des 64 premiers nœuds, sans nouvelle adaptation du code.
8. **Références et contre-examen** : 28 recherches avec la formulation Z3/R12;
   contrôles explicitement exhaustifs sur petits domaines, audit des exclusions,
   reproduction de 21 reçus déterministes dans une autre copie.

Les rôles des prompts sont des fonctions de travail dans cette session, pas des
scientifiques externes ni des agents invisibles. Les chronométrages comparatifs
sont séquentiels. Les huit mandats sont dans GIGA_PROMPTS_R13.txt (sans affiliation
à un organisme de recherche).

## 3. Comptage exact

Les 217 exécutions principales concernent 49 cibles synthétiques distinctes :

| Catégorie | Nombre |
|---|---:|
| Fermeture de propagation sans préimage annoncée (FIXPOINT) | 105 |
| Recherches avec témoin vérifié (SAT) | 49 |
| Recherches arrêtées au plafond de temps | 43 |
| Recherches arrêtées au plafond de nœuds | 20 |

Il y a donc 112 parcours de recherche, et non 217 inversions réussies ou tentatives
indépendantes. Les 49 reçus SAT correspondent à 21 hashes différents, tous issus
de textes d'un caractère parmi seize. Aucun texte de trois caractères ou davantage
n'a été retrouvé par le candidat dans cette campagne.

Le comparateur Z3 est compté séparément : 28 recherches, 2 SAT (deux petits cas
SHA-1), 26 UNKNOWN. Ses paramètres de délais sont identiques aux plafonds de
propagation des mêmes tailles, mais ses plafonds n'incluent pas parsing/construction;
les totaux sont donc présentés séparément. Les contrôles exhaustifs ne sont pas
attribués aux algorithmes d'inversion.

## 4. Confirmation sur les petites cibles

Deux nouvelles cibles par famille; chaque cible correspond à un texte d'un
caractère dans @..O, soit 16 possibilités. Les deux méthodes retrouvent toutes les
réponses. L'ordre des méthodes est mélangé, indépendamment de la réponse.

| Fonction | Nœuds domaines seuls | Nœuds avec parités | Temps total domaines seuls | Temps total avec parités |
|---|---:|---:|---:|---:|
| md5 | 36 | 19 | 0.1991 s | 0.1353 s |
| sha1 | 31 | 17 | 0.2233 s | 0.2305 s |
| sha256 | 40 | 21 | 0.7542 s | 0.7509 s |
| sha512 | 33 | 18 | 1.8481 s | 1.7047 s |
| blake2s | 14 | 9 | 0.1775 s | 0.2701 s |
| blake2b | 51 | 26 | 0.9898 s | 0.9319 s |
| sha3_256 | 41 | 21 | 2.9899 s | 2.1364 s |
| **Total des nœuds** | **246** | **131** | | |

Les temps sont des sommes sur seulement deux cibles par famille, une exécution
par méthode : aucun test de significativité ni gain matériel généralisable.
Construction du réseau, lancement du processus et vérification sont inclus.
Un nœud est un appel de propagation sur une branche, pas nécessairement un hash
entier calculé. La réduction de nœuds ne prouve pas un avantage sur les meilleurs
solveurs ou sur les outils d'énumération optimisés.

L'énumération de référence a cherché 21 petites cibles (longueurs 1 et 3), avec
12 009 évaluations de hash au total, et les retrouve toutes. Elle est explicitement
étiquetée comme énumération. Elle ne transmet aucune réponse aux candidats.

## 5. Ce que les exclusions prouvent

Les reçus contiennent 5 976 préfixes rejetés : 3 472 couvrent une seule affectation,
2 504 couvrent deux affectations. Ils sont disjoints dans un parcours, mais peuvent
se recouvrir entre parcours et cibles réutilisées. Ils ne sont pas 5 976 découvertes
indépendantes.

Dans un cas de trois caractères, une contradiction à profondeur 11 exclut les deux
valeurs possibles du douzième bit. Le programme a donc démontré une impossibilité
pour le groupe entier avant de fixer ce dernier bit. L'auditeur vérifie que ce
groupe ne contient aucune préimage du hash complet.

La dérivation explique aussi la limite : avec un seul bit libre, tous les bits
intermédiaires sont 0,1,x ou NOT(x). Les classes signées savent représenter exactement
cette situation. Cela réduit le dernier embranchement, mais n'élimine pas le coût
exponentiel du parcours des préfixes de n-1 bits. Aucun grand gain cryptanalytique
ne peut être déduit de ce seul facteur constant.

## 6. Sondes et grands domaines

784 tests de valeurs binaires sont exécutés dans les séries principales. Ils
n'excluent aucun littéral de message à la racine. 1 608 restrictions internes
communes sont comptées, parfois sur des problèmes partagés; aucune n'est présentée
comme un nombre de messages éliminés.

Sur les cibles de confirmation à trois caractères : 14 recherches, 14 TIMEOUT au
paramètre de 2 secondes. Des préfixes faux sont exclus avant l'arrêt, mais aucune
préimage n'est obtenue.

Sur les sept cibles de 32 caractères, le premier budget donne 14 recherches,
12 NODE_LIMIT et 2 TIMEOUT.
La propagation commence avec 128 bits libres du message et n'en détermine aucun.
Les sondes portent sur huit positions déterminées sans source secrète; le parcours
est plafonné à 64 nœuds et 1,5 seconde de propagation. Aucune classe de messages
n'est rejetée dans ces parcours très partiels. Ce faible budget ne constitue
absolument pas une preuve d'inexistence de solution ou de limitation universelle.

Une prolongation est ensuite exécutée sur les MÊMES sept cibles, avec 512 nœuds
au maximum et un plafond de propagation de 5 secondes : 14 recherches, 6 NODE_LIMIT
et 8 TIMEOUT. Cette fois, chaque famille produit des contradictions. Les parités
ferment des préfixes de 127 bits, donc des groupes de deux messages; domaines seuls
ferme des préfixes de 128 bits dans ces parcours. Les 1 785 préfixes supplémentaires
sont vérifiés indépendamment en rehashant leurs 2 616 membres (avec recouvrements
possibles entre parcours). Ce contrôle ne parcourt pas le domaine de 2^128 textes.
Les 7 premiers conflits à parités sont aussi rejoués comme contradictions sur le
réseau complet, avec les seules hypothèses du préfixe et le hash cible.

Cette prolongation établit l'applicabilité de l'exclusion conditionnelle dans les
grands graphes, PAS une méthode efficace pour ces domaines. 127 hypothèses de bits
sont déjà fixées. Le plafond effectif inclut des dépassements dus aux copies de
structures et à la vérification périodique du délai; les temps totaux sont conservés.
SHA-512 fournit un contre-exemple au gain uniforme : dans cette prolongation, la
référence ferme 59 affectations, le candidat seulement 12 au budget comparable.
Ce constat empêche d'annoncer un bénéfice en coût sur chacune des sept fonctions.

## 7. Audit et reproduction

- 384 contrôles de petits réseaux : comparaison SAT/UNSAT et exclusions avec
  l'ensemble exhaustif des solutions, comprenant variables répétées et soustraction.
- 21 traces de graphes complets vérifient chaque mot, chaque bit et chaque facteur
  natif ajouté; 63 autres messages contrôlent les références scalaires contre hashlib,
  avec Unicode, zéros et plusieurs blocs.
- 5 976 exclusions contrôlées par un auditeur distinct utilisant hashlib. Ses
  57 680 évaluations couvrent les petits domaines des 35 cibles concernées; 2 616
  évaluations supplémentaires contrôlent les membres des groupes exclus dans les
  grands domaines. Ce sont des contrôles, pas des préimages attribuées au candidat.
- 7 conflits soumis à minimisation contrôlés à nouveau, et 7 contradictions des
  grands domaines rejouées directement.
- Empreintes du candidat gelé vérifiées.
- 21 reçus déterministes reproduits dans une seconde copie : 14 petites recherches
  et 7 fermetures à la racine sur grands domaines. Les longues recherches limitées
  ne sont pas toutes rejouées.

Un plafond externe de 60 secondes a interrompu un lot après 27 reçus achevés. La
configuration restante a été relancée séparément et a donné TIMEOUT; l'incident
reste documenté. Il n'est pas compté comme un échec mathématique.

Ces contrôles sont internes, sur le même environnement. Les préfixes + réseaux
rejouables ne sont pas des certificats SAT formellement contrôlés par un autre
prouveur. Aucun comité externe ni examen scientifique indépendant n'a été simulé.

## 8. Décision

**Un changement réel par rapport aux seules réécritures est vérifié : certains
ensembles de messages sont exclus par une contradiction dérivée.** Le candidat
partage les corrélations nécessaires et sait fermer les derniers groupes de deux.

**La condition finale n'est pas atteinte.** Le gain général sur chaque hash, sur
des messages de grande taille et à coût total inférieur à des références loyales,
n'est pas démontré. Le progrès observé n'est pas une nouveauté cryptographique
établie. Aucun résultat ne conclut à une impossibilité générale.

Une hypothèse suivante, non exécutée ici, porte sur des relations XOR de portée
supérieure aux égalités signées et sur leurs liens avec les retenues. Elle est
séparée des résultats dans NEXT_HYPOTHESIS_NOT_EXECUTED.txt. Aucun travail ne se
poursuit après cette livraison.

## Fichiers utiles

Prompts : GIGA_PROMPTS_R13.txt. Preuves : DERIVATIONS_R13.md. Critique :
CONTRE_REVUE_R13.md. Résultats bruts : results/*.json. Sources : src et inherited.
Le dossier exclut de l'archive les gros réseaux dérivés, reconstruits à la demande.
Les cibles publiques sont dans targets; les sources synthétiques de contrôle
restent séparées dans private_control et ne sont pas lues par les résolveurs.
