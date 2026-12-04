# R19 — Chercher l'antécédent depuis une récurrence propre à la cible

**Mohammed Messaoudene — 4 novembre 2026 — recherche privée**

## Résultat

Le giga prompt a été rédigé, puis une boucle en trois branches a été exécutée : récurrences linéaires de l'orbite cible ; récurrences quadratiques communes aux bits ; récurrences quadratiques distinctes pour chaque bit.

**Aucune préimage nouvelle de MD5 ou SHA-256 n'est obtenue.** Il y a 36 exécutions de méthodes sur 12 hashes distincts, pas 36 cibles indépendantes. Les réussites sont exclusivement des contrôles synthétiques : 20 inversions initiales et 256 inversions sur de nouvelles sorties de deux familles témoins après apprentissage de leurs coefficients. L'existence de ces témoins ne remplace pas le critère du hash standard.

## 1. Ce qui est différent de R18

R18 cherchait des relations sur les couples (entrée,sortie). Ses rapports et sa décision ont été lus ; ses calculs de rang n'ont pas été réexécutés. Son état déclaré était l'absence d'inverse général dans les familles examinées.

R19 part de la sortie cible elle-même et construit

    s0=y, s1=F(y), s2=F(F(y)), ... .

Il cherche une loi sur cette suite, puis tente de remonter d'un cran. Ce n'est pas la suite de hashes d'entrées numériques consécutives étudiée anciennement : les points de cette suite dépendent du hash cible et de ses itérations.

Les travaux de Virendra Sule sur l'inversion locale par récurrences fournissent une antériorité directe. Aucun chercheur n'a été contacté et aucune idée de récurrence n'est revendiquée comme nouvelle. Les hypothèses de périodicité et de faible complexité sont examinées, pas présumées vraies pour les hashes.

## 2. Le texte reste un nombre, sans changement caché de cible

L'encodage Unicode E(m)=B^L+Σc_j B^(L-1-j), B=2^21, est conservé et contrôlé. Les expériences utilisent un index secondaire en bijection avec les textes d'un domaine annoncé : 32 caractères @..O pour MD5 (128 bits libres) et 64 pour SHA-256 (256 bits libres).

Cet index est différent du nombre Unicode, mais ne perd aucune information dans son domaine. F(index) calcule le hash des véritables caractères. Aucun hash de la représentation décimale de l'index n'est substitué. Les sorties sont entières ; toutes les étapes, tous les bits et le remplissage standard restent présents. Le SHA-256 d'un message de 64 octets comprend bien deux blocs après remplissage.

Les messages sources synthétiques sont générés séparément. Les routines reçoivent le digest cible, le nom du hash, la largeur et la convention de domaine, pas les sources ni leurs états internes. Le garde d'accès est applicatif, pas une sandbox ni un aveugle organisé par un tiers.

## 3. Branche A : une vraie formule inverse, sous conditions

Si une récurrence vectorielle exacte sur un cycle s'écrit

    s_t = c1*s_(t-1) XOR ... XOR cd*s_(t-d), cd=1,

le prédécesseur se calcule par

    x = s_(d-1) XOR c1*s_(d-2) XOR ... XOR c_(d-1)*s0.

La preuve ne suppose pas F linéaire. Elle suppose une récurrence valide sur l'orbite périodique. Une relation apprise sur un préfixe n'est pas automatiquement valable ailleurs ; chaque candidat est donc vérifié par F(x)=y.

Deux projections scalaires publiques servent à apprendre des polynômes de récurrence. Leurs coefficients sont contrôlés sur les vecteurs entiers et 64 états réservés. Les longueurs d'apprentissage des hashes sont 64,128,256,512,1024,2048,4096. Les réserves reprises à l'étape suivante ne constituent plus une confirmation indépendante.

### Témoins

Quatre cibles d'une permutation linéaire de 128 bits sont retrouvées. Huit cibles de permutations non linéaires, conjuguées à des applications linéaires par un recodage quadratique, sont également retrouvées : quatre à 64 bits et quatre à 128 bits.

Ces dernières possèdent une justification structurelle de borne de récurrence ; elles ne nécessitent pas l'énumération de leur domaine. Les ordres trouvés sont 2080 et 8256. La préparation est néanmoins substantielle : respectivement 8192 et 32768 états d'apprentissage dans le calendrier exécuté. Le coût inclut les projections, les contrôles et tous les appels à F. Ces fonctions ne sont pas MD5.

### Hashes

Aucune des huit cibles MD5 ni des quatre cibles SHA-256 n'est inversée. L'ordre minimal des récurrences de projection augmente avec le nombre de valeurs fournies. À 4096 valeurs, il est compris entre 2045 et 2050 pour les projections MD5 et entre 2046 et 2049 pour SHA-256. Ce sont des complexités de préfixes finis, pas des degrés globaux prouvés.

Les relations scalaires ajustées ne deviennent pas des lois vectorielles prédictives. Des résidus non nuls exacts sont conservés. Le chiffre de 2048 n'est ni une sécurité en bits, ni une mesure de distance à une solution.

## 4. Branche B : changer la loi de récurrence

La boucle introduit des produits entre états retardés :

    s_(t+d) = s_t XOR Q(s_(t+1),...,s_(t+d-1)).

Q comprend tous les termes de degré au plus deux dans ces retards. Il est commun aux coordonnées. Les ordres 4,8,16,32,64 sont examinés sur 192 états, avec 64 états réservés.

