# R28 — Chercher les variables déterminantes plutôt que les choisir arbitrairement

9 novembre 2026. Travail privé, local. Aucun contact externe ou publication.

## Résultat principal

La stratégie testée consiste à fixer un petit ensemble de bits de l'entrée, puis
à résoudre le reste par un système affine exact dans chaque branche.
Le programme découvre effectivement quatre bits déterminants d'une permutation
quadratique témoin de 128 bits et inverse 256 nouvelles sorties par 16 systèmes
linéaires chacune. **Cette fonction témoin n'est pas MD5.**

Sur le MD5 numérique complet de 128 bits d'entrée, des différences exactes
certifient qu'il faut au moins 127 bits fixés pour que **toutes** les branches
soient affines dans les bits restants. Le nombre est 999 sur le domaine d'entrée
de 1000 bits. **Cette borne ne concerne pas tous les procédés d'inversion.**
Un contre-exemple facilement inversible malgré une borne élevée est livré.

La méthode générale hash -> entrée n'est pas trouvée. R28 est une expérience
structurelle : aucune nouvelle recherche de préimage MD5 n'est comptée ni
annoncée. Les 256 réussites concernent exclusivement le contrôle synthétique.

## 1. Changement par rapport à R27

Le rapport R27 et sa preuve ont été lus. Les partitions de deux/quatre bits y
étaient arbitraires, et aucun petit ensemble rendant le problème linéaire n'était
établi. R28 mesure la possibilité de ce mécanisme AVANT de multiplier les délais
de solveurs.

Le protocole GIGA_PROMPT_R28.txt et le programme principal ont été écrits et leur
empreinte enregistrée avant l'exécution. Le candidat analyse les interactions
entre toutes les paires de bits dans une ancre publique (zéro), puis construit
un graphe. Une clique impose une borne inférieure à tout ensemble uniforme de
bits supprimant les interactions. Un absence d'arête ne prouve pas l'affinité.

## 2. Construction inverse réussie sur le contrôle

| Mesure | Résultat |
|---|---:|
| Bits inconnus du témoin | 128 |
| Observations pour construire les coefficients | 8 257 |
| Produits non linéaires dans la représentation exacte | 120 |
| Bits déterminants détectés | 4 |
| Systèmes linéaires par cible | 16 |
| Inconnues restantes par système | 124 |
| Sorties nouvelles | 256 |
| Préimages vérifiées | 256 |
| Systèmes linéaires résolus au total | 4 096 |

Les coefficients ont été figés avant le tirage des cibles. Ces cibles sont des
entiers choisis directement, sans préimage source donnée. La preuve de bijectivité
et de degré deux vient du générateur du témoin; le résolveur ne reçoit pas son
inverse. Une vérification symbolique des coefficients et une comparaison à
l'inverse spécialisé sont effectuées séparément. Il ne s'agit pas d'un aveugle
organisé par un tiers. L'algorithme de sélection et de Gauss est classique.

Préparation, construction et inversions ont pris environ 0.412 s
dans le calcul initial; les inversions seules environ 0.266 s.
Une seule exécution descriptive, sans isolation matérielle : aucun ratio contre
les meilleures méthodes spécialisées n'est déduit. La complexité du contrôle
vient de la preuve, pas d'une extrapolation des temps.

## 3. Hashes standards : résultat des certificats

Toutes les sorties sont entières. Les messages sont les octets little-endian d'un
nombre de longueur fixée. Aucun caractère décimal de ce nombre n'est haché.
Aucun bit du digest ni aucune étape n'est supprimé.

| Fonction | Bits d'entrée libres | Paires attestées non linéaires | Évaluations directes | Minimum uniforme de bits à fixer |
|---|---:|---:|---:|---:|
| MD5 | 16 | 120 / 120 | 137 | 15 |
| MD5 | 128 | 8 128 / 8 128 | 8 257 | 127 |
| MD5 | 1 000 | 499 500 / 499 500 | 500 501 | 999 |
| SHA-256 | 128 | 8 128 / 8 128 | 8 257 | 127 |
| SHA-256 | 256 | 32 640 / 32 640 | 32 897 | 255 |

