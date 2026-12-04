# R22 — Séparation des dépendances : gain réduit démontré, MD5 complet non résolu

**Mohammed Messaoudene — 7 novembre 2026 — dossier privé, non publié**

## Résultat en bref

Le protocole demandé a été écrit puis exécuté. Une séparation effectivement calculable permet de retrouver toutes les préimages d'une variante H31 dans une famille de 2^48 messages, en examinant 65 536 valeurs d'un paramètre et en calculant algébriquement les 32 autres bits inconnus. Quatre nouvelles cibles dans cette famille ont été résolues, ainsi que huit autres cibles réduites. La taille de ce domaine n'a pas été énumérée.

**H31 ne conserve que les 31 premières mises à jour de MD5. Ce n'est PAS une inversion du MD5 standard à 64 étapes.** Le transfert complet a été exécuté : six recherches sur trois cibles donnent un témoin dans un domaine de seize possibilités et cinq résultats indécis, dont les quatre recherches des deux domaines à 2^48 entrées.

Une seconde branche reproduit des composants de la rencontre au milieu publiée en 2009, puis leur associe une résolution exacte de la clé masquée entre deux mots inconnus. Elle confirme le raccordement local mais ne produit pas de pseudo-préimage complète ni de préimage standard dans les branches testées.

**Condition finale : non atteinte. Succès intermédiaire : une élimination algébrique réutilisable, prouvée et mesurée, dans le domaine réduit annoncé.** Aucun record, aucune priorité scientifique et aucun transfert à SHA-256 ne sont revendiqués.

## 1. Pourquoi cette campagne ne répète pas les corrections locales

Les dossiers R20/R21 ont été relus. Leur limite est le couplage : résoudre une frontière avec un message provisoire peut déplacer la frontière lorsque le message change. R22 recherche au contraire des parties que l'on peut calculer indépendamment sous des hypothèses explicites.

L'article de Sasaki et Aoki (EUROCRYPT 2009) sert de référence primaire. Seuls la structure initiale, la compatibilité locale et le filtrage partiel annoncés sont reproduits. L'attaque théorique entière n'est pas exécutée. Le résumé officiel et le dépôt des travaux de 2026 ont été consultés pour situer la recherche, sans prétendre reproduire leur attaque.

Le calendrier du MD5 est aussi balayé pour chaque préfixe et chaque coupe. Pour une simple séparation par mots entiers, sans annulation ni informations partielles, les deux premières séries de seize étapes font disparaître toute paire de mots exclusifs à deux côtés. Le dernier préfixe exploitable dans cette classe vaut 31. **Cette restriction ne réfute pas les méthodes plus élaborées de la littérature.**

## 2. Un inverse réellement exécuté sur H31

Chaque message expérimental a 55 octets. Son préfixe de 48 octets et son dernier octet 0x5a sont publics. Les six autres octets contiennent U (32 bits) et V (16 bits). Le programme reçoit le hash H31, le préfixe et les tailles autorisées, mais pas U ni V.

W12=U n'est utilisé qu'à l'étape d'indice 12 parmi les 31 premières mises à jour. Les apparitions de W13 contenant V sont conservées. Le programme calcule la frontière avant U depuis le préfixe, remonte depuis le hash pour chaque V, puis isole U par l'inverse exact d'une addition et d'une rotation. Trois coordonnées d'état servent à rejeter les mauvaises valeurs V.

Cette méthode récupère TOUTES les solutions dans la famille, pas seulement la première. Sa preuve ne repose pas sur les seuls exemples. Les comparaisons utilisent :

- une énumération native de référence qui partage déjà le calcul du préfixe et l'étape U;
- une rencontre au milieu classique, avec table des états produits par U;
- le candidat, qui remplace cette table par l'inverse algébrique.

Le candidat ne construit pas de table de réponses et n'appelle pas hashlib pour proposer U. Le hash de référence sert à la vérification indépendante.

### Résultats des douze cibles nouvelles

| Domaine par cible | Cibles | Hypothèses V examinées par le candidat | Préimages H31 vérifiées |
|---|---:|---:|---:|
| 2^16 messages (8 bits U, 8 bits V) | 2 | 256 | 2/2 |
| 2^20 messages (10 bits U, 10 bits V) | 2 | 1 024 | 2/2 |
| 2^44 messages (32 bits U, 12 bits V) | 4 | 4 096 | 4/4 |
| 2^48 messages (32 bits U, 16 bits V) | 4 | 65 536 | 4/4 |

