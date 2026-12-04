# Recherche MD5 R4 — texte entier, fonctions locales et composition

**Mohammed Messaoudene — 1er novembre 2026 — dossier privé**

## Résultat en quelques phrases

Une nouvelle relation exacte a été trouvée dans les expériences : pour les textes
de quatre caractères choisis dans l'alphabet précis `@ABCDEFGHIJKLMNO`, les deux premiers registres B calculés par
MD5 se séparent en somme de deux fonctions de morceaux de deux caractères.
511 textes permettent de construire les fonctions ; les 65025 autres textes du
domaine satisfont exactement la relation. L'état complet après deux étapes est
reconstruit, pas seulement un bit. Une requête formelle et son rejeu confirment
l'identité de B2 dans le modèle de bits.

Cette identité locale n'est pas une simplification générale des 64 étapes. Elle
échoue déjà lorsqu'on l'étend directement à quatre étapes, et ne donne aucune
prédiction exacte du digest complet sur les 65025 points supplémentaires. Intégrée
au calcul complet par deux tables de 4096 octets au total, elle ne donne pas de
gain de vitesse établi face aux références C également spécialisées.

**Verdict : résultat local exact ; nouvelle fonction globale simplifiée non établie.**
La mission n'est pas déclarée impossible ni achevée. La nouveauté scientifique de
l'identité locale n'a pas été établie par une recherche exhaustive d'antériorité.

## 1. L'idée du nombre représentant toute la chaîne est conservée

Chaque valeur scalaire Unicode devient un chiffre dans la base B=2^21=2097152 :

    X = B^n + c_0 B^(n−1) + … + c_(n−1).

Il s'agit d'un seul nombre pour tout le texte. Le chiffre initial 1 préserve la
longueur et les caractères U+0000 initiaux. La conversion est réversible par
simple division avec reste. Les caractères français, arabes, chinois et les
emoji ne sont pas remplacés par un alphabet limité. L'encodage ne calcule aucun
hash et ne consulte aucune table de digests. Le texte est ensuite représenté en
UTF-8 pour le calcul MD5, conformément aux conventions explicites du projet [S1,S2].

Pour `abc`, les chiffres sont 97,98,99 et :

    X_unicode = 9223798647571873891
    X_UTF8    = 23159395
    MD5       = 900150983cd24fb0d6963f7d28e17f72
    Y         = 191415658344158766168031473277922803570

Les deux nombres d'entrée sont différents parce que leurs bases sont différentes,
mais ils décrivent le même texte. La fonction restitue donc le même digest. Elle
ne hache pas par erreur les chiffres décimaux du nombre X.

Le programme `src/fonction_complete.py` fournit cette interface. Il calcule le
MD5 complet avec un chemin spécialisé pour le petit domaine local et le calcul
standard pour les autres textes. Ce fonctionnement exact n'est pas une nouvelle
formule globale plus simple : la plupart du calcul connu demeure nécessaire.

## 2. Une relation d'assemblage exacte sur deux étapes

Écrire un texte comme p suivi de q, avec deux caractères dans chaque morceau.
Appelons g2(pq) le registre B après deux étapes de MD5. Sur l'alphabet annoncé :

    g2(pq) = g2(p@@) + g2(@@q) − g2(@@@@)   modulo 2^32.

Les 256 valeurs du premier morceau et les 256 valeurs du deuxième suffisent.
Le texte `@@@@` appartient aux deux ensembles : il y a donc 511 textes distincts
de construction. Toutes les 65025 combinaisons restantes sont exactes. La même
relation vaut pour B1. Après deux étapes, l'état est (C0,B2,B1,B0), ce qui permet
de poursuivre le vrai calcul sans fournir gratuitement un état caché.

**Portée importante :** le modèle a été choisi après exploration des rangs du
même domaine. Les 65025 points sont hors construction des tables mais ne sont
pas une réserve aveugle. Il s'agit d'une identité établie par énumération complète,
également vérifiée par un solveur, et non d'une estimation statistique de succès.

La loi a été éprouvée au-delà de ses deux étapes :

| Cible | Points exacts parmi les 65025 hors construction |
|---|---:|
| Registre B après 1 étape | 65025 |
| Registre B après 2 étapes | 65025 |
| Registre B après 4 étapes | 717 |
| Registre B après 8 étapes | 0 |
| Registre B après 16, 32 ou 64 étapes | 0 pour chacune |
| Digest entier, avec addition modulo 2^128 | 0 |

Les lignes de registres concernent une quantité interne de 32 bits ; la dernière
ligne concerne le digest complet de 128 bits. Ces cibles ne sont pas interchangeables.
Les données et contre-exemples sont dans `results/local_composition.json`.

## 3. Intégration au calcul complet : le coût n'a pas disparu