Ces cinq configurations partagent certaines valeurs et sont des tests structurels,
pas des cibles d'inversion indépendantes. Le nombre de calculs directs est
550 049 au total pour ces configurations; aucun parcours de 2^128 ou 2^1000
entrées n'a été réalisé.

La portée de la dernière colonne est impérative :
« choisir des positions de l'entrée et rendre la fonction entière affine
sur CHAQUE affectation des positions choisies ».
Elle ne s'applique pas aux variables internes, aux coordonnées non linéaires,
aux branches rejetées par une déduction dépendant du hash, ni à un autre système
équivalent résolu sans linéariser le calcul direct.

## 4. Adaptation exécutée : partition adaptative sur un domaine exhaustif

Les deux domaines de 16 bits sont entièrement parcourus : 65 536 valeurs MD5 et
65 536 valeurs SHA-256. Les 1 966 080 faces à deux bits libres de chaque table
sont examinées. Aucune n'est affine.

Il en résulte qu'un arbre fixant des bits et représentant tout le domaine par
des feuilles affines doit y conserver au moins 32 768 feuilles, quel que soit
l'ordre adaptatif de ces bits. C'est une borne sur cette représentation finie,
pas sur la complexité de préimage. Le calcul des tables est explicitement exhaustif.

## 5. Contre-examen : ne pas confondre non-linéarité et difficulté

Une permutation témoin laisse 127 bits inchangés et transforme le dernier en lui
ajoutant par XOR tous les produits de paires des 127 premiers.
Elle demande 126 bits fixés pour la linéarisation uniforme, mais son inverse est
exactement la même fonction. Les 256 inversions nouvelles sont vérifiées.
Ainsi, les certificats MD5 ne peuvent être utilisés pour dire « inversion impossible ».

Un second contre-exemple, x0*x1*x2, rappelle que des sondes de degré 2 toutes
nulles à l'ancre zéro ne prouvent pas l'absence de termes supérieurs.
L'outil accepte une couverture comme preuve suffisante seulement lorsque le
modèle quadratique entier est certifié, comme pour le contrôle construit.

## 6. Audit

- Les 550 049 observations des cinq configurations sont rehashées avec une
  construction différente des octets. Toutes concordent.
- Référence scalaire distincte : 8 257 cas MD5 à 128 bits; 545 cas MD5 à 1000 bits;
  8 257 cas SHA-256 à 128 bits; 545 cas SHA-256 à 256 bits.
- Les deux tables de 65 536 valeurs sont rehashées; 3 932 160 faces sont recalculées
  par tableaux NumPy, contrairement aux boucles d'entiers du candidat.
- Le théorème de couverture est contrôlé sur 40 petites fonctions, 992 choix de
  sous-ensemble et 8 712 branches, par comparaison exhaustive indépendante.
- Les 256 inversions apprises sont rejouées et comparées à l'inverse spécialisé.
- Les 256 inversions du contre-exemple sont vérifiées par une autre formule.
- Quatre contrôles négatifs : sélecteur supprimé, observation altérée, préimage
  altérée et erreur de déduction depuis les seuls coefficients quadratiques.

Ces comptes ne sont pas des milliers de préimages MD5. Les audits réutilisent
des calculs et des domaines; leur somme n'est pas un nombre d'essais indépendants.
Ils sont réalisés sur le même hôte par le même assistant.

## 7. Ce que la boucle a appris

Le petit ensemble déterminant a été réellement détecté et utilisé lorsqu'il existe
dans le témoin. Pour le MD5 étudié, la version **uniforme par bits d'entrée**
de cette hypothèse a été écartée par un certificat. La variante adaptative a
ensuite été testée, avec une portée limitée à un domaine entièrement connu.
Le contre-exemple final interdit d'en faire un argument d'impossibilité globale.

Le résultat manquant reste un procédé **spécifique au hash cible**, une autre
famille résolvante, ou une décomposition qui exploite les variables internes
sans simplement déplacer le coût. Ces possibilités ne sont pas présentées comme
déjà réalisées et aucune n'est promise comme solution garantie.

**La fonction directe existe et est connue. Cette campagne ne fournit pas de
méthode générale efficace pour résoudre son équation inverse.**