Les 60 modèles de hashes (12 cibles x 5 ordres) donnent chacun un certificat exact de contradiction sur les coefficients. Cela exclut ces familles pour ces suites, pas toute récurrence ni toute méthode inverse.

Le contrôle positif est une permutation de 128 bits constituée de registres non linéaires de 16 bits. La routine retrouve la règle d'ordre 16 et inverse les quatre cibles initiales. Les coefficients appris correspondent aux règles globales de cette famille.

## 5. Branche C : ne plus imposer le même polynôme aux bits

La boucle attribue à chaque bit ses propres coefficients, avec les ordres 8,16,32. Elle emploie 256 états de construction et 64 supplémentaires. Le prompt d'adaptation a été écrit et gelé avant l'exécution de cette branche.

Sur les hashes, les familles d'ordre 8 et 16 rencontrent des contradictions. L'ordre 32 peut ajuster les 224 équations temporelles avec 497 coefficients : il reste sous-déterminé. Le programme fixe les coefficients libres à zéro et contrôle ce choix hors apprentissage. Il ne prétend pas avoir exploré toutes les autres solutions de ce système.

| Fonction | Bits de réserve contrôlés | Bits erronés | Prévision correcte descriptive | Préimage complète |
|---|---:|---:|---:|---:|
| MD5 | 65 536 | 32 528 | 50,366 % | 0/8 |
| SHA-256 | 65 536 | 32 878 | 49,832 % | 0/4 |

Ces valeurs ne sont pas un test statistique supposant l'indépendance de tous les bits. Une préimage exige l'égalité du hash entier ; une précision voisine de 50 % n'est pas une récupération partielle utilisable.

Quatre nouveaux témoins de 128 bits avec huit règles différentes sont correctement inversés. Leurs 512 polynômes de coordonnées appris coïncident exactement avec les identités de construction.

## 6. Vérification sur de nouvelles sorties des témoins

Après apprentissage, les règles des deux familles à registres sont figées. Pour chaque famille, 128 nouvelles sorties sont produites. L'inversion reçoit les sorties et les coefficients appris, pas les préimages sources.

**256 nouvelles préimages sur 256 sont retrouvées**, chacune avec 15 évaluations de l'orbite et un contrôle final. Ce succès est limité aux deux familles synthétiques dont les relations sont établies. Aucune de ces 256 sorties n'est une cible MD5 ou SHA-256.

## 7. Comptage des véritables recherches de hashes

| Fonction | Hashes distincts | Exécutions de méthodes | Appels du hash dans ces recherches | Préimages |
|---|---:|---:|---:|---:|
| MD5 complet | 8 | 24 | 37 949 | 0 |
| SHA-256 complet | 4 | 12 | 18 975 | 0 |

Les mêmes cibles servent aux trois branches. Les appels sont comptés, y compris la construction des suites, les valeurs réservées et les vérifications des candidats. Recalculer une même suite dans une autre branche est un coût réel, pas une cible indépendante.

Une référence aléatoire reçoit exactement le même nombre d'appels par cible : elle ne trouve pas non plus de préimage. Deux méthodes sans succès n'établissent pas leur équivalence ; elles ne démontrent aucun gain ici. Les autres cinq fonctions examinées dans d'anciennes campagnes ne sont pas testées dans R19.

## 8. Contre-examen et reproduction

L'audit recalcule 224 712 transitions d'orbites, les 20 témoins initiaux, 324 ajustements scalaires, 24 validations vectorielles positives et 296 contre-exemples vectoriels enregistrés. Il vérifie 68 certificats communs, dont 60 concernent les hashes, et 4608 certificats par coordonnée, dont 4096 concernent les hashes. Ces nombreux certificats sont des contraintes partagées de peu de cibles, pas des milliers d'inversions.

Les erreurs sont contrôlées sur 671 744 bits de prédiction d'apprentissage et 196 608 de réserve, témoins inclus. 69 comparaisons utilisent une référence MD5 scalaire distincte et les quatre candidats SHA-256 finaux sont contrôlés par OpenSSL.

Un exemple explicite montre deux fonctions ayant exactement la même orbite depuis y, mais des préimages de y disjointes. Un autre montre qu'une partie transitoire ne peut être supprimée comme si le hash cible se trouvait déjà sur le cycle. Les certificats dont une ligne nécessaire est retirée sont rejetés.

Neuf exécutions sont rejouées dans une copie ne contenant pas private_control : trois cas linéaires, trois quadratiques communs et trois cas à coefficients distincts. Les champs déterministes et les fichiers d'orbites sont identiques. Les 56 exécutions initiales ne sont pas toutes relancées. Les vérifications sont internes sur le même environnement, pas une expertise extérieure.

Un lot de quatre essais SHA-256 a atteint le plafond externe de 45 secondes après trois reçus terminés. Le dernier cas a été repris seul ; seul son reçu achevé est compté. L'incident est conservé. Aucun processus ne reste actif après la livraison.

## Conclusion

La recherche a essayé une structure différente des relations globales entrée-sortie : des récurrences propres à la cible. Les contrôles positifs montrent des inverses effectifs lorsque cette structure est présente. Les expérimentations sur les hashes ne produisent pas l'inverse recherché.

**La condition finale reste non atteinte.** Ce dossier ne prouve aucune impossibilité générale. Il ne prétend pas avoir testé toutes les mathématiques, contacté des chercheurs, utilisé des agents indépendants ou obtenu une innovation cryptographique.
