# R27 — Le découpage réduit-il réellement le coût de résolution ?

Mohammed Messaoudene — 9 novembre 2026 — calcul local privé.

## Verdict

**Aucun procédé général efficace d'inversion MD5 n'est obtenu.** Une partition
résout deux cibles réservées de huit bits, mais ne surpasse pas l'énumération de
leurs 256 possibilités. La politique choisie sur l'exploration ne résout aucune
des dix autres cibles réservées. Une référence résout une cible de seize bits
que cette politique ne résout pas. Il n'y a pas de gain réutilisable établi.

## Ce qui a été lu et repris

Le rapport et la preuve R26 ont été relus. L'équation inverse exacte et les trois
modules de référence sont repris depuis l'archive jointe avec empreintes.
L'élimination des états y était déjà établie; R27 ne la rebaptise pas découverte.
Aucun résultat numérique ancien n'est compté parmi les exécutions de cette campagne.

## Hypothèse et programme exécuté

Le candidat conserve le hash standard entier. Il teste trois modifications :
une traduction SAT explicite; un point de jonction différent des propagations
avant/arrière; une partition publique de deux ou quatre positions de l'entrée.
Le protocole a été écrit avant la campagne exploratoire, après un seul essai
d'installation et un test de fonctionnement du moteur SAT.

Pour n bits, les positions de partition sont floor(i*n/d), i=0..d-1. L'ordre des
valeurs des hypothèses est mélangé par une graine publique sans utiliser la réponse.
Les branches conservent toutes les contraintes. Le moteur est libz3 4.13.3.0.

## Boucle exécutée

1. Audit : 39 hashes multiblocs et limites de remplissage; 40 contrôles solveur à
   données fixées, vrais/faux digests et hypothèses contradictoires; 4 092 valuations
   de partitions sur petits domaines. Ces contrôles ne sont pas des inversions.
2. Un test initial puis 18 comparaisons exploratoires : trois cibles, six réglages,
   2 ou 3 secondes moteur selon le test initial/exploration.
3. Quatre adaptations sur les cibles exploratoires, budget 6 secondes, autour de
   la jonction 32. Aucune adaptation à 16 bits ne conclut.
4. Gel des sources avant les douze cibles nouvelles. Politique retenue :
   partition2/cut0 pour huit bits; monolithic/cut32 au-delà. Référence :
   monolithic/cut0. Les contrôles et résultats de confirmation ne pilotent pas
   de nouvelle sélection.
5. Vingt-quatre recherches de confirmation, deux méthodes par cible.
6. Audit indépendant des témoins, énumération de référence pour n<=16, puis
   copie séparée sans sources privées et rejeu des témoins.

Le choix reste fondé sur seulement trois cibles d'exploration. Ce n'est pas une
recherche optimale des ensembles de décision, ni une comparaison exhaustive de
tous les solveurs. Le programme énumère des hypothèses de partition; l'intérieur
du solveur peut également brancher.

## Comptage

- 47 exécutions de stratégie achevées sur 15 hashes distincts.
- 8 reçus SAT, correspondant à 5 cibles distinctes; 39 exécutions indécises.
- 124 appels internes : 8 SAT, 2 UNSAT, 114 UNKNOWN. Les deux UNSAT sont des branches,
  pas des preuves d'absence de préimage pour un problème entier.
- Deux commandes groupées interrompues au plafond externe; deux exécutions sans
  reçu ne sont pas comptées. Les cas manquants ont été repris seuls.
- Audits, scans exhaustifs et replays sont comptés séparément.

## Confirmation sur de nouvelles cibles

| Bits inconnus | Cibles | Candidat, réponses vérifiées | Référence solveur | Budget moteur par méthode |
|---:|---:|---:|---:|---:|
| 8 | 2 | 2/2 | 1/2 | 4 s |
| 12 | 2 | 0/2 | 0/2 | 6 s |
| 16 | 2 | 0/2 | 1/2 | 6 s |
| 32 | 2 | 0/2 | 0/2 | 8 s |
| 128 | 2 | 0/2 | 0/2 | 8 s |
| 1000 | 2 | 0/2 | 0/2 | 8 s |

