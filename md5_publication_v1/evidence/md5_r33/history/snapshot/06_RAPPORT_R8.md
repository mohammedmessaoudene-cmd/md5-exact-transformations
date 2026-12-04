# R8 — Poursuite effective de l’inversion MD5

**Mohammed Messaoudene — 1er novembre 2026 — recherche privée**

## Résultat principal

50 tentatives de résolution ont été exécutées sur **12 cibles distinctes de MD5
complet** : 4 tentatives ont produit 4 préimages vérifiées ; 46 sont restées
indécises dans leur budget. Les cibles principales étaient nouvelles et préparées avant la sélection des
formulations comparées ; les cibles complémentaires ont été générées avant leur
résolution. Plusieurs formulations partagent les mêmes
cibles : 50 tentatives ne signifient donc pas 50 cibles indépendantes.

Une construction analytique nouvelle dans ce dossier inverse également une
variante à **21 étapes**, sans table de réponses ni énumération des mots libres.
Elle est exacte pour toutes les sorties de cette variante dans la famille
annoncée. 8192 cibles choisies sans message source préalable donnent 8192
préimages vérifiées ; aucune n'est une préimage du MD5 complet de la même cible.
La nouveauté scientifique de cette construction n'est pas établie.

**L'inversion générale de MD5 complet n'est pas obtenue.** Aucune fonction inverse
globale à coefficients effectivement calculés n'est revendiquée. Les résultats
locaux ne sont pas utilisés pour déclarer cette condition atteinte.

## 1. Objectif inchangé

Recevoir Y, puis obtenir un texte m tel que MD5(UTF8(m))=Y. L'encodage de la chaîne
entière en un nombre X en base 2^21 est conservé. Son calcul ne contient pas le
hash. Une préimage compatible n'est pas nécessairement l'original historique
quand plusieurs messages partagent le même digest.

La vitesse du calcul direct MD5 n'est pas notre critère de réussite. Les mesures
rapportées concernent la recherche d'une préimage et servent à distinguer une
méthode nouvelle d'une énumération ou d'une table préconstruite.

## 2. Quatre préimages du MD5 complet

| Hash cible, 128 bits complets | Texte trouvé | Domaine déclaré |
|---|---|---|
| 2f2bf2b4b4ca8157406aa62645b5fa4a | JLM | 3 caractères parmi @..O : 4096 possibilités |
| 9bcf4d8d9505b23366bd724999235a9f | @IO | 3 caractères parmi @..O : 4096 possibilités |
| ddbeb795e556886b075bd2485c0ddfcb | OCBN | 4 caractères parmi @..O : 65536 possibilités |
| a16dde976b35f79f5777e7f26cca31f2 | @NFF | 4 caractères parmi @..O : 65536 possibilités |

Les 64 mises à jour par bloc et les 128 bits du digest sont conservés. Les textes
sources et les états internes n'ont pas été fournis aux solveurs. Les sorties
sont vérifiées par hashlib, puis par le modèle scalaire séparé dans la reproduction.

OCBN est une cible d'exploration, @NFF une des trois cibles de confirmation à
quatre caractères. Les deux autres cibles de confirmation sont restées indécises,
y compris sous 45 secondes de budget par formulation. Les essais plus longs sur
une cible à cinq caractères restent UNKNOWN sous 60 secondes. Le succès n'est
pas systématique dans le domaine de quatre caractères.

Pour @IO, une réexécution supplémentaire emploie un garde d'accès Python qui
interdit au processus de lire les fichiers de réponses de contrôle. Il ne s'agit
ni d'une sandbox de sécurité ni d'une évaluation en aveugle par un tiers.

## 3. Méthodes effectivement essayées

### Circuit direct, équations inversées et jonctions intermédiaires

Une première comparaison comporte 24 recherches : deux cibles, six formulations
(directe, inversée, point fixe et jonctions à 16/32/48 étapes), deux stratégies du
même moteur Z3. Toutes sont UNKNOWN sous 2 secondes. Ce budget ne démontre pas
leur échec général. Deux formulations sont ensuite poursuivies avec des budgets
plus grands. La version inverse héritée de R7 obtient les quatre témoins ; les
nouvelles formulations ne démontrent pas de supériorité.

### Élimination des états par une relation de point fixe

Remonter les étapes 63..4 depuis Y, avec des mots de message symboliques, donne
l'état qui devrait exister après quatre étapes. Cet état permet d'isoler les
quatre premiers mots. On impose que ces mots reconstruits égalent ceux du message.
Cette formulation est exacte ; le problème de trouver son point fixe demeure.
Elle n'est pas une fonction inverse déjà calculée.

2048 contrôles positifs et 2048 cibles modifiées confirment l'équivalence numérique.
La preuve structurelle repose sur les mises à jour inversibles à mots fixés.

### Élimination numérique du suffixe connu

Pour une longueur et un domaine donnés, les mots de remplissage sont connus.
Lorsqu'ils sont les seuls utilisés dans les dernières étapes, celles-ci sont
remontées numériquement depuis le vrai digest. Quinze étapes sont ainsi éliminées
pour un texte de quatre octets. Il ne s'agit pas d'un hash tronqué : la contrainte
intermédiaire provient des 64 étapes complètes. 2048 contrôles concordent.

Cette transformation n'a pas amélioré les succès des recherches retenues.

### Réutilisation des mots : réduire le nombre d'inconnues

Sur des messages de 16 octets, certaines variantes réduites n'exigent de deviner
qu'un ou deux mots réutilisés, au lieu des quatre mots libres. Sept recherches
réduites H17,H19,H20,H24,H28,H32,H48 et un contrôle H64 sont exécutés sous 5 secondes.
Toutes restent UNKNOWN. La réduction du nombre de variables ne constitue pas une
préimage trouvée et n'est pas une preuve d'un inverse efficace.

