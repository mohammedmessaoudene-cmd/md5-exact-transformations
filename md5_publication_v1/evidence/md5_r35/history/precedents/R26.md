# MD5 — Éliminer les états puis chercher l'entrée

9 novembre 2026. Exécution locale privée. Aucune publication ni aucun contact externe.

## Résultat principal

**L'élimination symbolique des états intermédiaires est réalisée ; une méthode générale efficace de récupération de l'entrée n'est pas obtenue.** Le programme reçoit un digest MD5 complet et une longueur publique. Il construit une équation exacte dont la seule inconnue déclarée est l'entier x. Il a retrouvé trois nouvelles préimages d'un octet. Les autres cibles sont restées indécises dans leurs budgets.

Ce résultat est une construction et une vérification de l'étape demandée, pas une invention annoncée et pas une progression quantifiée vers une cassure de MD5. Les longues campagnes antérieures ne sont pas réexécutées ni créditées comme nouvelles preuves. Leurs conventions et modules de référence ont été repris avec empreintes.

## 1. L'équation construite

Fixer L octets publics et 0 <= x < 256^L. Le message contient les chiffres de x en base 256, poids faible d'abord. Son écriture décimale n'est pas hachée. Le digest cible Y contient ses 128 bits standards.

Pour un seul bloc, on soustrait l'état initial du digest, mot par mot, puis on exprime les 64 étapes à l'envers avec les mots du message encore écrits comme des fonctions de x. L'état ainsi reconstruit doit être exactement l'état initial. Pour plusieurs blocs, les états de chaînage antérieurs restent des expressions de x, et non des constantes fournies.

La condition équivalente peut s'écrire R_Y(x)=somme_i(B_i(x;Y)-h_i(x))²=0 sur les entiers ordinaires. Le programme utilise un test équivalent par OR des quatre différences XOR. Cette agrégation ne retire aucun bit du digest.

Tous les états nommés dans la formule éliminée sont des expressions définies, pas des inconnues indépendantes. L'export ne déclare qu'un entier binaire x. **Une seule déclaration de 128 bits représente toujours 128 bits inconnus.** La résolution peut donc rester difficile ; l'élimination n'a pas produit une formule autonome x=G(Y).

La preuve complète, les constantes, les conventions et la gestion du chaînage sont dans FORMULE_ET_PREUVE.md. L'implémentation accepte 1 à 125 octets, avec tous les blocs requis. Les cas de 125 octets possèdent trois blocs remplis et 192 mises à jour, pas seulement 64.

## 2. Boucle réellement exécutée

1. Lecture de la composition numérique antérieure et des limites de la compatibilité locale.
2. Construction de trois modèles équivalents : états explicites, expressions directes éliminées, expressions depuis la cible.
3. Contrôles à entrée fixée, vrai et faux digest, et comparaison numérique séparée.
4. Exploration d'un hash connu d'un octet : seule la version arrière retrouve la valeur dans les budgets essayés. Ce contrôle n'est pas une cible nouvelle.
5. Gel des sources puis génération de six nouvelles cibles. La version arrière est testée sur toutes ; les deux autres formes sont comparées sur certains petits cas. Une prolongation à 30 secondes est exécutée sur le cas de deux octets.
6. Comme la formulation compacte ne résout pas les grands cas, ajout progressif de bits de la condition de compatibilité ; chaque proposition est rehashée sous MD5 complet.
7. Correction d'une erreur détectée dans le prototype de raffinement, audit de la version correcte, nouveau gel, puis quatre nouvelles cibles réservées.
8. Rejeu des trois préimages nouvelles et reconstruction des six équations finales depuis une copie sans fichiers d'originaux.

La comparaison est incomplète comme benchmark : toutes les méthodes ne sont pas évaluées sur toutes les cibles. Aucun avantage statistique ni matériel n'est déduit de ces séries.

## 3. Recherches sur les nouvelles cibles

| Longueur en octets, publique | Bits d'entrée inconnus | Cibles nouvelles distinctes | Préimages vérifiées par le candidat |
|---:|---:|---:|---:|
| 1 | 8 | 3 | 3 |
| 2 | 16 | 2 | 0 |
| 4 | 32 | 1 | 0 |
| 16 | 128 | 2 | 0 |
| 125 | 1000 | 2 | 0 |

La première série et la réserve de raffinement utilisent des cibles distinctes. Les messages sources sont conservés séparément. Le programme de résolution ne les lit pas ; il ne reçoit que le hash, la longueur et les paramètres publics. C'est une séparation locale, pas une évaluation organisée par un tiers.

Les réussites sont :

| Sortie entière Y | Entrée retrouvée x | Domaine public |
|---:|---:|---|
| 235660090126855148779834641350377472050 | 95 | 0..255, un octet |
| 275096988647441466823247901804999805855 | 158 | 0..255, un octet |
| 65574049035383771740390701080951269524 | 230 | 0..255, un octet |