Pour obtenir B1 et B2, deux tables de 256 entrées à deux mots de 32 bits sont
utilisées : 4096 octets en représentation compacte. Elles sont construites par
511 messages, sans lire les autres valeurs du domaine. Le candidat reprend ensuite
les 62 étapes restantes et effectue l'addition finale et la sortie du digest.

Les deux variantes C, avec et sans tables, ont été compilées par GCC et Clang,
puis comparées à toutes les 65536 sorties exactes. Aucun désaccord. La référence
est elle aussi spécialisée à la même longueur et au même alphabet, et utilise
les formes logiques optimisées ; le candidat ne bénéficie pas seul des constantes.

Les mesures initiales portent sur 31 répétitions appariées par compilateur, avec
ordre mélangé et contrôle des résultats. Le rapport temps-référence/temps-candidat
médian vaut 0,9951 avec GCC et 0,9974 avec Clang. Les intervalles bootstrap incluent
1. Il n'y a donc pas d'avantage établi. Les petites différences changent avec les
réexécutions, ce qui interdit d'en déduire une accélération robuste.

Le code de la fonction seule mesure 1634 contre 1633 octets avec GCC, et 1749
contre 1735 avec Clang, mais le candidat ajoute sa table de 4096 octets. Compter
seulement les quelques octets de code économisés serait trompeur. Ces mesures
concernent un noyau à entrée indexée, cache chaud, un seul hôte ; décodage du texte
et sérialisation sont exclus de façon identique pour les deux variantes. Aucune
supériorité face à toutes les implémentations MD5 n'est prétendue.

## 4. Quatre représentations, 24 modèles rationnels exacts

Les essais ne se limitent plus aux polynômes simples. Des fractions P(X)/Q(X)
sont ajustées en arithmétique exacte dans le corps premier p=2^521−1. Les degrés
étudiés sont 1,2,4,8,16,32 pour chacun de quatre encodages : UTF-8 big-endian,
Unicode direct en base 2^21, UTF-8 little-endian et code Gray du nombre UTF-8.

Chaque degré d utilise 2d+1 points de construction. Les 24 modèles reproduisent
tous leurs points de construction ; chacun prédit correctement zéro digest entier
sur les 1024 textes supplémentaires. Les mêmes textes sont utilisés pour comparer
les représentations : ces 24 essais ne sont pas des jeux indépendants.

Les systèmes linéaires ont le rang qui rend le candidat unique à un facteur près.
Un contre-exemple exact suffit alors à exclure cette famille de degrés dans le
corps et l'encodage choisis. Cela n'exclut ni les degrés supérieurs, ni les fonctions
réelles avec d'autres opérations, ni les fonctions par morceaux. Un témoin rationnel
connu de degré (2,2) est retrouvé sur 1024/1024 points, validant le chemin de calcul.

Voir `results/rational.json`, `results/representations.json` et la preuve d'unicité
dans `DERIVATIONS_R4.md`.

## 5. Décomposer par caractères : des bornes précises, pas un théorème universel

Le domaine de 65536 textes permet de construire une matrice 256×256 : lignes pour
le premier morceau de deux caractères, colonnes pour le deuxième. Pour chaque bit
du digest, son rang binaire indique combien de produits séparés seraient au minimum
nécessaires dans une représentation XOR de tels produits.

Les rangs exacts sont 253 pour un bit, 254 pour 12 bits, 255 pour 80 bits et 256
pour 35 bits. Pour le digest entier réduit modulo 65537, le rang est 256 et le
déterminant est 35020, donc non nul. Un modèle de somme de produits séparés dans ce
corps nécessite au moins 256 termes. Deux algorithmes d'élimination indépendamment
codés confirment le résultat sélectionné.

Les polynômes booléens exacts sur les 16 bits libres ont degré 16 pour 63 bits de
sortie et degré 15 pour les 65 autres. Ils contiennent 4193313 termes binaires non
nuls. Le tableau dense des coefficients occupe 1048576 octets, comme la table de
sorties complète : cette écriture n'apporte pas à elle seule de compression.

Trois diagrammes de décision ordonnés du bit 0 ont 8315,8333,8323 nœuds. Toutes
leurs sorties sont vérifiées sur les 65536 entrées. Les diagrammes ordonnés sont
un outil classique [S5] ; aucune invention de la méthode n'est annoncée ici.

**Ces résultats ne prouvent pas qu'aucun petit programme ne peut exister.** Ils
restreignent des formes séparées, développées ou ordonnées précises. Ils ne bornent
pas toutes les compositions, tous les ordres de variables ou tous les circuits.

## 6. Synthèse de fonctions avec contre-exemples

La recherche propose un candidat, cherche une entrée où il se trompe, ajoute cette
entrée et recommence. Ce principe s'apparente à la synthèse de composants guidée
par contre-exemples [S3], mais l'outil R4 est un petit programme spécifique, pas
une exécution de Brahma ou de STOKE.