### Normalisation des équations et multiblocs

Six recherches supplémentaires changent l'orientation des égalités et l'ordre
de propagation. Elles restent indécises. Deux modèles complets à plusieurs blocs
sont aussi exécutés sur de nouvelles cibles de 56 et 80 octets imprimables :
UNKNOWN sous 6 secondes. L'état de chaînage est conservé explicitement.

Les contrôles à message fixé jusqu'à 80 octets concordent. Les deux contrôles de
120 octets à message fixé restent UNKNOWN, même sous 10 secondes ; ils ne sont
pas comptés comme validés par cette voie. En fixant aussi la trace interne pour
un contrôle unitaire distinct, les résultats SAT/UNSAT sont conformes. Cette
trace n'a jamais été donnée aux recherches de préimages.

## 4. Une fonction inverse analytique pour H21

H21 désigne seulement les 21 premières mises à jour, avec le remplissage et
l'addition finale usuels. MD5 complet en utilise 64 par bloc. Les sorties H21
conservent toutefois leurs 128 bits : aucun bit du digest n'est tronqué.

Famille : messages de 44 octets, avec un préfixe fixé de 28 octets et 16 octets
libres. Les quatre mots libres W7..W10 n'interviennent que dans quatre étapes
consécutives parmi les 21 considérées.

On calcule l'état avant ces étapes depuis le préfixe connu, et l'état après
elles en remontant le digest. Les quatre mots inconnus sont alors déterminés
successivement par :

    W = ROR_s(B_suivant − B_précédent) − A − Phi(B,C,D) − K  modulo 2^32.

La preuve de bijectivité dans cette famille et les conditions exactes sont dans
DERIVATIONS_R8.md. Le code est src/analytic_window.py.

| Contrôle | Résultat |
|---|---:|
| Cibles de 128 bits choisies sans message source | 8192 préimages H21 sur 8192 |
| Mêmes préimages testées sous MD5 complet | 0 correspondance sur 8192 |
| Textes Unicode de la famille contrôlée | 256 récupérations sur 256 |
| Autres fenêtres satisfaisant les hypothèses | 1632 contrôles sur 1632 |

Les préimages des cibles libres sont des octets arbitraires, pas nécessairement
un texte UTF-8. Les 256 tests Unicode sont distincts et gardent un préfixe connu.

À la 22e étape de cette construction, un mot libre est réutilisé : l'inversion
locale n'est plus indépendante. La limite 21 concerne la fenêtre choisie et ses
conditions, pas toutes les méthodes d'inversion possibles.

## 5. Le contrôle exhaustif empêche une fausse annonce de rupture

Un programme de référence parcourt l'alphabet @..O sans table préparée. Il reçoit
les mêmes hashes publics, pas leurs textes sources. Il retrouve les 16 cibles
préparées de longueurs 3 à 6 dans les limites finies correspondantes.

| Longueur | Taille du domaine | Évaluations effectuées avant de retrouver les 4 cibles | Temps observé du contrôle C |
|---|---:|---:|---:|
| 3 | 4096 | 3985 | 0,00048 s |
| 4 | 65536 | 57920 | 0,00675 s |
| 5 | 1048576 | 879864 | 0,10969 s |
| 6 | 16777216 | 15588437 | 1,89930 s |

Ce contrôle est bien de l'énumération. Ses succès ne sont pas attribués aux
équations inverses et ne sont pas des résultats de cryptanalyse générale.
Il montre que les quatre succès de solveur ne démontrent pas ici un gain sur
une recherche exhaustive. Les temps de solveur sont descriptifs : certaines
expériences se sont chevauchées, et aucun benchmark statistique contrôlé entre
formulations n'est revendiqué.

## 6. Contre-examen et reproduction

- 352 comparaisons du modèle MD5 scalaire avec hashlib, dont des messages multiblocs.
- 2048 égalités de point fixe positives, 2048 cibles modifiées rejetées et 2048
  vérifications de l'élimination exacte du suffixe connu.
- 512 contrôles de l'encodage Unicode, y compris les caractères nuls.
- 16 contrôles SMT à message fixé pour les formes point fixe et jonction.
- Quatre familles d'erreurs, 64 contrôles chacune, détectées ; le préfixe déclaré
  est vérifié séparément car changer le préfixe peut produire une autre préimage
  H21 valide mais hors de la famille annoncée.
- Quatre lemmes génériques de rotation/addition vérifiés par Z3 après normalisation.
  Les requêtes monolithiques UNKNOWN ne sont pas effacées ni transformées en preuves.
- Dans un répertoire séparé, les fichiers des 8192 reçus H21 et des 256 cas Unicode
  sont reproduits octet pour octet ; deux synthèses numériques concordent après
  retrait des seuls chronométrages. Les quatre témoins MD5 sont rehashés.

Les recherches SMT elles-mêmes n'ont pas toutes été rejouées. La reproduction
concerne les constructions déterministes et les témoins. Il n'y a pas de revue
externe ni de second prouveur vérifiant les décisions de Z3.

## 7. État final

**But global : non établi.** Les résultats terminés sont des préimages restreintes
vérifiées, une reformulation exacte et un inverse analytique d'une variante
réduite. Ils ne constituent pas une fonction inverse calculée pour tous les
hashes MD5 de textes arbitraires.

La prochaine hypothèse utile doit traiter les réutilisations des mots libres
sans fournir leurs valeurs. Agrandir une table ou changer le nom de la campagne
ne résout pas ce point. Le mandat adapté joint conserve cette condition et ne
revient pas à l'optimisation du calcul direct.
