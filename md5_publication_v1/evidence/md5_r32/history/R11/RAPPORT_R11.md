# R11 — Bénéfice local inter-hash et essai de transfert au système complet

**Mohammed Messaoudene — 2 novembre 2026 — dossier de recherche privé**

## Décision en une phrase

Des gains mesurés existent contre un solveur générique sur des sous-problèmes exacts associés aux sept fonctions. **Aucun bénéfice réutilisable d'inversion du hash complet sur de grands domaines n'est établi.** Les inverses spécialisés explicites de référence sont plus rapides que le composant intégré dans tous les tests locaux. La condition finale demandée n'est donc pas remplie et aucune nouveauté scientifique n'est certifiée.

Le dossier apporte un logiciel commun, des comparaisons avec/sans composant, les cas négatifs, un incident corrigé et une adaptation exacte à deux inconnues. Il ne s'agit pas d'une cassure cryptographique. Les rôles de formalisation, construction, revue et audit ont été exécutés par le même assistant ; aucun comité extérieur, ressource DARPA ou calcul distant n'est invoqué.

## 1. Mission conservée

Recevoir un digest standard Y et produire un texte m tel que Hash(UTF8(m))=Y. Le sens inverse reste le but ; accélérer le hash direct ne le remplace pas. L'encodage Unicode en base 2^21 est une représentation possible des chaînes, pas une donnée secrète ou un mécanisme d'inversion. Les recherches complètes présentes portent sur les caractères ASCII @ à O : elles ne prétendent pas couvrir tous les textes Unicode.

Trois périmètres sont séparés. Une identité locale peut être vérifiée avec des états fournis. Une variante réduite peut avoir une fonction inverse exacte. Une préimage complète, elle, doit satisfaire toutes les opérations du standard et le digest entier. Seul un bénéfice comparatif réutilisable sur cette dernière tâche remplit la condition finale. Les tâches locales n'ont pas été renommées « inversion du hash » pour faire passer le critère.

Le protocole initial est conservé dans `PROTOCOL_INITIAL.txt`. Le mandat développé et adapté est `GIGA_PROMPT_R11.txt`. Le journal `LOOP_LEDGER_R11.json` relie chaque modification à un résultat observé, et non à une promesse de découverte.

## 2. Ce qui a été construit

`hash_models.py` fournit des implémentations scalaires et des graphes d'équations pour MD5, SHA-1, SHA-256, SHA-512, BLAKE2s, BLAKE2b et SHA3-256. Les opérations suivent RFC 1321, RFC 6234, RFC 7693 et la description de Keccak par ses concepteurs ; voir `SOURCES.md`. Le padding, les compteurs et le domaine SHA3 sont conservés. Les références scalaires supportent plusieurs blocs ; les recherches symboliques présentées sont limitées à un seul bloc.

`wordgraph.py` propage les égalités dans les deux sens lorsqu'il reste une seule entrée inconnue d'une addition, soustraction, rotation ou XOR. Une ligne chi entièrement connue peut être remontée avec son inverse classique. `rotation_plugin.py` reconnaît certaines sommes de rotations translatées d'une même expression. Il utilise réellement le code `rotation_inverse.py` hérité de R10, puis transmet un domaine fini exact ou valide directement une solution entièrement déterminée.

L'inverse R10 n'est donc pas attribué à toutes les architectures : pour SHA les inversions locales résultent principalement de propagations et d'identités élémentaires ; pour Keccak il s'agit d'un inverse classique de chi. Un algorithme spécialisé de comparaison est fourni pour chaque tâche. Pour MD5, ce comparateur appelle directement le sous-solveur R10. Pour les autres, il s'agit de formules inverses explicites dérivées de la spécification, sans revendication d'originalité.

## 3. Mesure locale : portée exacte avant les chiffres

| Fonction associée | Tâche effectivement mesurée |
|---|---|
| MD5 | H24 : variante à 24 mises à jour, 40 octets bruts, construction héritée |
| SHA-1 | H16 : 16 mises à jour, message de 20 octets bruts |
| SHA-256 | H16 : 16 mises à jour, message de 32 octets bruts |
| SHA-512 | H16 : 16 mises à jour, message de 64 octets bruts |
| BLAKE2s | Un mélange G ; état initial connu, deux sorties imposées |
| BLAKE2b | Un mélange G ; état initial connu, deux sorties imposées |
| SHA3-256 | Une ligne chi de 320 bits, cinq sorties de mots entièrement fournies |

