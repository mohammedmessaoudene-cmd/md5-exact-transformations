# R20 — Préimages locales compactes : nouveau calcul, transfert MD5 non concluant

**Mohammed Messaoudene — 5 novembre 2026 — recherche privée, non publiée**

## Résultat principal

Une nouvelle branche a été exécutée. Le résultat positif est un inverse exact
MULTIVALUÉ pour une classe de sous-fonctions numériques : deux rotations avec
deux translations connues. Au lieu de lister chaque racine, il les représente
par au plus huit progressions arithmétiques munies de filtres modulaires. Il peut
compter les racines ou en extraire une de rang choisi sans parcourir toute la liste.

**Aucune préimage nouvelle de MD5 complet n'a été obtenue.** Les 14 résolutions
achevées sur 4 cibles restent UNKNOWN. Une tentative interrompue est séparée.
Le théorème local, la réduction de mémoire et les temps locaux ne satisfont donc
pas la condition finale d'inversion générale.

## 1. Ce qui a réellement changé

La reconstruction directe est déjà correcte, selon les fichiers lus. La campagne
ne recommence pas cette identification et ne prétend pas que l'existence d'une
fonction directe résout l'équation inverse.

R10 matérialisait les racines des sommes de rotations translatées. R20 examine une
classe plus étroite (DEUX termes), mais change le type de résultat : la description
compacte de toutes les solutions. Il ne stocke ni table de hashes ni liste générale
d'antécédents. Cette nouvelle description ne suppose pas que l'antécédent est unique.

Le protocole a été écrit avant les expériences. La première formulation complète
ayant dépassé ses délais, une formulation à vecteurs de largeur étendue a également
été testée, puis comparée plus longuement à la référence directe.

## 2. Résultat algébrique local

Pour une largeur w, M=2^w, des constantes c,d et des rotations a,b, le programme résout

    ROL_a((z+c) mod M)+ROL_b((z+d) mod M)=T mod M.

Il réduit d'abord z+ROL_s(z)=T à une équation diophantienne sur les parties haute et
basse du mot. Le cas général conserve les reports liés au changement de rotation
et ajoute une inégalité modulaire. Les comptes s'obtiennent par sommes de parties
entières et l'algorithme d'Euclide. Ces outils sont classiques; la nouveauté
bibliographique de leur combinaison particulière n'est pas établie.

Les constantes ET la cible T sont données à ce sous-solveur numérique. Dans MD5
complet, certaines de ces frontières sont encore inconnues. La représentation
symbolique de la même identité ne les rend pas connues.

### Exemple sans énumération de milliards de racines

Pour z+ROL32(z)=2^32 modulo 2^64, l'ensemble exact est

    z=2^32 + j(2^32-1),  1<=j<=2^32-1.

Il contient exactement **4 294 967 295 racines**. Le reçu de la famille générale
occupe 411 octets JSON dans cet exemple. Une liste
compactée à huit octets par racine exigerait au moins
34,359,738,360 octets. Cette liste n'a pas été produite.

La justification de ce nombre est algébrique et recoupée par une formule spéciale
indépendante. Quelques racines sont également vérifiées. Il ne s'agit pas d'un
audit individuel de quatre milliards de racines ni d'une préimage de MD5.

## 3. Contrôles de correction exécutés

- 118,792 équations de cible contrôlées exhaustivement dans
  4,884 configurations finies de largeurs 1 à 10. Toutes les
  configurations sont couvertes pour les largeurs 1 à 4; au-delà, 24 configurations
  sont tirées par largeur, et toutes leurs sorties/racines sont contrôlées.
- 1,000 cas à 32/64 bits comparés intégralement à
  l'ancien sous-solveur, avec PGCD<=4096; 34 tirages hors
  de cette condition sont exclus et comptés.
- 1,200 autres cas, sans restriction de PGCD, à 32,64,128,256
  bits : racine préparée vérifiée et racines de rang 0,médian,dernier contrôlées.
  Ce contrôle échantillonné ne remplace pas la preuve de couverture générale.
- Deux mutants détectés : suppression d'un report et suppression d'un filtre.

Les domaines partagent des paramètres et des sorties : ces chiffres ne sont pas
autant d'expériences statistiquement indépendantes.

## 4. Les mesures locales ne prouvent pas un gain général

Neuf répétitions descriptives, un seul hôte, imports exclus. Le travail mesuré
est **compter** les racines; leur matérialisation n'est pas exigée du candidat.

