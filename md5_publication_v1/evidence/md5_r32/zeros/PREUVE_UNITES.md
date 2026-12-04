# R32 — Transformations des zéros par facteurs impairs

## Résultat obtenu et périmètre

Une équation différente peut avoir exactement les mêmes solutions qu'un résidu MD5. Les certificats de non-séparabilité R31 portant sur le résidu lui-même n'excluent pas cette possibilité. Nous examinons ici une famille précise, sans supposer le facteur constant, linéaire, polynomial ou indépendant de la cible :

\[
G_Y(x)=U_Y(x)R_Y(x)\pmod{2^{32}},\qquad U_Y(x)\text{ impair pour tout }x.
\]

**Cette famille conserve tous les tests de zéro modulo \(2^k\). Elle ne peut réparer les préfixes de vraies solutions éliminés par le relèvement naïf de R31. Sur les douze résidus certifiés, aucun facteur de cette famille ne peut même transformer le résidu en un polynôme ordinaire à coefficients entiers modulo \(2^{32}\).**

Ces énoncés concernent une famille de transformations, pas la difficulté générale de l'inversion MD5. Ce ne sont pas des revendications de nouveauté en cryptographie.

## 1. Théorème de conservation de la filtration

Soient \(n\geq1\), \(R\) et \(U\) deux fonctions quelconques à valeurs dans \(\mathbb Z/2^n\mathbb Z\), avec \(U(x)\) impair pour chaque \(x\). Posons \(G(x)=U(x)R(x)\pmod{2^n}\). Alors, pour chaque \(x\) et chaque \(1\leq k\leq n\),

\[
G(x)\equiv0\pmod{2^k}\quad\Longleftrightarrow\quad R(x)\equiv0\pmod{2^k}.
\]

Preuve : la réduction de \(U(x)\) modulo \(2^k\) est inversible puisqu'elle est impaire. Multiplier par son inverse établit l'implication réciproque. L'autre implication est immédiate. Aucun lien entre \(U(x)\) et \(U(x')\) n'est nécessaire.

Ainsi, même un facteur défini par un réseau neuronal, une très grande formule, la cible ou des bits hauts ne peut changer le verdict de ces tests de divisibilité. Un relèvement qui propose les mêmes candidats et accepte exactement quand le résidu s'annule modulo \(2^k\) conserve donc strictement les mêmes branches.

## 2. Exclusion des normalisations polynomiales ordinaires

Supposons que l'on dispose d'un témoin :

\[
R(x_*)=0\pmod{2^n},\qquad a=x_*\bmod2^k,\qquad R(a)\not\equiv0\pmod{2^k}.
\]

Alors il n'existe pas de fonction partout impaire \(U\) telle que \(U(x)R(x)\) soit congruente à un même polynôme \(P(x)\in\mathbb Z[x]\) modulo \(2^n\), pour tous les mots \(x\) de \(n\) bits.

Preuve par contradiction : \(P(x_*)\equiv0\pmod{2^n}\). Puisque \(a\equiv x_*\pmod{2^k}\), un polynôme à coefficients entiers donne \(P(a)\equiv P(x_*)\equiv0\pmod{2^k}\). Mais le théorème précédent impose \(U(a)R(a)\not\equiv0\pmod{2^k}\). Contradiction.

Le degré du polynôme peut être arbitrairement grand. Le facteur \(U\) peut être arbitrairement compliqué. La cible reste fixée pendant ce raisonnement.

### Témoin MD5 concret

- Entrée connue, quatre octets little-endian : \(x_*=3\,753\,444\,709\).
- Empreinte MD5 complète : `6fa71124fde06d193545d236c6588ca2`.
- Résidu scalaire nécessaire à la coupe 43 : \(R(x)=Q_{43}(x)-b_{43}(x;Y)\pmod{2^{32}}\).
- \(R(x_*)=0\).
- Pour \(k=2\), le préfixe est \(a=1\), mais \(R(1)\equiv2\pmod4\).

Pour tout entier impair \(u\), \(2u\equiv2\pmod4\). Ce seul témoin exclut tous les facteurs impairs pour cette normalisation polynomiale de ce résidu précis. Onze autres certificats figurent dans `MD5_UNIT_WITNESSES.json`.

**Limites de cette exclusion :** elle ne porte pas sur les polynômes en variables booléennes, les polynômes à valeurs entières ayant des coefficients rationnels, l'arithmétique du corps \(\mathrm{GF}(2^{32})\), les changements de coordonnées de l'entrée, les transformations qui changent les valuations, ni les autres fonctions ayant seulement le même ensemble de zéros. Elle n'exclut pas non plus qu'une multiplication impaire rende utile une autre méthode que le relèvement considéré.

## 3. Quelle liberté offre réellement un facteur impair ?

Définissons \(v_2(0)=n\) et la valuation usuelle tronquée pour les autres mots. Les orbites de multiplication par un facteur impair sont exactement les classes de même valuation :

\[
\exists u\text{ impair}:\;g=ur\pmod{2^n}
\quad\Longleftrightarrow\quad v_2(g)=v_2(r).
\]

