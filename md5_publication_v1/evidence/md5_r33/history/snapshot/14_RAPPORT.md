# R16 — Recentrage sur la loi numérique globale

**Mohammed Messaoudene · 3 novembre 2026 · travail privé**

## Résultat principal

La fonction qui envoie le nombre représentant tout texte Unicode vers le nombre
représentant tout son digest MD5 est fournie et vérifiée. C'est le calcul standard
MD5 exprimé arithmétiquement, pas un inverse découvert.

La recherche nouvelle porte sur l'apprentissage de relations implicites A(X,Y)=0,
sur des supports de très grand degré mais creux, puis sur un modèle local réadapté.
Aucune relation inverse générale de MD5 n'est obtenue. Les résultats précis sont
les suivants : 17 configurations testées par calcul exact, 454 inversions réussies
sur deux fonctions témoins synthétiques, 12 contrôles affines réussis, zéro préimage
sur 12 cibles de hashes complets dans la recherche locale.

## 1. Ce qui a été revu

Les rapports R15, leurs dérivations et leur protocole ont été relus. Ils confirmaient
une représentation exacte et une exclusion MD5 sous 120 hypothèses, mais pas un
avantage d'inversion. Les anciens benchmarks ne sont pas réexécutés ni comptés ici.
La référence scalaire R7 est reprise et son empreinte est conservée.

## 2. Le texte devient un nombre sans perdre ses caractères

Le code Unicode de chaque caractère est un chiffre en base B=2^21. Le premier
chiffre 1 garde la longueur et les zéros initiaux :

    E(m)=B^n + somme c_j B^(n-1-j).

Cette convention couvre tous les textes de valeurs scalaires Unicode, sans
normalisation cachée. Une valeur invalide ou un surrogate isolé est rejeté.

Exemple calculé :

    texte = abc
    X = 9223798647571873891
    f(X) = 191415658344158766168031473277922803570
    digest = 900150983cd24fb0d6963f7d28e17f72

283 textes ont passé la comparaison du scalaire complet avec hashlib et les
aller-retours de codage; les chaînes vides, les zéros et des frontières de blocs
sont inclus. 59 textes passent également une compression purement arithmétique
utilisant des parties entières et des polynômes de bits, sans appeler hashlib.

## 3. Relations implicites : ne pas imposer une seule forme Y=P(X)

La famille testée est

    A(X,Y)=somme a_ij X^i Y^j = 0.

L'intérêt est qu'une fois Y fixé, cette relation donne une équation en X, sans
exiger que Y soit lui-même un petit polynôme de X. Il faut toujours que la relation
soit vraie et que la racine appartienne au domaine du texte.

Les couples proviennent de 320 textes distincts de huit caractères parmi
A,B,é,ش,م,中,🙂,U+0000. Les mêmes textes servent aux différentes comparaisons.
Le domaine entier comprend 8^8=2^24 textes; il n'a pas été énuméré par le candidat.

On compare quatre encodages d'entrée (Unicode, UTF-8 grand-boutiste, UTF-8
petit-boutiste, Gray du code Unicode) et un deuxième ordre des octets du digest
avec l'entrée Unicode. Ce sont cinq configurations, pas cinq codages d'entrée.

| Campagne | Configurations | Nombre de coefficients | Résultat |
|---|---:|---:|---|
| MD5, degré total au plus 2 | 5 | 6 | Rang 6 dans chaque cas |
| MD5, degré total au plus 16 | 5 | 153 | Rang 153 dans chaque cas |
| SHA-256, Unicode, degré total au plus 16 | 1 | 153 | Rang 153 |
| MD5, bibliothèque creuse à grands exposants | 5 | 114 | Rang 114 dans chaque cas |
| SHA-256, Unicode, même bibliothèque creuse | 1 | 114 | Rang 114 |

Ces 17 configurations ne sont pas indépendantes; les degrés sont imbriqués et
les couples sont partagés. L'arithmétique est exacte dans le corps p=2^521-1;
aucun chiffre du digest n'est supprimé. La primalité est contrôlée par Lucas-Lehmer.

Le rang plein exclut une relation non nulle dans chaque support déclaré. Les
couples et déterminants non nuls modulo p sont fournis. Comme les matrices
proviennent d'entiers, cela exclut également une égalité polynomiale ordinaire
avec ces monômes à coefficients réels. Cela n'exclut pas les autres supports,
les degrés supérieurs, les parties entières, les conditions ou tous les recodages.