Les sources sont figées avant la préparation des cibles. Les routines de résolution reçoivent seulement les fichiers publics. Cette séparation de programme n'est pas une sandbox ni une évaluation indépendante par un tiers.

Les douze messages sont ensuite évalués sous le vrai MD5 : **zéro correspondance avec leur cible H31**. Cette vérification empêche de compter un résultat réduit comme une préimage standard.

## 3. Mesurer un bénéfice sans en exagérer la portée

Les mêmes primitives C++, le même compilateur et le même domaine sont utilisés. L'ordre des méthodes est mélangé, trois répétitions par cible. Chaque méthode recherche toutes les solutions, sans arrêt au premier résultat. Les chiffres suivants sont des médianes de médianes par cible, sur un seul environnement.

### Domaine de 2^20 messages : deux cibles

| Méthode | Noyau | Processus complet lancé, vérification native incluse | Étapes logiques | Table d'états |
|---|---:|---:|---:|---:|
| Énumération native | 34,615 ms | 36,416 ms | 18 875 404 | 0 |
| Rencontre au milieu | 0,0560 ms | 1,518 ms | 19 468 | 1 024 entrées |
| Inverse algébrique | 0,0138 ms | 1,628 ms | 18 444 | 0 |

**Le bénéfice contre l'énumération est réel dans ce problème réduit. En revanche, le coût total lancé ne montre pas un avantage uniforme du candidat contre la rencontre au milieu.** Une petite différence de noyau ne devient pas un gain général. Les temps de lancement dominent ces petites opérations.

### Domaine de 2^48 messages : quatre cibles

L'inverse algébrique examine 65 536 valeurs V, sans table des 2^32 valeurs U. Le noyau médian vaut environ 0,783 ms, le processus environ 2,214 ms. Il effectue 1 179 660 mises à jour logiques, plus les comparaisons et la vérification des résultats. L'énumération des 2^48 messages et une table MITM de 2^32 états n'ont PAS été exécutées. Leur coût n'est donc pas présenté comme une mesure réalisée.

La compilation, les imports du pilote Python et l'audit externe au candidat sont exclus de ces temps de processus. La lecture du petit fichier, la résolution et la vérification C++ sont incluses dans le processus. Le noyau exclut lecture et contrôle final. Les coûts de génération et d'audit sont des phases séparées. Les étapes logiques ne sont pas des instructions machine; le compilateur peut les réorganiser.

## 4. Le transfert réel aux 64 étapes

W12 est réutilisé aux indices 31,45 et 52. La remontée depuis le digest standard a alors besoin de U. La formule qui le calculait dans H31 devient une relation où U reste des deux côtés.

Deux formulations équivalentes ont été exécutées : calcul direct complet et jonction inverse à la frontière S13. Elles réemploient exactement le même U à chaque occurrence et conservent les 128 bits de la cible.

| Taille du domaine | Cibles | Recherches | SAT vérifiés | UNKNOWN |
|---|---:|---:|---:|---:|
| 16 messages | 1 | 2 | 1 | 1 |
| 2^48 messages | 2 | 4 | 0 | 4 |

Le seul témoin standard correspond au hash `3b8feabe7b4470144df5763cb48790de`, avec U=0,V=3 dans la petite famille publique. Il est rehashé par hashlib et une référence scalaire, puis la requête est rejouée. **Ce témoin ne démontre pas de gain cryptanalytique : seulement seize possibilités étaient autorisées.**

Budgets moteur : trois secondes pour les deux petites recherches, huit secondes pour chacune des quatre grandes. Les durées réelles, parsing et dépassement compris, sont enregistrées. Ces délais courts ne démontrent aucune impossibilité générale.

## 5. Une référence publiée reproduite au niveau des composants

La structure des étapes 14..17 de Sasaki–Aoki sépare les inconnues de deux côtés et laisse une clé commune de 32 bits. Ses paramètres et restrictions exactes sont dans DERIVATIONS.md.