Le sens direct suit du théorème. Pour le sens réciproque, si la valuation commune est \(v<n\), écrire \(r=2^v r'\), \(g=2^v g'\), avec \(r',g'\) impairs, puis choisir \(u\equiv g'(r')^{-1}\pmod{2^{n-v}}\). Tout relèvement impair convient. Si \(r=g=0\), prendre \(u=1\).

Un exemple extrême est la normalisation

\[
N(r)=\begin{cases}0&r=0,\\2^{v_2(r)}&r\ne0.\end{cases}
\]

Elle correspond à l'opération sur mots `r & -r` et peut être obtenue par un facteur impair. Elle réduit la plage à 33 valeurs sur 32 bits, mais oblige toujours à déterminer le résidu ou une expression équivalente : **la réduction du nombre de valeurs de sortie ne constitue pas en elle-même un générateur efficace de racines.**

Dans l'anneau booléen des fonctions \(\{0,1\}^m\to\mathbb F_2\), la seule unité est la fonction constante 1 : une fonction inversible doit être non nulle en chaque point, donc valoir 1 partout. Cette notion ne doit pas être confondue avec les nombreux facteurs impairs inversibles modulo \(2^{32}\).

## 4. Contrôle positif : une factorisation connue peut aider réellement

Considérons la famille synthétique

\[
R_y(x)=U(x)(ax+b-y)\pmod{2^{32}},\quad a\text{ impair},\quad U(x)\text{ toujours impair}.
\]

Le facteur peut être non linéaire et dépendre des bits hauts. Le programme utilise

\[
U(x)=2\bigl((x\gg17)\oplus\operatorname{ROL}_9(x)\bigr)+1\pmod{2^{32}}.
\]

En retirant ce facteur connu, on obtient directement l'unique racine :

\[
x=a^{-1}(y-b)\pmod{2^{32}}.
\]

Cette formule utilise un inverse modulaire d'un coefficient connu et ne parcourt pas le domaine. Les 128 contrôles produisent et vérifient leurs racines sans énumération. Ils montrent quelle serait une réduction effective : identifier un facteur structurel et conserver une équation qui se résout à faible coût. **Cette factorisation n'a pas été découverte pour les résidus MD5.** La conservation des tests modulo \(2^k\) ne contredit pas ce contrôle : le facteur affine possède déjà des tests compatibles avec le relèvement.

## 5. Transformations qui ne préservent pas forcément les zéros

Modulo \(2^{32}\), multiplier \(2^{31}\ne0\) par 2 donne zéro ; élever \(2^{16}\ne0\) au carré donne aussi zéro. Retirer la condition d'imparité ou remplacer le résidu par une puissance introduit donc parfois de fausses solutions. Ces contre-exemples ne prétendent pas exclure toutes les transformations non unitaires ; ils imposent de prouver séparément leur équivalence des zéros.

## 6. Exécution réelle et reproductibilité

Commande : `python zero_set_units.py` depuis ce dossier, ou avec le chemin absolu du fichier.

Le programme rejoue 12 témoins R31, provenant de 3 cibles et des coupes 43, 44, 45 et 46. Il utilise un oracle indépendant avec les 64 étapes MD5 et leurs inverses littéraux, sans importer les formules raccourcies R30. Chaque vraie empreinte est aussi vérifiée avec `hashlib.md5`. Il ne fait pas de recherche de nouvelles préimages.

Résultats exécutés :

- 12 témoins MD5 reproduits et vérifiés ;
- 1 536 applications de facteurs impairs sur ces témoins ;
- 43 690 couples `(résidu, unité)` exhaustifs pour les largeurs de 1 à 8 bits ;
- 334 962 tests de divisibilité correspondants ;
- 128 racines directes de la famille synthétique factorisée ;
- 1 029 vérifications de la normalisation par valuation ;
- deux contre-exemples aux transformations non unitaires.

Les preuves s'appliquent à tous les facteurs impairs et ne reposent pas sur l'échantillon des 1 536 essais. L'échantillon vérifie l'implémentation. Les fichiers JSON contiennent les témoins exacts, les coefficients des contrôles, la provenance et les empreintes SHA-256 des entrées et du code.

## Décision de recherche

Les facteurs impairs n'offrent aucun moyen de modifier la filtration de zéros qui bloque le relèvement naturel. Pour contourner ce blocage précis, il faut soit modifier les coordonnées de l'entrée, soit trouver une équation équivalente qui change cette filtration, soit résoudre les contraintes par une méthode différente. Aucun de ces choix ne garantit à lui seul un coût réduit. La recherche d'une autre équation à mêmes zéros doit comptabiliser son coût de construction, afin de ne pas cacher une recherche des racines dans ses coefficients.

**Aucune méthode générale et efficace d'inversion MD5 n'est obtenue dans cette expérience.** Le progrès est un certificat algébrique qui écarte une famille illimitée de normalisations, avec un contrôle qui distingue une factorisation utile d'une simple reformulation.
