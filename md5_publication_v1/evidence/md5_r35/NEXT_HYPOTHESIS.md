# Hypothèse suivante candidate — Identités de fonctions non linéaires

Cette proposition n’a pas été testée sur MD5 dans R35. Son admissibilité doit
être confrontée aux anciennes simplifications de circuits avant exécution.

## Différence recherchée

Une clôture affine peut ignorer que deux facteurs non linéaires calculent la
même fonction de leurs entrées, alors même qu’elle connaît des relations entre
leurs sorties. Le contrôle suivant le montre :

z = a AND b ; w = a AND b ; z XOR w = 1.

Le système exact est contradictoire car z=w. Les deux facteurs AND pris
séparément ont une enveloppe affine pleine. La projection de z XOR w = 1 sur
la portée de chacun ne fournit aucune contrainte. La clôture R35 peut donc
rester cohérente. Un dédoublonnage exact des fonctions suffit sur cet exemple.

Cette illustration ne prouve pas une nouveauté cryptanalytique : un constructeur
de circuit qui partage déjà les expressions identiques élimine ce cas. La
question intéressante concerne des entrées algébriquement équivalentes sous
le système affine global, mais écrites différemment dans le circuit initial.

## Règle possible

Après normalisation affine des fils, AND(p,q)=1 équivaut aux deux équations
p=1 et q=1 sur les coordonnées libres. Une forme canonique de ce petit système
affine peut identifier des conjonctions identiques sans développer tous les
produits quadratiques. Si deux portes calculent exactement le même indicateur,
leurs sorties sont égales. La justification doit couvrir constantes,
compléments, variables communes et dépendances entre p et q.

L’effet recherché est une nouvelle relation entre sorties de facteurs distincts,
pas une autre enveloppe affine de la même table locale. Des produits ou des
fonctions de majorité non équivalents ne doivent jamais être fusionnés.

## Conditions avant essai MD5

- Vérifier que les anciennes passes n’effectuent pas déjà cette identification.
- Donner une représentation canonique exacte, une preuve et des contre-exemples.
- Mesurer le coût de normalisation, de comparaison, de stockage et de réitération.
- Montrer un exemple strictement plus fort que la clôture R35.
- Exiger ensuite un effet réel sur des domaines MD5 et un bilan complet de coût.

Une table plus petite, une égalité supplémentaire ou le succès du contrôle
synthétique ne suffisent pas à conclure au gain d’inversion.
