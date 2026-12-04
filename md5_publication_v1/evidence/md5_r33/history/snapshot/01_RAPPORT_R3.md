# Recherche MD5 — Rapport R3
## Fonction entière, composition, synthèse et contre-examen
1er novembre 2026 — dossier privé de travail pour Mohammed Messaoudene

## Résultat principal

**Une fonction exacte chaîne → nombre → MD5 → nombre est disponible et testée.
Un nouveau raccourci global n'est pas établi par cette campagne.**

La recherche ne s'arrête pas à une courbe entrée-sortie : elle comprend une
synthèse exacte des briques logiques, des vérifications de mots de 32 bits, une
réfutation de famille de fusion, une composition matricielle des 64 étapes et une
comparaison de code compilé. Les résultats positifs locaux sont séparés des
résultats nouveaux : les formes locales retrouvées sont déjà publiques.

Le protocole de reprise est `NEXT_PROMPT_R4.txt`. La condition de réussite n'a
pas été abaissée pour convertir les essais défavorables en découverte.

## 1. Ce qui a réellement été exécuté

| Expérience | Résultat | Ce que cela établit |
|---|---|---|
| Référence complète, deux formes de fonctions internes | 66 599 cas contre hashlib, zéro divergence ; 7 vecteurs RFC vérifiés séparément | Contrôle d'implémentation, pas nouvelle formule plus courte |
| Sous-domaine de deux octets | 65 536 messages examinés exhaustivement | Couverture complète de ce petit domaine |
| API scalaire et cas particuliers | 1 063 cas additionnels, dont textes multilingues et messages multi-blocs | Encodage, longueur, zéros initiaux et interface entière contrôlés |
| Synthèse de briques sur trois bits | 256 fonctions couvertes ; 24 115 combinaisons évaluées | Minimum dans la grammaire et le coût d'arbre déclarés |
| Solveur SMT | 50 requêtes : 48 UNSAT, 2 SAT avec contre-exemples | Identités locales et loi des différences ; pas preuve d'un raccourci global |
| Interpolation exacte de la sortie entière | 6 modèles ; chacun 0 digest exact sur 512 entrées nouvelles | Échec de ces interpolants, pas de toutes les fonctions |
| Polynômes booléens de degrés 0 à 3 | 5 489 valeurs pour les coefficients jusqu'au degré 3 ; chaque modèle 0/8 192 digests exacts | Exclusion de cette classe sur le sous-espace déclaré |
| Récurrence linéaire d'un bit | Ordre appris 2 048 ; 2 028/4 096 puis 2 036/4 096 bits corrects | Aucune continuation exacte établie |
| Composition matricielle | 1 024 blocs ; 65 536 égalités d'étapes et 1 024 égalités globales | Nouvelle représentation dans le dossier, mais calcul interne non éliminé |
| Comparaison C GCC/Clang | 3 formes, 10 004 messages vérifiés par forme et compilateur, 15 répétitions de chronométrage | Aucun gain nouveau validé sur les formes optimisées connues |
| Tests adverses | 6 mutants sur 6 détectés | Plusieurs erreurs classiques font bien échouer le contrôle |
| Deuxième exécution | 10 contrôles déterministes sur 10 concordants | Reproduction dans le même environnement, non indépendante |

Les contrôles positifs sont importants : le polynôme cubique est retrouvé sur
512/512 points, le contrôle booléen cubique sur 8 192/8 192 points, et la récurrence
linéaire témoin d'ordre 16 sur 8 192/8 192 bits. Les programmes savent donc retrouver
les structures simples auxquelles ils sont destinés.

Les ensembles ne constituent pas tous des échantillons indépendants. Il n'y a
pas d'addition artificielle de leurs nombres en un « score de sécurité ».

## 2. La fonction exacte utilisable

Pour les octets UTF-8 d'un texte de longueur L :

X = 256^L + int.from_bytes(octets, big)
Y = f(X), entier de 128 bits représentant le digest.

Le terme 256^L préserve la longueur. Le fichier `src/md5_core.py` calcule toute
la fonction, sans hashlib dans son implémentation. Par exemple :

```text
Texte : abc
X     : 23159395
Y     : 191415658344158766168031473277922803570
Hex   : 900150983cd24fb0d6963f7d28e17f72
```

