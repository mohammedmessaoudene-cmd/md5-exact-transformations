# R25 — Remonter des contraintes entre segments sans fournir les états

**Mohammed Messaoudene — 8 novembre 2026 — recherche locale privée**

## Verdict

Le protocole a été écrit et exécuté. Le MD5 standard a été modélisé comme un produit
de contraintes exactes; plusieurs variantes de messages bidirectionnels approchent
les probabilités des bits inconnus. Un regroupement exact de relations locales a
également été testé. **La méthode générale d'inversion n'est pas obtenue.**

40 exécutions de recherche portent sur 12 cas préparés, correspondant à **11 hashes
distincts**. Neuf exécutions retrouvent une préimage, mais elles correspondent à
seulement **deux hashes d'un seul caractère parmi seize**. Il n'y a aucun succès
sur les domaines de 4096, 2^128 ou 2^1000 entrées. La référence aléatoire réussit
dans tous les dix essais à seize possibilités, et échoue elle aussi sur les autres.
Les biais et les propositions probabilistes ne sont pas des exclusions prouvées.

## 1. Révision de R24 et nouvelle hypothèse

Le rapport R24 a été relu avec les résultats de segmentation et de spectre. Les
états de chaînage ne sont pas fournis par le digest. Les reconstructions complètes
de Walsh utilisaient toutes les valeurs du petit domaine, et les modèles partiels
n'avaient pas obtenu de préimage réservée. Ces chiffres ne sont pas réexécutés ici.

R25 utilise les SIGNAUX DE CONTRAINTES, pas une tension mesurée sur un dispositif.
Chaque opération possède une table exacte. Des distributions à deux valeurs sont
transmises dans les deux sens entre inconnues. Aucune sortie interne du message
source n'est fournie. L'idée générale est classique en graphes de facteurs; il ne
s'agit pas de l'interpolation d'une nouvelle fonction globale.

## 2. Périmètres réellement calculés

| Message | Bits inconnus | Domaine | Blocs remplis |
|---|---:|---:|---:|
| 1 caractère @..O | 4 | 16 | 1 |
| 3 caractères @..O | 12 | 4096 | 1 |
| 32 caractères @..O | 128 | 2^128 | 1 |
| 125 octets quelconques | 1000 | 2^1000 | 3 |

Les deux premiers domaines ne sont pas des milliards de mots de passe possibles.
Le dernier ne garantit pas un texte UTF-8. Il conserve tous les octets et les trois
blocs MD5, soit 192 mises à jour. La longueur est explicitement connue, y compris
lorsque l'octet terminal vaut zéro. L'entrée peut être numérotée en little-endian,
mais on ne hache pas ses chiffres décimaux.

Les sources sont conservées dans private_control; les cibles publiques ne contiennent
que le digest, le domaine, la longueur et une graine de recherche publique. Les
processus natifs reçoivent le réseau de contraintes et ces réglages, sans la source.
Ce découpage local n'est pas un aveugle organisé par un tiers ni une sandbox.

## 3. Boucle exécutée

### A. Hypothèse de propagation uniforme : quatre essais

Le système exact est compilé, puis des messages sum-product sont transmis avec
un départ uniforme. Tous les bits du digest sont fixés. Aucune des quatre recherches
exploratoires ne trouve une préimage; les marges d'entrée restent à 0.5.

### B. Trois adaptations : douze essais

Des biais faibles, calculés depuis une graine publique sans la source, sont ajoutés.
Des facteurs voisins sont regroupés en relations sur au plus six bits. Une
variable intermédiaire n'est éliminée que si chaque frontière permet au plus une
extension; les nombres de solutions et leur support sont ainsi conservés. Enfin
sum-product et max-product sont comparés. Trois réussites concernent la même cible
à seize possibilités; aucune réussite plus large.

Le modèle monobloc à 128 bits libres passe de 13 852 facteurs à 7 946, avec 5 906
variables internes éliminées. Le modèle à 1000 bits libres passe de 42 524 facteurs
à 25 667, avec 16 857 éliminations. **Ces nombres ne sont pas des bits du message
retrouvés, ni un gain d'inversion.** Les facteurs joints restent de petite portée.

### C. Confirmation après gel : vingt-quatre essais

Trois configurations sont figées : réseau original uniforme, régions/sum-product
avec biais, régions/max-product avec biais. Huit nouveaux cas sont tirés après le
gel (deux par domaine). Un hash à un caractère répète un cas d'exploration; le
recouvrement est conservé et déclaré. Ces huit cas ne sont donc pas huit hashes
jamais rencontrés. Aucun réglage n'est adapté à leurs résultats.

Les six succès de confirmation concernent les deux cas à un caractère. Les dix-huit
autres exécutions n'ont aucune préimage. Les textes J et O sont les deux témoins
courts distincts de l'ensemble de la campagne. Ils ne constituent pas une découverte.

### D. Diagnostic : le hash influence-t-il les estimations ?