Ces sept tâches ne sont **pas** sept inversions de hashes complets. En particulier, une ligne chi de 320 bits fournie n'est pas le digest SHA3-256 de 256 bits. Les sorties de la variante H16 ne sont pas des sorties SHA standard. Le mélange G de BLAKE2 n'est pas sa compression complète, et encore moins son hash.

Douze cibles par fonction ont été préparées pour confirmation, avec trois répétitions et trois méthodes : équations vers Z3 (`direct`), propagation/intégration (`propagate`) et inverse explicite (`analytic`). Cela donne **84 cibles locales distinctes et 756 évaluations**. Les trois répétitions d'une cible ne sont pas trois cibles indépendantes. L'ordre des méthodes est mélangé. L'exploration sur d'autres cibles a précédé le gel du candidat ; le correctif d'export SMT a ensuite été appliqué et les résultats positifs rejoués.

### Résultats de confirmation

Durées médianes en millisecondes. L'accélération est la médiane des rapports appariés, et non le quotient des deux médianes. Les intervalles à 95 % rééchantillonnent les cibles, pas les répétitions d'une même cible.

| Fonction | Succès générique | Générique ms | Intégré ms | Spécialisé ms | Rapport apparié générique/intégré [IC] |
|---|---:|---:|---:|---:|---|
| MD5 | 36/36 | 17.7512 | 0.2014 | 0.0752 | 102.17× [87.33 ; 137.91] |
| SHA-1 | 36/36 | 72.5703 | 0.9428 | 0.0396 | 75.39× [62.24 ; 101.03] |
| SHA-256 | 0/36 | 644.8190 | 2.5278 | 0.1504 | Non calculé : générique censuré |
| SHA-512 | 0/36 | 639.9304 | 2.6999 | 0.1251 | Non calculé : générique censuré |
| BLAKE2s | 36/36 | 3.7101 | 0.1447 | 0.0054 | 25.56× [19.08 ; 34.82] |
| BLAKE2b | 36/36 | 4.4067 | 0.1281 | 0.0051 | 36.18× [29.63 ; 49.06] |
| SHA3-256 | 36/36 | 5.3782 | 0.1399 | 0.0056 | 39.97× [34.86 ; 50.38] |

La méthode intégrée et l'inverse explicite réussissent **36/36 évaluations pour chacune des sept tâches**, soit les douze cibles à chacune des trois répétitions. SHA-256 et SHA-512 génériques ne concluent pas avec le paramètre de délai de 600 ms. Ce temps limite n'est pas une durée de résolution : aucun multiplicateur d'accélération n'est calculé pour ces deux lignes.

**Interprétation : gain d'intégration contre la formulation générique retenue, pas record ni avantage contre la meilleure méthode spécialisée.** Les routines spécialisées explicites sont plus rapides pour chaque tâche. Les grands facteurs comprennent le coût de création/parsing et de lancement d'un solveur général face à une résolution qui peut éviter cet appel ; ils ne sont pas une réduction mesurée de la complexité cryptographique.

### Limites du chronométrage

Les durées incluent la construction du graphe utile, la propagation, la traduction SMT et les appels au solveur lorsqu'ils existent. Les imports partagés et l'initialisation commune de la bibliothèque native sont exclus. **Le rehash indépendant final est effectué mais hors du segment chronométré des essais locaux et complets.** Certains contrôles internes du graphe sont, eux, effectués dans ce segment. Le protocole initial prévoyait un coût incluant tous les contrôles : cette mesure réelle, plus étroite, est une déviation documentée. Elle ne doit pas être rebaptisée coût complet de production. Les tests sont sur le même hôte, sans isolation matérielle ni reproduction externe, et ne constituent pas un benchmark des meilleurs solveurs du domaine.

Les références explicites et les propagations locales reposent sur les mêmes identités de spécification. L'intérêt mesuré est celui d'un logiciel de contraintes sachant les appliquer, non la découverte de ces identités.

## 4. Une adaptation à deux inconnues réellement exécutée

Le sous-solveur R10 demande des translations connues. Une adaptation traite un cas plus large : deux inconnues x et c partagent leur somme u=x+c. Les contraintes examinées sont

    F(x+c)=T ; x+2c=V, modulo 2^w,

avec F une somme de rotations translatées dont les différences de translation sont connues. Pour chaque racine u de F(u)=T :

    c=V-u ; x=2u-V, modulo 2^w.

Cette substitution donne une bijection entre les racines de F et les paires solutions. Ni x ni c n'est fourni au programme. La relation auxiliaire x+2c=V fait partie du problème synthétique déclaré ; elle n'est pas tirée gratuitement d'un hash. La démonstration est dans `DERIVATIONS_R11.md`.

