# R24 — Mots de 1 000 bits, segmentation MD5 et analyse du signal

7 novembre 2026 — exécution locale privée, non publiée.

## Résultat

Les grands entiers peuvent être manipulés et certaines équations locales inversées à largeur 1 000 bits. Un message de 1 000 bits peut également être traité par le vrai MD5, mais ses blocs sont chaînés. Deux processus ont calculé des messages indépendants avec les mêmes résultats que l'exécution séquentielle. Une analyse spectrale exacte est réalisée sur un domaine de 4 096 messages : elle reconstruit les valeurs observées, mais les modèles spectraux partiels testés ne prédisent aucun digest complet nouveau et ne récupèrent aucune des 16 préimages de diagnostic.

**Aucune inversion générale de MD5 n'est obtenue.** Ces expériences répondent aux deux pistes nouvelles : segmentation et représentation comme signal. Les séparateurs conditionnels de toute autre classe ne sont pas explorés exhaustivement ici.

## 1. Ne pas confondre trois tailles

- MD5 utilise des mots de 32 bits et un état de quatre mots, soit 128 bits.
- Son remplissage produit des blocs de 512 bits.
- Sa sortie reste 128 bits, quelle que soit la longueur de l'entrée.

Un entier de 1 000 bits peut être représenté par 31 mots de 32 bits et un dernier morceau de 8 bits. Pour MD5, un message long de 1 000 bits représente 125 octets. Le remplissage ajoute un octet 0x80, 58 octets nuls et huit octets de longueur : 192 octets, soit TROIS blocs de 512 bits. Le calcul complet comprend donc 192 mises à jour (64 par bloc), sans changer le MD5 standard.

Le résultat de 32 bits de R22 concernait un mot U de H31, variante réduite, avec un préfixe public et V fixé pour chaque essai. Ce n'était pas une récupération générale de n'importe quelle tranche de 32 bits d'un message MD5 complet.

## 2. Segmentation et états de chaînage

Notons C la compression complète d'un bloc, addition finale comprise. Le vrai calcul est :

    H1 = C(H0, B1)
    H2 = C(H1, B2)
    H3 = C(H2, B3)
    digest = sérialisation(H3)

H0 est public. H1 et H2 ne sont pas fournis par le digest seul. Donner ces deux frontières à une procédure inverse ajouterait de l'information. Une mise à jour interne possède également une entrée complète (état, mot de message), pas seulement un fragment isolé du message.

Les vérifications exécutées sont :

- 156 comparaisons d'un MD5 scalaire avec hashlib, dont 128 messages distincts de 1 000 bits, des vecteurs de référence et des frontières de blocs.
- 16 comparaisons supplémentaires avec l'interface numérique héritée, longueur imposée à 125 octets.
- 128 vérifications de calcul incrémental en morceaux de quatre octets : toutes exactes. L'état reste conservé; ce n'est pas un calcul indépendant des morceaux.
- Quatre combinaisons erronées de compressions indépendantes ont été testées : remise à zéro avant le dernier bloc, XOR des états, addition des états, puis hash de leur concaténation. Pour chacune, 128/128 résultats diffèrent du MD5 réel. Ces contre-exemples réfutent ces constructions précises, pas tout parallélisme imaginable.

Un exemple complet avec les trois états calculés est dans results/SEGMENTATION.json. Ces états sont des traces de contrôle, pas des données disponibles pour retrouver un message inconnu.

## 3. Parallélisme effectivement exécuté

Deux processus ont réparti 4 096 messages indépendants, de 125 octets chacun. Les 4 096 digests concordent avec le calcul séquentiel. Deux PID d'exécution distincts sont observés. Il ne s'agit ni d'agents scientifiques, ni de deux blocs d'un même message supposés indépendants.