| Cas | Ancien programme : liste puis compte | Nouveau : construction puis compte | Formule spécialisée de contrôle |
|---|---:|---:|---:|
| 32 bits, 54 385 racines | 46.9201 ms | 0.01425 ms | 0.000512 ms |
| Rotations 12/17, une racine | 0.00778 ms | 0.01247 ms | Non utilisée |
| 64 bits, 4 294 967 295 racines | Non exécuté | 0.01601 ms | 0.000527 ms |

Le candidat évite clairement un coût de liste quand les racines sont nombreuses.
Mais la formule spéciale est encore plus rapide dans les exemples qui la permettent.
Sur le cas de rotations utilisées dans la construction MD5, le nouveau programme
est plus lent que l'ancien. Aucun facteur de cette table n'est attribué au hash
complet, ni annoncé comme un gain contre la meilleure méthode connue.

## 5. Essais sur MD5 complet

La famille cyclique de R9 est reprise et ses quatre contrôles restent inconnus.
Elle produit de véritables messages de 40 octets et conserve 64 mises à jour,
les 128 bits du digest, le remplissage, l'état initial et toutes les réutilisations.
Le dernier octet est non nul pour que l'entrée soit l'entier canonique minimal
correspondant. La grande famille contient 255*2^120 entiers distincts.

Le modèle direct, le modèle à indices de progressions et le modèle à vecteurs de
38 bits imposent la même relation. Les bornes et reports sont conservés. Le modèle
compact symbolique ne fait pas fonctionner le compteur euclidien comme un oracle
connaissant une frontière cachée : son T reste une inconnue du système complet.

Après gel des sources, quatre cibles ont été produites : deux dans une sous-famille
à au plus 256 choix publics, deux dans la grande famille. Les originaux sont dans
private_control. Le résolveur ne lit que les cibles publiques et les restrictions;
un garde applicatif bloque la lecture des originaux (ce n'est pas une sandbox).

**Douze recherches initiales** (quatre cibles, trois formulations) ont un paramètre
de délai de 4 secondes. Toutes restent UNKNOWN. **Deux prolongations** sur la même
grande cible comparent direct et vecteurs étendus avec 15 secondes moteur : UNKNOWN.
Les temps réels dépassent parfois le paramètre de délai; ils sont enregistrés.
La prolongation additionnelle à 25 secondes n'a pas rendu de reçu avant le plafond
externe de la commande. Elle est INTERRUPTED, pas un résultat UNSAT ou SAT.

**Résultat : 14 appels achevés, 4 cibles distinctes, zéro préimage.** Aucune cible
SHA-256 n'a été résolue ou testée dans cette campagne. Une absence de conclusion
en quelques secondes n'est ni une preuve d'inexistence ni une estimation de la
complexité minimale de MD5. Aucun avantage de coût global n'est établi.

## 6. Contrôles du modèle et reproduction

512 messages de la famille ont leur MD5 vérifié par le scalaire et hashlib, puis
par le calcul numérique hérité. Six requêtes à contrôles fixés (trois formulations,
vrai/faux hash) donnent les verdicts attendus. Elles vérifient la traduction, pas
une capacité de retrouver les contrôles inconnus.

Une copie distincte sans les originaux privés régénère quatre fichiers de résultats
locaux octet pour octet, reconstruit douze requêtes à l'identique et refait les
512 comparaisons ainsi que les six contrôles fixés. Les longs appels UNKNOWN et
les chronométrages ne sont pas tous rejoués. Ce travail reste interne, sur le même
hôte, avec un seul moteur SMT. Aucun comité extérieur ni sous-agent invisible n'est
revendiqué.

## 7. Décision

Le résultat local est une représentation constructive et compacte des ensembles
de racines, pas une liste exhaustive ni une nouvelle définition du calcul direct.
Son utilisation symbolique dans MD5 complet a été testée. **Elle n'a pas rendu
l'inversion complète efficace dans les essais achevés.**

La difficulté restante est le couplage : déterminer les frontières inconnues et
sélectionner des solutions locales compatibles dans toutes les étapes. La nouvelle
compression ne démontre pas que cette sélection devient plus facile. La conclusion
est locale et non victorieuse; aucune impossibilité générale n'est déduite.

Les sources, le protocole, l'adaptation, les contre-exemples et les reçus sont
conservés. Aucun processus de recherche ne poursuit son exécution après livraison.