Cette fonction est exacte par transcription du calcul standard, et les tests
cherchent les erreurs de cette transcription. Son existence n'est pas une
innovation : le véritable objectif restant est sa simplification.

## 3. Résultat de la synthèse automatique

Le programme retrouve notamment F(x,y,z)=z XOR (x AND (y XOR z)).
Il retrouve aussi G, H et I. Les nombres minimaux d'opérations dans la grammaire
NOT/AND/OR/XOR avec coût d'arbre sont 3, 3, 2 et 3.

Il s'agit bien d'une recherche exécutée : la table des 256 fonctions possibles de
trois bits est couverte, pas seulement quatre expressions saisies à la main.
L'usage sur mots est ensuite vérifié par SMT. Cependant ces expressions sont
connues dans les implémentations publiques, en particulier Openwall [S2].
Ce résultat valide l'outillage ; il ne valide pas une revendication de nouveauté.

## 4. Résultat exact sur deux étapes

Une étape peut s'écrire A+ROL_s(x+C) modulo 2^32. Nous avons vérifié si cette
même famille pouvait aussi représenter deux étapes composées, en laissant A et
C complètement libres et s prendre les 32 valeurs possibles.

Elle échoue : pour le registre B après deux étapes d'un message de quatre octets,
B2(0)=563958494, B2(1)=563958622, B2(2)=565007326.
Les deux accroissements sont 128 et 1048704. Une rotation traduite qui donne un
accroissement 128 doit avoir s=7 ; ses accroissements possibles sont alors 128,
129 ou 1, jamais 1048704.

Cette réfutation est exacte pour cette famille ; elle ne porte pas sur toutes
les fonctions composées. Les 32 lois de différences correspondantes sont
vérifiées par le solveur. Les détails sont dans `DERIVATIONS.md` et `fusion.json`.
La prochaine grammaire doit donc admettre plusieurs rotations ou une autre
structure : augmenter seulement le nombre de données ne réparera pas cette forme.

## 5. Résultat de la composition globale

En séparant une partie linéaire et une correction non linéaire, chaque étape
s'écrit S_(t+1)=L_t*S_t+e*u_t modulo 2^32. On peut alors écrire l'état après 64
étapes comme un produit de matrices plus une somme de 64 termes pondérés.

Cette composition fonctionne exactement dans les 1 024 blocs examinés. Mais
les corrections u_t exigent encore les états intermédiaires du calcul initial.
Les fournir gratuitement serait tricher sur le coût. Aucune correction n'a été
supprimée par la simple factorisation matricielle obtenue ici.

C'est donc un nouvel angle d'examen dans le dossier, pas un raccourci autonome.
L'hypothèse suivante est une élimination conjointe de plusieurs résidus, calculée
directement depuis le message et vérifiée exactement.

## 6. Recherche sur les données

L'interpolation utilise le véritable nombre X de chaînes ASCII et le digest
entier. Les opérations sont exactes modulo le nombre premier 2^521-1 ; des modèles
avec 4, 8, 16, 32, 64 et 128 valeurs d'apprentissage sont testés sur 512 nouvelles
chaînes. Aucun digest exact n'est prédit, même avec une réduction finale modulo
2^128. Le contrôle cubique réussit dans tous les cas.

Une autre représentation utilise 32 bits indépendants intégrés dans huit octets
ASCII @..O. Les coefficients booléens de degré jusqu'à 3 sont calculés exactement,
puis vérifiés sur 8 192 autres messages. L'absence de correspondance exacte exclut
cette classe sur ce domaine ; elle ne démontre pas la complexité minimale de tout
circuit. Les bonnes réponses par bit restent entre 49,966 % et 50,050 %.

Enfin, une récurrence linéaire est apprise sur un bit fixé des 4 096 premières
sorties. L'ordre nécessaire au préfixe est 2 048 et elle ne prévoit pas exactement
la suite. Le contrôle à récurrence connue d'ordre 16, lui, est retrouvé exactement.
Aucun modèle neuronal, aucune base de Gröbner de MD5 complet ni grande recherche
de programmes multi-rotations n'a été exécuté dans cette livraison.

## 7. Comparaison de coût : objection retenue