Sur cette petite charge, le séquentiel prend environ 0,00361 s et le parallèle environ 0,01440 s, création du pool et communications incluses. Une seule mesure par mode, hôte non isolé : aucune supériorité matérielle n'est revendiquée. La parallélisation change l'organisation du calcul, pas la quantité d'information offerte par un hash.

## 4. Une équation locale peut vraiment être inversée à largeur 1 000 bits

Le programme large_words.py reprend et redérive la classe élémentaire :

    z + ROL_s(z) = T  modulo 2^w.

Écrire z=q*2^(w-s)+r. L'équation devient :

    (2^(w-s)+1)q + (2^s+1)r = T + e*2^w,  e dans {0,1}.

Pour chaque report, résoudre cette équation diophantienne, puis intersecter avec les bornes des deux parties du mot. Les solutions se représentent par au plus deux progressions. Il n'est pas nécessaire de les développer toutes.

Contrôles exécutés : 3 586 cibles exhaustives à largeurs 1 à 8, puis 64 cas à largeur 1 000, avec vérification de 159 racines sélectionnées et de l'inclusion de la racine source de contrôle. Les tests de grande largeur ne sont pas exhaustifs; la couverture de la construction est justifiée par l'équation diophantienne et les bornes.

Exemple pour h=2^500 :

    z + ROL_500(z) = h  modulo h^2

admet exactement :

    z = h+j(h-1), 1<=j<=h-1.

Il y a 2^500-1 racines, décrites sans les lister. La preuve vient de z=ha+b : l'équation impose (h+1)(a+b)=h modulo h^2; avec 0<=a,b<h, cela impose a+b=h. Le programme général retrouve la même progression que cette formule spécialisée.

**Cette équation n'est pas MD5.** Passer un sous-problème arithmétique à w=1000 ne transforme pas le MD5 standard en un hash travaillant sur des mots de 1 000 bits, et ne résout pas ses contraintes globales.

## 5. Votre idée du signal, formulée exactement

Une fonction numérique déterministe peut être étudiée comme un signal discret, par exemple la suite des valeurs G(k) pour k entier. Cela ne nécessite ni continuité ni linéarité. Ce n'est pas automatiquement une mesure physique d'un circuit : aucune trace de tension, de consommation ou de temps n'est observée dans cette expérience.

Le domaine testé comprend 12 bits variables dans un message de 1 000 bits; les 988 autres sont fixés publiquement. Son entier complet vaut X_base+k, pour 0<=k<4096. La fonction G(k) est le digest entier du message correspondant. Ce n'est pas une recherche sur 1 000 bits inconnus.

Pour ne pas arrondir un entier de 128 bits, chaque bit de sortie b_j est traité séparément. Poser s_j(k)=(-1)^b_j(k). Pour les 12 bits d'index k, le développement de Walsh est exact :

    s_j(k) = somme_a c[j,a] (-1)^(a·k)
    c[j,a] = (1/4096) somme_k s_j(k) (-1)^(a·k).

Le produit scalaire a·k est modulo deux. Les numérateurs de tous les coefficients sont des entiers sauvegardés. La transformée inverse et Parseval sont vérifiés exactement.

Les 4 096 digests sont reconstruits exactement, MAIS toutes leurs valeurs ont été utilisées pour calculer ce spectre. C'est une représentation, pas une prédiction ni une récupération du message depuis un seul hash.

Mesures sur ce domaine :

- Moyenne : 4 037,93 coefficients non nuls sur 4 096 par bit de sortie.
- Les 32 coefficients les plus énergétiques représentent en moyenne 6,9588 % de l'énergie.
- Une identité nécessaire à une application affine binaire échoue sur les indices 0,1,2,3 : le XOR des quatre digests est non nul sur 57 bits.

Ces résultats ne prouvent ni un hasard parfait, ni l'absence de toute structure. Ils écartent notamment l'assimilation de ces données à un simple filtre linéaire.

## 6. Adaptation : mesurer la prédiction, pas seulement la reconstruction