Huit cibles de 32 bits et huit de 64 bits sont choisies avant la résolution, avec trois répétitions. Il existe des instances sans solution. Les modes générique, intégré et spécialisé concordent sur SAT/UNSAT et sur les témoins. Le rapport apparié médian générique/intégré est **2,86× sur 32 bits** (IC cible 1,12–4,41) et **7,25× sur 64 bits** (4,57–11,24). La référence spécialisée est encore plus rapide. L'audit exhaustif sur huit petites configurations contrôle **10 880 paires (T,V)** contre l'énumération de toutes les paires (x,c).

Ce résultat répond partiellement à la question « peut-on garder plusieurs valeurs inconnues ? » : oui dans cette structure couplée. Il n'établit pas que cette structure se retrouve avec des frontières disponibles dans les sept hashes complets. C'est une équation synthétique, pas une préimage cryptographique ni une nouveauté certifiée.

## 5. Le transfert aux hashes complets a été exécuté

Les programmes de recherche ne lisent que les fichiers publics de cibles, leurs longueurs et l'alphabet. Les messages sources de contrôle sont dans des fichiers distincts, non chargés par les fonctions de résolution. Cela n'est pas une évaluation aveugle par un tiers : le dossier est produit dans le même environnement. Les cibles de recherche sont générées à partir de messages compatibles, donc leur existence est garantie sans en donner la valeur au solveur.

Les comparaisons couvrent sept cibles par fonction dans le lot corrigé, puis une nouvelle cible de 32 caractères @..O pour chacune, soit **2^128 textes possibles par cible de ce dernier lot**. Une égalité exacte au digest standard entier est imposée. Aucune trace interne ni réponse préparée n'est transmise au solveur. Les variantes qfbv et d'encodage compact ne portent que sur un sous-ensemble exploratoire annoncé.

| Fonction | Appels achevés | Cibles distinctes | SAT | UNKNOWN | Activation du sous-solveur R10 |
|---|---:|---:|---:|---:|---:|
| MD5 | 20 | 8 | 0 | 20 | 0 |
| SHA-1 | 16 | 8 | 4 | 12 | 0 |
| SHA-256 | 20 | 8 | 0 | 20 | 0 |
| SHA-512 | 16 | 8 | 0 | 16 | 0 |
| BLAKE2s | 16 | 8 | 0 | 16 | 0 |
| BLAKE2b | 16 | 8 | 0 | 16 | 0 |
| SHA3-256 | 20 | 8 | 0 | 20 | 0 |

Total : **124 appels achevés sur 56 cibles distinctes ; 4 SAT et 120 UNKNOWN.** Les quatre SAT correspondent à **trois cibles SHA-1 différentes**, toutes dans le domaine de seize textes d'un caractère. E a été retrouvé par les deux modes ; N et F par la propagation. Les témoins sont rehashés par hashlib et par la référence scalaire.

| SHA-1 cible | Texte | Mode |
|---|---|---|
| b51a60734da64be0e618bacbea2865a8a7dcd669 | N | Propagation |
| e0184adedf913b076626646d3f52c3b49c39ad6d | E | Direct et propagation |
| e69f20e9f683920d3fb4329abd951e878b1f9372 | F | Propagation |

Cela ne démontre aucun avantage d'inversion sur de grands domaines. Une recherche exhaustive sur seize possibilités est un contrôle trivial ; ces témoins ne constituent pas une avancée cryptanalytique. Aucune autre préimage complète n'est obtenue.

Les budgets de solveur sont 800 ms pour les sondes principales, 1 500 ms pour les alternatives exploratoires qfbv/encodage compact, et 4 000 ms pour les quatorze essais du lot 2^128. La durée totale dépasse parfois ce paramètre à cause de construction, parsing et interruption différée. **Ces budgets sont courts : les UNKNOWN ne réfutent aucune méthode générale et ne constituent pas des preuves d'impossibilité.** Le mode qfbv n'est pas une optimisation exhaustive de Z3 ni une comparaison avec tous les moteurs disponibles dans la littérature.

Le constat structurel principal est **zéro activation du sous-solveur de rotations dans les graphes complets de cette campagne**. Les frontières de sortie nécessaires et les translations numériques connues ne sont pas disponibles sous la forme reconnue. Cela concerne cet extracteur et ces graphes, pas toutes les transformations algébriques imaginables. Augmenter le temps de Z3 seul ne démontrerait pas l'apport de ce composant, puisqu'il n'y intervient pas.

## 6. Incident découvert et corrigé