Les cibles de douze bits sont stockées sur deux octets avec les quatre bits
supérieurs publiquement nuls. Les autres tailles couvrent tous les bits de leur
longueur. Les cas de 1 000 bits comprennent trois blocs MD5. Aucun état du message
source n'est fourni. La longueur et la restriction n sont connues.

La colonne SAT indique une recherche ayant produit un message vérifié, pas une
preuve d'unicité. UNKNOWN n'est ni absence de solution ni borne de difficulté.
Les limites de 4 à 8 secondes sont des sondes courtes; leurs échecs ne démontrent
pas qu'un solveur ne réussirait jamais. Les messages sont synthétiques et plantés,
donc leur existence est assurée; ils sont générés après gel et conservés séparément.

## Coût réel observé

Sur les deux cibles réservées de huit bits, le candidat prend respectivement
0,595 et 1,004 seconde, construction/parsing/vérification compris mais imports et
lancement Python exclus. La référence solveur prend 2,077 secondes sur la première
et reste indécise au budget de quatre secondes sur la seconde. On ne transforme
pas ce timeout en temps exact ni en ratio d'accélération.

Une simple boucle hashlib qui parcourt TOUTES les valeurs prend environ 0,125 et
0,123 ms pour ces mêmes deux domaines. Elle n'est pas optimisée et ne s'arrête
même pas au premier témoin : le contrôle est favorable au candidat, pourtant le
candidat reste plus lent. Sur les deux domaines de seize bits, les scans complets
prennent environ 38,3 et 42,7 ms. Les scans de douze bits prennent 2,80 et 2,56 ms.
Cinq répétitions descriptives sont enregistrées par cible. Elles exécutent au
total 698 880 hashes; leurs réponses ne sont pas données aux solveurs.

Une référence monolithique résout une cible réservée de seize bits en 1,619 seconde;
le candidat sur cette même cible reste indécis à six secondes. Les deux familles
de résultats interdisent l'annonce d'un avantage uniforme ou statistiquement établi.
Le même hôte est utilisé sans isolation matérielle; ce n'est pas un benchmark
matériel de précision. Les recherches sont séquentielles. Aucun GPU n'est utilisé.

## Explication mathématique du résultat manquant

La bonne propriété à chercher n'est pas «une seule variable x», mais une structure
permettant de décider beaucoup de bits après très peu de choix. Une possibilité
suffisante serait un petit ensemble de r variables dont toute affectation rend
les équations restantes linéaires et exactes. Le coût devient alors
T_reperage + 2^r poly(s), au lieu d'une exploration naïve de 2^n entrées.
Cette idée de conditionnement possède une antériorité. R27 ne trouve PAS ce petit
ensemble pour MD5. Les partitions arbitraires testées ne sont pas des ensembles
prouvés de ce type. D'autres structures pourraient aussi produire un gain.

La preuve, le coût des branches et les limites sont dans PREUVE_ET_CRITERE_DE_COUT.md.

## Audit et reproduction

Tous les huit témoins de résolution sont recalculés par hashlib et la référence
scalaire, avec vérification des hypothèses de leur branche. Les sources figées sont
inchangées. Une copie sans private_control reconstitue 24 requêtes à l'identique
et rejoue trois recherches positives (les deux petites du candidat et celle à
seize bits de la référence). Les autres recherches UNKNOWN ne sont pas rejouées.
Même assistant, même moteur, même hôte : aucune revue indépendante externe.

## Incidents et ressources

L'installation de paquets solveurs supplémentaires a échoué; aucune exécution
de CaDiCaL, Kissat, cvc5 ou d'un autre moteur n'est revendiquée. Le libz3 local
a été utilisé. Deux commandes groupées ont atteint leur plafond externe; leurs
derniers cas manquants ont été repris sans supprimer les résultats précédents.
Un lanceur en processus unique a ensuite évité le surcoût de relance Python.
Le code mathématique et la politique figée n'ont pas changé. L'ordre résiduel
reste public et indépendant des réponses; l'incident est conservé.

## Décision

Le test a exécuté une stratégie plausible et mesuré son coût. Elle ne fournit
pas le procédé général demandé. Le constat n'est ni une impossibilité démontrée,
ni une promesse de succès après davantage de campagnes. Les bénéfices sur quelques
petits cas ne compensent pas leurs coûts face à la référence énumérative.
Aucune nouveauté cryptanalytique ni pourcentage d'avancement n'est revendiqué.