Les expressions RFC, les formes optimisées publiques et les expressions issues
de synthèse sont insérées dans le même générateur C entièrement déroulé. Toutes
reçoivent le même domaine fixe de huit caractères ASCII et les mêmes constantes.
Le comparateur « connu » utilise donc les mêmes facilités que le candidat.

Avec GCC, le code machine du candidat et celui de la version connue sont
**identiques octet pour octet**, sur 1 732 octets. Un petit écart chronométrique
ne prouve donc pas une réduction du calcul. Avec Clang, les codes diffèrent
légèrement, mais le candidat n'atteint pas la marge de gain préfixée ; la première
campagne le mesure même un peu plus lent dans la comparaison appariée médiane.

Les mesures brutes sont dans `benchmark.json`. Elles portent sur un seul
sous-domaine et un environnement matériel ; ce n'est pas un classement général
de toutes les implémentations MD5. L'antériorité de F/G/H suffit déjà à interdire
une revendication de nouvelle formule pour ces formes locales.

## 8. Contre-examen et corrections

Les tests ont détecté six erreurs introduites volontairement : perte des zéros
initiaux, mauvais ordre de sortie, longueur exprimée en octets au lieu de bits,
oubli du bloc de remplissage supplémentaire, mauvais ordre de lecture des mots,
oubli de l'addition finale de l'état initial.

Deux points de portée ont été explicitement corrigés dans le protocole : les
modèles de bits et le benchmark utilisent huit caractères ASCII plutôt que quatre
octets arbitraires, afin de garder de vraies chaînes tout en préservant 32 bits
libres. Ces choix sont faits avant leurs mesures et consignés dans
`PROTOCOL_AMENDMENTS.json`.

L'extension d'une droite du premier pas au domaine de tous les mots est rejetée
par contre-exemple. Une inversion d'étape interne, quand le mot du message est
connu, n'est pas une inversion du digest. Les décisions UNSAT ne sont pas vendues
comme des certificats contrôlés indépendamment. Les analyses viennent du même
assistant et de programmes réellement exécutés, pas d'un comité externe.

Les fichiers d'anciennes livraisons n'ont pas été retrouvés dans le montage
courant ni dans les recherches ciblées. Aucun ancien nombre de tests n'est donc
repris comme preuve actuelle. Cette livraison se fonde sur ses propres exécutions.

## 9. État de l'art et recherches non reproduites

RFC 1321 fournit la référence du calcul [S1] ; le code public Openwall expose déjà
les optimisations locales retrouvées [S2]. Les travaux récents consultés abordent
d'autres voies : résolution SAT sur fonctions de compression réduites (Zaikin,
23 janvier 2026) [S4] et attaques meet-in-the-middle sur SHA-2/MD5 (ePrint
2026/353) [S5]. Ces deux travaux sont consultés via leurs résumés publics ; leurs
expériences ne sont pas reproduites ici. Ils ne constituent pas les preuves de
nos résultats. Le corpus consulté n'est pas une revue exhaustive de la littérature.

Les URLs et limites de lecture sont dans `SOURCES.md`. Aucun achat ni accès
payant n'a été effectué. Aucun e-mail, commentaire GitHub ou résultat public n'a
été envoyé.

## 10. Décision et prochaine boucle

- G0, fonction scalaire exacte : DISPONIBLE et contrôlée.
- Identités locales : VALIDÉES dans leur portée, mais CONNUES.
- Fusion en une rotation : RÉFUTÉE pour les étapes/domaine testés.
- Composition matricielle : EXACTE, MAIS SANS ÉLIMINATION DU CALCUL INTERNE.
- Raccourci global nouveau : NON ÉTABLI.
- Mission : CHECKPOINT_RECHERCHE_OUVERTE, pas succès final et pas impossibilité.

La reprise R4 cible une grammaire à plusieurs rotations sur deux puis quatre
étapes, avec recherche guidée par contre-exemples et baseline spécialisée ; en
complément, une élimination conjointe des résidus de la forme matricielle. Les
anciens jeux sont désormais connus et ne seront pas une réserve indépendante de
cette reprise. Le prompt contient ces décisions, les témoins à conserver et les
résultats qui ne doivent pas être annoncés comme découverte.