Quatre squelettes sont explorés avec rotations fixées, puis trois avec rotations
libres. Ils admettent des constantes libres, des rotations imbriquées, des sommes
partagées et, pour l'un, un masque. La première passe exclut trois configurations.
Un raffinement avec environ 64 contraintes en exclut deux supplémentaires. Certaines
configurations sont incluses dans d'autres : ce n'est pas cinq classes disjointes.
Deux configurations à rotations libres restent indécises.

Un témoin positif sur 8 bits est synthétisé en trois itérations avec deux
contre-exemples, puis vérifié sur les 256 entrées. Les candidats MD5 rejetés ont
également leurs contre-exemples recalculés par le programme de référence.

Une commande de raffinement a atteint 60 secondes avant son dernier verdict. Ses
trois résultats achevés sont conservés ; la dernière requête a été relancée séparément
et renvoie UNKNOWN à son budget fixé. Aucun timeout n'a été transformé en UNSAT.
Les requêtes et les journaux sont livrés pour inspection et reprise.

## 7. Deux nouveaux types de certificats mathématiques

Une rotation translatée d'un entier de w bits possède au plus trois accroissements
possibles lorsqu'on augmente l'entrée de 1. Même après multiplication par une
constante, ce cardinal ne peut croître. Une somme de k termes de ce type possède
au plus 3^k accroissements. Dix variations distinctes du registre B2, attestées
par des textes imprimables concrets, excluent donc toute somme pondérée de deux
rotations translatées pour ce registre sur le domaine annoncé.

Pour la sortie complète, 65536 paires de textes dont les nombres canoniques sont
X et X+1 donnent 65536 différences distinctes modulo 2^128. Une somme de rotations
translatées pondérées sur 128 bits nécessiterait au moins 11 termes, car
3^10=59049. Cette borne ne concerne pas les rotations imbriquées, les masques ou
toute expression arbitraire : elle élimine seulement une famille explicite.

Par ailleurs, les textes `qE^8` et `Og<Z` donnent le même registre B2=29772783.
Ce n'est pas une collision de MD5 complet. Cette égalité exclut toutefois les
compositions uniquement bijectives pour ce registre sur tout le domaine imprimable.
Les limites de domaine et les preuves sont explicitées dans `DERIVATIONS_R4.md`.

## 8. Contre-revue et reproduction

Le chemin local complet passe 65536 comparaisons contre hashlib. Les encodages et
frontières de blocs passent 568 appels scalaires sur 284 textes, dont Unicode,
zéros et longueurs autour des changements de bloc. Quatre erreurs introduites
volontairement sont détectées. Un XOR direct des sorties confirme les coefficients
de degré 16. Les 24 contre-exemples rationnels sont recalculés. Sept requêtes
SMT décisives ont été rejouées avec le même Z3 et rendent UNSAT.

Une nouvelle exécution séparée de six programmes numériques/d'audit donne
**27 contrôles déterministes concordants sur 27**. Les recherches de synthèse et
les longues requêtes SMT ne sont pas à nouveau exécutées dans cette reproduction
numérique : les sept replays formels relèvent de l'audit initial. Une première
tentative de reproduction avait atteint une limite murale ; elle n'a pas été
comptée comme achevée. L'amendement et la reprise numérique complète sont conservés.

Ce sont des vérifications sur le même hôte et par le même assistant, pas une revue
externe ni une validation scientifique indépendante. Les décisions du solveur ne
sont pas des certificats contrôlés par un autre prouveur. Cette distinction est
maintenue dans `CONTRE_REVUE_R4.md` et `REPRODUCTION_R4.json`.

## 9. Protocole, limites et prochaine cible

Le protocole détaillé organise le travail en cinq fonctions : spécification,
construction mathématique, calcul, contre-examen et coût. Il impose de conserver
les échecs et de modifier la prochaine hypothèse à partir des preuves. Il ne
prétend pas créer des experts externes ni garantir une découverte.

Aucune nouvelle campagne SHA-256, élimination générale de Gröbner, recherche
neuronale globale ou exploration de tous les programmes possibles n'a été exécutée.
La mission a été poussée dans les familles décrites, et non dans « toutes les
mathématiques ». L'encodage du texte entier est correct et la fonction exacte est
disponible ; une réduction générale nouvelle du calcul n'est pas établie.

Le prompt R5 est adapté aux résultats : rechercher une factorisation de quatre
étapes avec interactions explicites entre morceaux, ou résoudre les synthèses
avec masques restées indécises. Il ne commande pas de répéter les interpolations
réfutées ni d'agrandir aveuglément les tables. Aucune poursuite en arrière-plan
n'est annoncée par cette livraison.

Les références S1–S6 et leurs limites de consultation figurent dans `SOURCES.md`.
Le détail des dérivations, les programmes, les modèles appris, les matrices et
les contre-exemples accompagnent le rapport.