## 4. Le haut degré ne suffit pas à conclure à l'échec

La bibliothèque creuse contient 114 monômes, dont des puissances jusqu'à
2^128+1. Il ne s'agit pas de tester tous les monômes jusqu'à cet exposant.

Un témoin caché y=x^65537 mod p est retrouvé sous forme X^65537-Y=0. Le programme
sélectionne une relation à deux termes, linéaire en Y, sans recevoir l'exposant
source pour cette sélection. Il retrouve ensuite 198 nouvelles entrées grâce à
l'inverse de 65537 modulo p-1. Ce témoin a un grand degré et un inverse court.

Un second témoin, y=−(x²+7)/(x+5) mod p, donne la relation implicite
X²+XY+5Y+7=0, retrouvée depuis six couples. La résolution avec les coefficients
appris et les contraintes du domaine restitue 256 entrées non utilisées.

**Les 454 réussites concernent ces témoins synthétiques, pas MD5.** Elles valident
le chemin « observations -> relation -> résolution inverse » lorsqu'une structure
comprise dans la famille testée est présente. La bibliothèque et les modèles
possibles sont fournis au programme; ce n'est pas un apprentissage sans hypothèse.

## 5. Dernière adaptation : réapprendre une loi locale après chaque tentative

Le modèle utilise des différences binaires :

    J_i(z)=H(z XOR e_i) XOR H(z).
    J(z) delta = cible XOR H(z).

Il résout la relation affine exactement, propose plusieurs déplacements par le
noyau, rehashe les candidats, puis recalcule un nouveau modèle. Les interactions
entre plusieurs bits ne sont pas présumées linéaires. Chaque appel nécessaire à
la construction du modèle est compté.

Douze applications affines de rang plein sont inversées en une itération.
Les cibles MD5 réelles portent sur 40 caractères @..O (160 bits libres), et
les cibles SHA-256 sur 80 caractères @..O (320 bits libres, plusieurs blocs).
Les digests sont complets. Les sources sont distinctes des fichiers publics et
ne sont pas lues par la procédure d'inversion; cela n'est pas un aveugle externe.

| Hash | Cibles | Appels du candidat | Préimages | Distance minimale moyenne, candidat | Référence aléatoire |
|---|---:|---:|---:|---:|---:|
| MD5 | 8 | 21,512 | 0 | 44 | 44.25 |
| SHA256 | 4 | 20,996 | 0 | 99 | 97.75 |

Chaque cible utilise 16 itérations et jusqu'à huit propositions par itération.
La référence reçoit exactement le même nombre d'évaluations distinctes du hash.
Les distances sont des nombres de bits différents : zéro est nécessaire à une
préimage. Une petite différence moyenne, favorable ou défavorable, ne prouve
aucun avantage statistique ni une convergence. Aucune préimage n'est produite.

## 6. Audits et limites

Les 17 matrices sont reconstruites depuis leurs couples puis leur rang recalculé
par une procédure organisée autrement. Les 1 632 couples cumulés sont décodés et
rehashés; ils se recouvrent entre configurations.

128 systèmes linéaires booléens sont contrôlés exhaustivement (8 192 valuations).
Les bases de noyau et toutes leurs solutions sont comparées à l'ensemble exact.
Les 454 reçus d'inversion des témoins sont revérifiés comme équations, ainsi que
les 12 témoins affines et les cibles des hashes.

Une première commande a été interrompue avant les contrôles et la synthèse.
Elle n'est pas comptée comme une campagne supplémentaire. Une erreur de comptage
dans un glob d'audit répétait six fichiers; elle a été corrigée puis toute la
série a été rejouée : le nombre final est 17 fichiers uniques, pas 23.

La reproduction dans une copie séparée sans private_control est décrite dans
REPRODUCTION.json. Elle porte sur les rangs, les couples et la fonction exacte.
Les chronométrages sont descriptifs; les programmes sont locaux et ne constituent
pas une validation par une autre équipe.

## 7. Décision

Le texte n'est plus un obstacle de représentation : le codage numérique est
réversible. La fonction directe exacte est disponible pour tous les textes valides,
mais elle reproduit l'algorithme connu. Les familles de lois apprises examinées
ne donnent pas la nouvelle fonction inverse recherchée pour MD5 complet.

Les résultats n'établissent ni une impossibilité générale, ni une innovation
cryptographique, ni une inversion pratique des hashes. Il n'est pas annoncé de
travail invisible ou d'exécution qui se poursuivrait après cette livraison.