Une première version de l'export SMT supprimait à tort l'équation définissant une sortie connue, même lorsque ses entrées restaient inconnues. Le système était alors relâché. Le contrôle obligatoire de chaque témoin sur le graphe original a détecté de fausses réponses ; elles ont été rejetées. Un témoin accidentellement correct issu de ce modèle a aussi été retiré des preuves valides. Les fichiers, requêtes et traces concernés sont dans `incidents/dropped_equation` ; ils sont exclus de `SUMMARY.json`.

La correction conserve l'équation lorsque les entrées sont inconnues. Un test minimal d'une somme contradictoire et **28 contrôles complets à message fixé** (vrai/faux hash, deux modes, sept fonctions) passent. Ces contrôles à données fixées vérifient le modèle, pas une capacité d'inversion. Un nouveau lot de cibles indépendant de l'ancien a été préparé après la correction. Les recherches complètes rapportées plus haut proviennent de ce lot et du lot supplémentaire 2^128. Les succès locaux ont été rejoués après correction.

Une commande groupée a également atteint une limite murale. Les résultats déjà sauvegardés ont été conservés ; les appels restants ont été repris. Une interruption sans résultat n'est pas ajoutée aux appels achevés ni transformée en UNSAT. Voir `incidents/full_batch_timeout.txt`.

## 7. Vérification et reproduction

L'audit final refait **39 comparaisons scalaires avec hashlib par fonction**, soit 273 vérifications incluant des frontières de blocs, plusieurs blocs et des textes multilingues. L'audit initial portait déjà sur un ensemble comparable : on ne cumule pas artificiellement ces répétitions comme des messages indépendants. Les graphes symboliques et les exportations SMT sont contrôlés séparément.

Les **84 cibles locales** sont rejouées depuis le code et comparées aux réponses déterministes enregistrées. Empreinte du reçu déterministe :

    231c3493693fb3f92429a5ceaebdee018a324ebbe12767ff26beafff6159bc2d

Une copie du code et des données dans un répertoire temporaire séparé a rejoué la préparation, l’audit et la synthèse. Les résultats d’audit concordent hors chronométrage, et `SUMMARY.json` est identique octet pour octet. Le reçu est `REPRODUCTION_R11.json`. Les quatre enregistrements SAT complets sont rehashés, sans prétendre que toutes les recherches longues ont été rejouées. Le cas défavorable hérité à grand PGCD retrouve **54 385 racines et 65 537 candidats vérifiés** : il reste un contre-exemple à un coût uniformément constant.

Les identités réduites et les contrôles de mélange sont documentés dans `local_identity_audit.json`. Ils ne sont pas ajoutés au nombre de préimages de hashes complets. Aucun témoin réduit SHA de ces contrôles n'est présenté comme texte UTF-8 valide ou préimage du standard complet. L'audit est interne ; aucun certificat de solveur n'a été validé par un second prouveur.

## 8. Ce qui peut rapprocher du but final

Le prochain changement utile n'est pas « davantage de tours de dialogue ». Il consiste à rendre le raisonnement inverse **relationnel** : transmettre des égalités et des domaines entre inconnues, sans exiger que toutes les autres valeurs soient déjà des constantes. Le cas u=x+c montre un mécanisme simple, pas encore son extraction automatique dans un hash.

Une branche suivante doit d'abord trouver un motif admissible dans un vrai graphe complet, prouver son équivalence, garder les frontières symboliques et compter les activations. Elle doit ensuite montrer par ablation que ce composant réduit effectivement le travail du système global. La méthode ne peut recevoir un état interne supplémentaire, remplacer XOR par addition, changer la sortie, supprimer le padding ou utiliser le message de contrôle. Une activation non nulle n'est encore qu'un prérequis ; il faut ensuite un gain réutilisable sur des cibles nouvelles et une référence convenable.

Le mandat adapté `NEXT_PROMPT_R12.txt` fixe cette cible et ses contrôles. Ce mandat est préparé, pas exécuté comme une campagne R12. Le calcul de la présente livraison est terminé ; aucun processus de recherche ne continue en arrière-plan.

## 9. Conclusion

**Intégration locale : positive contre le solveur générique dans les sept tâches définies. Supériorité sur les références spécialisées : non. Bénéfice réutilisable de préimage sur les hashes complets : non établi pour chacune des sept fonctions. Nouveauté scientifique : non établie.**

Ces résultats ne donnent pas une raison de déclarer l'objectif impossible. Ils donnent une frontière expérimentale précise : les inverses locaux disponibles sont utiles lorsque leurs données sont présentes ; l'obtention de ces données sous forme de relations entre inconnues reste à résoudre dans les systèmes complets.