Seize diagnostics appariés retirent la contrainte de digest tout en conservant le
réseau et les réglages des quatre cas exploratoires. Aucune différence de marginale
d'entrée ne dépasse 1e-6; le maximum vaut 8.9253e-7. Sur le petit domaine, une
énumération indépendante montre pourtant une préimage unique. La méthode ne
reconstruit donc pas les probabilités exactes de ce problème. Ces comparaisons
sont descriptives, pas une preuve d'indépendance générale et pas des inversions.

## 4. Résultats et coûts

| Bits libres | Exécutions | Exécutions positives | Hashes distincts retrouvés | Référence positive |
|---:|---:|---:|---:|---:|
| 4 | 10 | 9 | 2 | 10 |
| 12 | 10 | 0 | 0 | 0 |
| 128 | 10 | 0 | 0 | 0 |
| 1000 | 10 | 0 | 0 | 0 |

Les 31 autres statuts sont NO_VERIFIED_PREIMAGE_IN_BUDGET, pas UNSAT. Chaque
exécution est plafonnée à 160 passages; certaines se stabilisent plus tôt. Les
candidats sont proposés à partir des estimations marginales et rehashés. Ce sont
des hypothèses, pas des bits prouvés. Les petits succès incluent de l'échantillonnage;
deux essais ont même couvert les seize possibilités en propositions distinctes.

Les recherches comptent **1 521 évaluations de propositions** distinctes à l'intérieur
de chaque exécution, mais avec recouvrements entre exécutions. La référence produit
le même nombre de propositions distinctes par exécution, soit 1 521 aussi. Le
candidat effectue en plus **343 763 277 mises à jour de messages** et
**2 464 434 866 évaluations de termes de lignes de facteurs**. Ces unités logiques
ne sont pas des instructions CPU ni des hashes. Les totaux descriptifs des phases
principales donnent environ 47.7 secondes dans cet environnement, hors compilation,
imports, diagnostics, préparation du protocole et audits. Aucun benchmark statistique
ou gain de vitesse n'est revendiqué.

## 5. Contrôles qui fonctionnent, sans les attribuer à MD5

- 32 graphes sans cycle : marginales concordantes avec 4 352 affectations examinées
  exhaustivement; erreur numérique inférieure à 1e-8.
- Une addition modulaire à 1000 bits : tous les bits de l'entrée sont retrouvés depuis
  la constante et la somme. C'est une chaîne de retenues, PAS MD5.
- Un cycle x=y, y=z, x!=z : zéro solution globale, mais marginales stables à 0.5.
  Cette vérification montre pourquoi stabilité et réussite ne sont pas synonymes.

## 6. Audit du modèle et reproduction

100 messages couvrent les domaines, les zéros et les frontières 55/56/64/125 octets.
Chaque circuit et chaque facteur canonique concorde avec hashlib et avec la trace
scalaire. Les facteurs regroupés sont contrôlés sur les mêmes traces, soit
1 103 124 appartenances à leurs tables.

64 petits systèmes sont examinés exhaustivement pour le regroupement, avec
20 448 affectations examinées dans les espaces originaux et projetés. Les extensions
sont uniques et le support est préservé. Un cas qui aurait deux extensions est
explicitement refusé. Les 3 042 reçus de propositions et de références sont rehashés;
les neuf témoins candidats sont aussi revérifiés par le MD5 scalaire.

Onze fichiers figés n'ont pas changé. Dans une copie distincte ne contenant pas
private_control, l'audit unitaire et huit recherches sont reconstruits depuis les
sources recompilées. Les champs déterministes concordent; seuls les chronométrages
sont exclus de la comparaison. Les quarante recherches ne sont pas toutes rejouées.
C'est une vérification interne sur le même hôte, pas une revue scientifique extérieure.

## 7. Conclusion

Le travail nouveau traite les états intermédiaires comme inconnus reliés par leurs
contraintes. Il n'essaie pas de paralléliser les blocs en oubliant leur chaînage.
Les calculs locaux sont vérifiés, mais leur approximation marginale perd ici
l'information conjointe nécessaire à la récupération. Les petits regroupements
exacts ne réparent pas ce problème dans les essais effectués.

**Aucune méthode générale d'inversion de MD5 n'est établie. Aucun résultat ne prouve
son impossibilité.** Il serait injustifié de compter les petits témoins, les variables
internes éliminées ou la stabilité des probabilités comme un succès total.
Tous les processus expérimentaux sont terminés; aucune poursuite invisible n'est
annoncée. Les méthodes sont classiques et leur nouveauté n'est pas revendiquée.

## Sources

RFC 1321 définit le MD5. Kschischang–Frey–Loeliger (2001) présente les graphes de
facteurs, le calcul des messages et la distinction entre graphes avec/sans cycles.
Le dépôt public hirorylabo/preimage-attacks documente d'autres essais probabilistes
sur les hashes; son code n'a pas été exécuté ou importé ici. Les résultats numériques
propres à R25 proviennent exclusivement des reçus joints. Voir SOURCES.md.
