# R23 — Les deux côtés peuvent-ils réellement être séparés ?

**Mohammed Messaoudene — 7 novembre 2026 — recherche privée.**

## Résultat principal

La nouvelle campagne n'a pas trouvé de méthode générale d'inversion de MD5. Elle a testé la proposition précise qui suivait R22 : extraire une information commune à une coupure, calculable indépendamment depuis les deux côtés.

Le résultat nouveau est un diagnostic exact : pour deux templates et leurs cibles, aucune combinaison affine non constante des bits d'état ne fournit cette indépendance à l'une quelconque des 65 coupures de MD5 complet. Une famille non linéaire explicitement définie de 320 fonctions échoue aussi. Des matrices de rang plein certifient ces exclusions; ce ne sont pas des timeouts transformés en théorèmes.

Cela n'exclut ni une autre représentation, ni une jonction conditionnelle, ni la cryptanalyse publiée, ni une autre méthode d'inversion. Cette campagne a donc réduit une famille d'hypothèses de recherche, pas le nombre de candidats d'une attaque réussie.

## 1. Point de départ vérifié

Les rapports et dérivations R22 ont été lus. H31 y isolait W12=U avant sa seconde utilisation, en parcourant le paramètre V. La réutilisation de W12 aux indices 31,45,52 empêche d'appliquer directement cette formule au hash complet. Les sources nécessaires sont extraites de l'archive R22 dans une nouvelle copie, sans réécrire les fichiers fournis. Les tests anciens ne sont pas comptés comme des tests de R23.

Le domaine reste numérique : 55 octets, préfixe public de 48 octets, U sur 32 bits, V sur 16 bits, dernier octet 0x5a. Taille : 2^48 possibilités. Ce n'est pas le domaine de tous les textes; les octets ne sont pas garantis UTF-8. Le noyau standard conserve les 64 étapes, l'IV, le remplissage et le digest de 128 bits.

## 2. Une boucle qui change réellement d'hypothèse

Le protocole est rédigé avant les expériences.

A. On cherche toutes les combinaisons XOR des 128 bits de l'état qui pourraient éliminer la dépendance à V du côté avant et à U du côté arrière.

B. Après des certificats de rang plein, l'adaptation ne choisit pas une autre matrice affine dans la même classe déjà exclue. Elle autorise une clé quadratique : 128 bits plus 192 produits de paires de voies au même indice binaire. Le support est de 320 fonctions, pas toutes les équations quadratiques possibles.

C. Les formulations directes et inversées complètes restent testées, avec toutes les contraintes, sur des hashes nouveaux. Elles servent de contrôles de la difficulté restante; leur petite réussite n'est pas attribuée à un séparateur que nous n'avons pas trouvé.

D. Chaque ligne de certificat est recalculée par une autre organisation des états et du calcul des caractéristiques; chaque rang est revérifié avec des pivots opposés. Puis la reproduction repart d'une copie sans les sources privées.

## 3. Le test mathématique

Pour un état S à une coupure, une clé affine est lambda·S+b. Chaque variation de V côté avant impose lambda·Delta_A=0. Chaque variation de U côté arrière impose lambda·Delta_B=0. Une matrice de rang 128 impose lambda=0 : seule une clé constante reste possible. Le même raisonnement vaut sur les 320 caractéristiques quadratiques.

Un nombre fini de différences suffit pour CERTIFIER cette exclusion dans le support déclaré. À l'inverse, un déficit de rang ne prouverait pas une structure générale. Les certificats gardent les différences originales et les paramètres publics qui permettent de les recalculer.

## 4. Résultats des 20 configurations

Deux templates; cinq checkpoints H31,H32,H40,H48,H64; deux bibliothèques. Il y a 880 couples coupure/bibliothèque, dont 848 ont un rang plein. Les échantillons et les checkpoints se recouvrent; il ne s'agit pas de 880 expériences indépendantes.

| Calcul | Nombre de coupes par template | Classe affine | Support quadratique |
|---|---:|---|---|
| H31, contrôle réduit | 32 | Coupe 13 indépendante par structure | Même indépendance connue |
| H32, réduit | 33 | Rang 128 à toutes les coupes | Rang 320 à toutes les coupes |
| H40, réduit | 41 | Rang 128 à toutes les coupes | Rang 320 à toutes les coupes |
| H48, réduit | 49 | Rang 128 à toutes les coupes | Rang 320 à toutes les coupes |
| H64, vrai MD5 | 65 | Rang 128 à toutes les coupes | Rang 320 à toutes les coupes |