Un partage déterministe, fixé par une graine, réserve 1 024 entrées à l'apprentissage et 3 072 au test. Trois modèles utilisent les caractères de Walsh de degré 1, 2 ou 3. L'ajustement flottant porte sur des signes ±1, jamais sur le nombre MD5 de 128 bits. Une égalité du digest exige ensuite l'exactitude des 128 bits.

| Degré | Termes | Bits de test corrects | Digests complets corrects |
|---|---:|---:|---:|
| 1 | 13 | 50,0771 % | 0 / 3 072 |
| 2 | 79 | 50,0165 % | 0 / 3 072 |
| 3 | 299 | 50,1823 % | 0 / 3 072 |

La référence majoritaire vaut 49,9489 % par bit. Ces comparaisons partagent les données et les bits ne sont pas supposés indépendants; aucune significativité ni gain n'est affirmé.

Un contrôle à 128 sorties possédant réellement une structure spectrale de degré au plus deux est appris par la même procédure : 3 072 nouvelles sorties sur 3 072 sont exactes. Ce contrôle n'est pas MD5.

Enfin, le modèle de degré 2 (choisi sans sélection sur les performances de test) reçoit 16 hashes du lot réservé. Pour chacun, il parcourt les 4 096 sorties approximatives possibles et choisit le meilleur candidat, puis le rehashe. Zéro préimage est vérifiée. Ce diagnostic parcourt le petit domaine du MODÈLE : il n'est pas décrit comme une méthode sans énumération. Les indices sources ne sont pas un argument de la procédure de sélection; les cibles et conventions sont les seuls éléments utilisés. Ce n'est pas un aveugle organisé par un tiers.

**Inverser la transformée de Walsh reconstruit s_j depuis son spectre. Cela ne calcule pas l'inverse de MD5 à partir d'un hash.** La première opération change la représentation d'une fonction; la seconde résout une équation pour une entrée inconnue.

## 7. Audit et reproduction

L'auditeur recalcule 4 096 digests avec hashlib et les compare tous au calcul scalaire distinct. Il contrôle 8 192 coefficients par des sommes directes plutôt que par la transformation rapide, et 16 reconstructions de lignes par des sommes directes complètes. Il vérifie les 16 candidats inverses, le partage apprentissage/test et deux erreurs volontairement introduites.

Dans un autre répertoire, les trois scripts ont été réexécutés. Les cinq fichiers JSON déterministes concordent après exclusion des seuls temps de fit, ainsi que tous les tableaux de coefficients et modèles. Le pool parallèle n'a pas été rejoué; son exécution initiale est enregistrée. Même assistant, même hôte : reproduction interne, pas validation indépendante par des chercheurs.

## Conclusion

Oui à la manipulation de nombres de 1 000 bits; oui à la représentation de MD5 comme un signal discret; oui au parallélisme de messages ou recherches indépendants. En revanche, la dépendance entre les segments d'un même MD5 et le besoin d'une structure réellement inversante restent présents. Aucun gain d'inversion générale n'est démontré par cette campagne. Les résultats n'établissent pas une impossibilité universelle.

## Sources primaires

- RFC 1321, sections 3.1–3.5 et annexe A : https://www.rfc-editor.org/rfc/rfc1321.html
- RFC 6234, section 6.2, chaînage SHA-256 : https://www.rfc-editor.org/rfc/rfc6234.html
- Ryan O'Donnell, Analysis of Boolean Functions : https://arxiv.org/abs/2105.10386
- BLAKE3, spécification des auteurs, structure en arbre : https://github.com/BLAKE3-team/BLAKE3-specs/blob/master/blake3.tex
- Dossier R22 fourni : les 32 bits éliminés concernaient H31 et le domaine annoncé. Dossier R23 fourni : les exclusions de séparateurs y restent limitées à leurs classes et templates.

Les sources publiques établissent les conventions et méthodes générales; les chiffres nouveaux proviennent exclusivement des exécutions jointes.