Un bord de retenue est revérifié : une exception est rencontrée parmi 131 072 couples du test exhaustif ciblé. Cette possibilité est déjà signalée dans l'article. Une restriction publique est ensuite choisie pour que le composant étudié soit exact, et non seulement valable avec forte probabilité.

Les contrôles suivants sont exécutés :

- 2 048 constructions de frontières, avec cibles altérées contrôlées;
- 128 calculs de compression complète à IV LIBRE confirmant les deux morceaux;
- 4 096 vrais raccordements de huit étapes qui survivent au filtre partiel;
- 4 096 raccordements aléatoires non appariés, dont 10 passent le filtre.

Les états intermédiaires sont disponibles dans ces contrôles de composant. Ils ne sont pas obtenus depuis un hash standard. Le filtre compare douze bits, avec toutes les alternatives de retenue; il peut laisser passer des candidats faux, ensuite rejetés.

## 6. Adapter les inverses locaux au raccordement

La compatibilité publiée prend la forme Q14+W6=C modulo 2^32, avec certains bits de Q14 et W6 fixés par des masques disjoints. Le nouveau composant de retenues compte et sélectionne les solutions sans énumérer les mots. Pour chaque C, la preuve donne exactement 4 096 couples parmi 2^44 couples masqués possibles.

Le compteur est contrôlé sur 12 240 équations finies dans 192 configurations. Il est aussi testé sur 256 clés de 32 bits; pour huit d'entre elles, les 4 096 couples sont tous sélectionnés et vérifiés.

Après les transferts complets indécis, huit hypothèses publiques sur le côté droit ont été exécutées sur deux vrais hashes cibles. Les 32 768 couples locaux sont propagés à travers les demi-calculs : 70 passent le filtre partiel, aucun ne raccorde les huit étapes restantes. Aucun état initial libre obtenu ne vaut l'IV standard dans cette série.

**La réduction locale ne résout donc pas la jonction complète ni les contraintes du hash standard.** Le mot de longueur et l'IV libre restent des conditions supplémentaires. Le sous-solveur R20 des rotations translatées compte zéro activation : le résultat local R22 utilise un comptage de retenues, pas ce sous-solveur.

## 7. Audit et reproduction

- 143 messages, dont vecteurs de référence et frontières multiblocs, concordent sous MD5 complet avec hashlib.
- 4 096 inversions d'étapes concordent sur des états et mots aléatoires.
- Douze témoins H31 sont contrôlés par la référence héritée, distincte du C++.
- Six petits domaines à 256 messages sont examinés exhaustivement, avec et sans solution.
- Huit contrôles des modèles complets à paramètres fixés donnent SAT pour le bon digest et UNSAT pour un digest altéré. Ce sont des tests, pas des recherches.
- La suppression volontaire des réutilisations de U modifie le digest et est détectée.
- Treize empreintes du premier gel et quatre du gel des modèles complets sont conformes.

Dans une copie reconstruite sans private_control : les trois résultats déterministes des composants sont identiques hors temps; les douze cibles réduites sont retrouvées; six requêtes MD5 complètes sont identiques; le petit témoin complet est rejoué avec succès. Les longues recherches UNKNOWN et les chronométrages ne sont pas tous rejoués.

Les vérifications restent internes au même environnement. Aucun comité extérieur, GPU, service payant, modèle téléchargé ou agent indépendant n'est revendiqué. Les lectures web sont des sources primaires, pas des consultations personnelles de chercheurs. Les échecs d'accès aux PDF et les limites de consultation sont consignés dans SOURCES.md.

## 8. Décision

La campagne établit un gain de recherche pour un problème réduit où la séparation est réellement valide. Elle reproduit et teste des composants de la piste publiée, puis constate exactement la contrainte qui réapparaît lors du transfert complet.

**L'objectif général « hash MD5 standard -> entrée » n'est pas atteint.** Il reste à obtenir une indépendance utile, une information partielle ou une autre relation qui survive aux réutilisations de U, en comptant le coût des contraintes restantes. L'absence de résultat ici ne prouve pas l'impossibilité d'une autre méthode.

Le succès réduit ne déclenche pas le succès final. Les processus de cette campagne sont terminés; aucun travail invisible n'est annoncé après livraison.