L'exclusion complète porte sur les deux templates et les cibles réellement analysés, pas sur tous les hashes possibles. Elle exige une clé commune, indépendante de l'autre paramètre pour toutes les combinaisons U,V du domaine. Elle ne couvre pas les méthodes conditionnelles, les structures d'annulation, les contraintes imposées à l'intérieur des étapes, ni la rencontre avec état initial libre.

Coût de cette préparation : 20 852 traces, 866 720 mises à jour d'états. L'audit et la reproduction s'ajoutent. Couvrir mathématiquement tous les masques d'une famille n'est pas exécuter autant de recherches de préimage.

## 5. Vérifications positives et MD5 complet

L'algorithme H31 hérité retrouve les deux nouvelles cibles parmi 2^48 possibilités, en essayant 65 536 valeurs V pour chacune. Les réponses sont vérifiées sous H31 puis MD5. Résultat : deux préimages H31 et zéro correspondance avec les mêmes cibles sous MD5 standard. Il s'agit d'un contrôle de la séparation connue, pas d'une avancée d'inversion générale.

La recherche standard porte sur trois nouvelles cibles : une à 16 possibilités, deux à 2^48 possibilités. Deux formulations par cible donnent six appels achevés : 1 SAT et 5 UNKNOWN.

Le seul SAT est :

    9a6548457fe559f5dd29c77f0822c270 -> U=1, V=0

avec le préfixe public du cas full_new_0. Le message complet est conservé dans le reçu et rehashé par hashlib et le scalaire. Sa grande taille numérique ne change pas la petite taille du domaine de recherche : 16 possibilités seulement.

Les quatre appels des deux grandes cibles sont UNKNOWN sous 12 secondes moteur. Les petits cas ont 3 secondes moteur. Les durées réelles et le parsing sont enregistrés. Ce ne sont pas des preuves d'absence de préimage ni une étude exhaustive des solveurs. Aucun gain de coût n'est démontré.

Une tentative de la dernière grande résolution est interrompue sans reçu pendant un lot. Elle est enregistrée séparément, puis reprise seule; son reçu final est UNKNOWN. Les six appels achevés ne comptent pas deux fois cette tentative.

## 6. Audit et reproduction

- 156 comparaisons du scalaire MD5 contre hashlib, avec frontières de blocs et messages multiblocs.
- 4 096 inversions d'étapes, sur mots et états aléatoires.
- 193 645 lignes originales de certificat recalculées dans une représentation à quatre registres nommés; caractéristiques calculées bit par bit.
- Rangs revérifiés par une autre élimination; suppression d'une ligne indépendante fait baisser le rang de chacun des 848 certificats pleins.
- Douze contrôles à message fixé : bon hash SAT, hash altéré UNSAT dans les deux formulations. Ces contrôles ne sont pas des préimages découvertes.
- Le témoin complet est rehashé et sa recherche rejouée.
- Les 20 fichiers de certificats sont régénérés depuis les sources dans un répertoire séparé, sans dossier private_control, avec tous les champs déterministes identiques.

La première commande de reproduction a atteint sa limite externe après les 20 régénérations. L'audit et le rejeu positif ont été achevés par commandes séparées; l'incident est consigné. Les recherches longues UNKNOWN ne sont pas relancées dans la reproduction. Le même hôte, le même assistant et le même solveur restent utilisés : aucune validation extérieure ni comité indépendant simulé.

## 7. Ce qu'il faut en conclure

Le gain de cette campagne est un certificat qui empêche de confondre « essayer encore des changements affines » et « chercher une classe nouvelle ». La séparation qui justifie H31 ne se prolonge pas, pour ces cas, par une clé affine commune ou par le support quadratique essayé.

Cela ne retire rien à l'existence de f(x). Cela ne démontre pas qu'un inverse de sélection ne puisse être calculé. Cela n'invalide pas les attaques de rencontre au milieu publiées, qui utilisent des mécanismes hors de la classe testée.

**Statut final : diagnostic structurel vérifié, aucun nouveau bénéfice d'inversion du MD5 complet.** Le succès final reste non atteint. Une continuation devrait annoncer et vérifier une hypothèse réellement différente, par exemple des indépendances conditionnelles avec coût des conditions, et non multiplier les numéros ou les mêmes équations. Aucun calcul de cette campagne ne continue après la livraison.