Les trois empreintes complètes correspondent exactement. Une quatrième vérification positive, x=1, est un contrôle exploratoire connu et n'est pas comptée parmi les nouvelles cibles.

Il n'y a aucun succès candidat sur les sept autres nouvelles cibles. Les deux origines de deux octets ont été retrouvées ultérieurement par une référence explicitement exhaustive ; ces résultats ne sont pas attribués au candidat.

## 4. Comptes sans mélanger les catégories

- 13 appels complets achevés du solveur : 3 SAT vérifiés (dont le contrôle x=1), 10 UNKNOWN. Ces appels comprennent des réutilisations de cibles et une prolongation.
- 6 exécutions du raffinement, 9 appels internes : 1 exécution termine avec une préimage vérifiée et 5 restent UNKNOWN. Trois candidats intermédiaires satisfaisaient le modèle relâché mais pas MD5 complet : tous ont été rejetés.
- Les deux séries couvrent 10 cibles nouvelles distinctes ; 3 sont résolues, toutes dans des domaines de 256 possibilités.
- Le prototype interrompu par une assertion n'est pas compté comme une exécution achevée. La commande interrompue par une limite externe est également documentée séparément.

Les budgets complets étaient de 6 à 10 secondes, puis 30 secondes pour une prolongation. Le raffinement utilise 4 secondes par appel interne et une limite globale annoncée. La construction, le parsing et l'interruption peuvent ajouter du temps. Aucun UNKNOWN n'est remplacé par un verdict d'impossibilité.

## 5. Référence de coût

La version arrière a retrouvé 95 et 158 en environ 4,44 s et 1,63 s, construction et vérification incluses. La réserve adaptative a retrouvé 230 en environ 1,77 s. Une simple boucle Python utilisant hashlib parcourt les 256 valeurs du même petit domaine en environ 0,12 ms sur cet hôte.

La référence parcourt aussi les domaines de deux octets, en environ 31,7 ms pour 65 536 valeurs. Elle établit l'existence d'une préimage unique dans chaque petit domaine ; ce n'est pas une attaque attribuée à notre méthode. Trois répétitions descriptives ont été enregistrées. Il n'y a pas d'isolation matérielle ni de comparaison avec tous les solveurs possibles.

**Aucun avantage d'inversion n'est démontré.** Les succès sur un octet ne répondent pas à l'objectif général.

## 6. Audit

- 260 messages de longueurs variées sont comparés via hashlib, la référence scalaire et la référence numérique héritée. Frontières de remplissage et plusieurs blocs inclus.
- 48 contrôles SMT à entrée fixée : vrai digest accepté, digest altéré rejeté, dans les trois formulations et huit longueurs. Ce ne sont pas des préimages découvertes.
- 70 comparaisons symboliques/numériques du résidu sur cinq orientations et sept longueurs, avec le résidu exact puis un bit modifié.
- 512 résidus de vrais messages sont nuls ; les 512 résidus pour des cibles altérées sont non nuls.
- Les quatre reçus positifs (trois nouveaux plus un contrôle connu) sont recalculés avec hashlib et le MD5 entièrement arithmétique.
- Les trois candidats partiels rejetés sont vérifiés contre leur masque de résidu puis contre MD5 complet.
- L'audit exhaustif effectue 395 520 évaluations hashlib, sur cinq petits domaines, avec trois répétitions. Ces calculs arrivent après les recherches et ne leur fournissent aucune réponse.

Les trois nouvelles recherches positives sont rejouées depuis une copie sans private_control, avec les mêmes préimages. Les six requêtes principales sont reconstruites avec les mêmes empreintes. Les recherches longues UNKNOWN ne sont pas toutes relancées. Même hôte et même moteur libz3 : aucune revue externe n'est simulée.

## 7. Incident mathématiquement instructif

Une première branche supposait que vérifier certains bits du résidu arrière revenait à vérifier les mêmes bits du digest. C'est faux : seule la nullité COMPLETE des deux résidus est équivalente. Une assertion a détecté cette confusion ; l'essai a été arrêté et son code conservé. La version correcte calcule les bits de sa propre équation de compatibilité, puis vérifie séparément tous les bits du vrai hash. Les 70 comparaisons symboliques/numériques ont été ajoutées après cette correction.

Une tentative d'installation de moteurs supplémentaires a échoué au DNS. Le moteur réellement utilisé est libz3 4.13.3.0 déjà présent. Aucun GPU, agent extérieur ou service payant n'est revendiqué. Voir INCIDENTS.json et ENVIRONMENT.json.

## Conclusion

La proposition « écrire les sous-fonctions, les composer, éliminer les états » a été mise en œuvre dans une équation exacte ne laissant que x comme inconnue déclarée. Les tests distinguent clairement cette élimination de l'obtention d'un inverse efficace.

**La méthode générale hash -> entrée n'est pas obtenue.** Le résultat ne démontre pas qu'elle est impossible. Il ne justifie pas non plus une promesse que davantage de reformulations suffiront. Aucune activité ne se poursuit après la livraison.
