# R12 — Inversions locales devenues relations symboliques dans les hashes complets

**Mohammed Messaoudene — 2 novembre 2026 — dossier privé, non publié**

## Verdict

Les inverses élémentaires et natifs examinés sont maintenant utilisables avec des
frontières inconnues dans les sept graphes complets. Leur application est vérifiée
par des identités, des contrôles de conservation et des extractions concrètes.
**Ce progrès de représentation n'a pas établi de bénéfice réutilisable d'inversion
complète, sur chacune des familles.** Le sous-solveur arithmétique R10 reste distinct
et compte zéro activation dans ces graphes. Aucune nouveauté scientifique n'est
revendiquée pour les substitutions et identités classiques utilisées.

La mission reste recevoir un hash Y et produire un texte m vérifiant Hash(UTF8(m))=Y.
Accélérer le calcul direct ou transformer un test réduit n'est pas le critère.

## 1. Ce qui a changé depuis R11

R11 utilisait les inverses locaux essentiellement lorsque les autres arguments
étaient numériques. R12 remplace un mot inconnu par une expression d'autres mots
encore inconnus. Cette expression est propagée à chaque usage du mot, sans donner
ses valeurs, sans supprimer le calendrier, ni le remplissage, ni les contraintes
de texte. Un certificat décrit chaque pivot et l'équation exactement remplacée.

Exemple MD5, tout modulo 2^32 :

    Y = B + ROL_s(A + Phi + W + K)
    W = ROR_s(Y - B) - A - Phi - K.

A,B,Phi,Y peuvent rester inconnus. W n'est alors pas numériquement retrouvé : il
est relié à ces inconnues par une formule exacte, réutilisée dans tout le modèle.
Les 64 étapes MD5 sont maintenues sous une forme équivalente. Les nombres d'étapes
propres aux autres standards sont conservés, pas tous artificiellement ramenés à 64.

Les implémentations instrumentées enregistrent également l'injection des mots
SHA-1/SHA-2, les mélanges G de BLAKE2 et les lignes chi de Keccak. Les frontières
internes sont symboliques. Un digest SHA3 ne donne pas l'état complet de 1600 bits.

## 2. Applicabilité concrète sur un grand domaine

Extraction sur des textes de 32 caractères @..O : 2^128 possibilités. Les chiffres
ci-dessous comptent des substitutions, PAS des mots récupérés ni une réduction
de l'entropie du texte.

| Fonction | Pivots symboliques totaux | Mots du message exprimés symboliquement | Symboles restant déclarés |
|---|---:|---:|---:|
| md5 | 171 | 8/8 | 311 |
| sha1 | 371 | 8/8 | 577 |
| sha256 | 748 | 8/8 | 1287 |
| sha512 | 954 | 4/4 | 1653 |
| blake2s | 463 | 8/8 | 589 |
| blake2b | 538 | 4/4 | 647 |
| sha3_256 | 974 | 4/4 | 2730 |

Pour SHA3, 600 pivots correspondent à l'inversion symbolique de 120 lignes chi,
et les autres à des substitutions élémentaires. Les quatre mots du message ne
sont pas connus ; leur incertitude est reportée dans d'autres expressions.
Les certificats complets sont dans provenance/NATIVE_*_CERTIFICATE.json.

Le détecteur de la famille R10 a été exécuté séparément : **zéro activation**.
Il serait incorrect d'attribuer ces substitutions classiques à une intégration
réussie de son énumérateur de racines. Le résultat d'applicabilité concerne les
inverses natifs décrits dans DERIVATIONS_R12.md.

## 3. Boucle effectivement exécutée

1. Élimination symbolique élémentaire, avec comparaison au modèle original et à
   l'élimination directe classique : 84 appels sur 28 cibles exploratoires.
2. Priorité aux mots du message et inverse chi : 16 appels sur des cibles précédentes.
3. Inverses natifs d'étapes et de mélanges, audit, gel du code, puis nouveau lot :
   56 appels sur 14 cibles.
4. Prolongation des comparaisons sur les sept cibles à 2^128 textes :
   14 appels, paramètre de délai 30 000 ms.
5. Les contrôles ont montré que l'élimination peut ralentir la propagation. Une
   adaptation conserve donc toutes les équations directes et ajoute les relations
   inverses comme conséquences redondantes. Nouveau gel puis nouvelles cibles :
   28 appels sur 14 cibles.
6. Reproduction des reçus, rehash des témoins, contre-examen et décision.

Il ne s'agit pas de 198 méthodes indépendantes ou de campagnes R100/R200. Plusieurs
appels partagent la même cible. Les transformations classiques sont les contrôles
appropriés et ne sont pas rebaptisées innovations.

## 4. Résultats complets

**198 appels achevés sur 56 cibles distinctes.**
Verdicts : {'SAT': 4, 'UNKNOWN': 194}. Les contrôles à messages ou traces fixés sont exclus de
ce compte, de même que les contrôles exhaustifs et les replays.

| Fonction | Appels | Cibles distinctes | SAT vérifiés | UNKNOWN |
|---|---:|---:|---:|---:|
| blake2b | 28 | 8 | 0 | 28 |
| blake2s | 28 | 8 | 0 | 28 |
| md5 | 28 | 8 | 2 | 26 |
| sha1 | 28 | 8 | 2 | 26 |
| sha256 | 28 | 8 | 0 | 28 |
| sha3_256 | 30 | 8 | 0 | 30 |
| sha512 | 28 | 8 | 0 | 28 |

Les seules préimages de recherche enregistrées sont les suivantes :

| Fonction | Hash complet | Texte trouvé | Taille du domaine déclaré |
|---|---|---|---:|
| md5 | `0d61f8370cad1d412f80b84d143e1257` | `C` | 16 |
| md5 | `c6acc5eb0596138dc4ae5a2c3108bbb6` | `LMG` | 4096 |
| sha1 | `d160e0986aca4714714a16f29ec605af90be704d` | `L` | 16 |

Un même hash SHA-1 a été résolu avec deux formulations ; il n'est compté qu'une
fois parmi les cibles. Les messages sources n'ont pas été transmis aux solveurs.
Le message est reconstruit depuis leur modèle, vérifié sur le graphe initial,
puis rehashé avec hashlib et la référence scalaire séparée.

Première confirmation : {'UNKNOWN': 56}.
Prolongations 30 secondes : {'UNKNOWN': 14}.
Confirmation des conséquences redondantes : {'UNKNOWN': 28}.

Les petits résultats de l'exploration n'établissent donc pas un gain confirmé
pour les formulations natives sur les réserves. Aucun grand domaine n'est déclaré
résolu. Les résultats UNKNOWN ne sont pas des preuves d'absence de préimage.

## 5. Domaine et protocole

Toutes les recherches portent sur un seul bloc rempli et le digest standard entier.
Le domaine de caractères est @ABCDEFGHIJKLMNO, avec des longueurs 1,3,8,32 :
4,12,32,128 bits libres. Il ne couvre pas tous les textes Unicode. La numérotation
Unicode réversible est conservée et auditée, sans être considérée comme une attaque.
Les références scalaires multiblocs sont testées, pas l'inversion multibloc R12.

Les fichiers publics ne contiennent que le hash, la longueur, l'alphabet implicitement
fixé dans le code et l'identifiant. Les sources synthétiques sont dans des fichiers
private_control séparés. Un garde Python interdit leur ouverture par les résolveurs.
Ce n'est pas une sandbox, ni une évaluation en aveugle par un tiers indépendant.

Le premier lot confirm a été généré après FROZEN_CANDIDATE. Le lot lemmas_confirm
suit FROZEN_LEMMA_CANDIDATE. Les empreintes de tous les fichiers gelés sont encore
conformes. Les prolongations utilisent les mêmes grandes cibles que la première
confirmation ; elles ne sont pas de nouveaux échantillons indépendants.

## 6. Mesures et références

Paramètres de délais utilisés : [2500, 4000, 30000] millisecondes.
Les budgets s'appliquent au moteur de résolution. Construction, transformation,
parsing et interruption différée peuvent augmenter la durée totale. Les reçus
séparent ces phases et incluent la validation finale dans le total R12 ; les
imports communs restent exclus. Aucun ratio de vitesse ne convertit un timeout
en durée de résolution. Les recherches principales sont séquentielles ; quelques
contrôles légers et préparations ont eu lieu pendant les prolongations, sans
isolation CPU stricte. Ce dossier n'est donc pas un benchmark matériel de précision.

Un contrôle explicitement exhaustif sur les petits domaines retrouve
28 cibles en
21641 évaluations au total.
Il sert de référence, pas de résultat du traitement inverse. Ses réponses ne sont
pas utilisées pour les recherches. Les petits témoins ne suffisent pas à revendiquer
un gain cryptanalytique ou une méthode évitant la recherche générale.

## 7. Audit et incidents

- 140 comparaisons scalaires contre hashlib, avec Unicode, frontières de blocs et
  messages multiblocs ; toutes concordent.
- 14 identités élémentaires et 21 identités natives contrôlées sur mots arbitraires
  par Z3 : négations insatisfiables. Les sources des requêtes sont conservées.
- chi vérifié sur les 32 lignes possibles d'un bit, avec argument bit par bit.
- 256 comparaisons SAT/UNSAT de petits graphes contre leur table exhaustive.
- 144 configurations complètes contrôlées par traces et reconstructions d'alias.
  Les 144 contrôles à trace fixée donnent SAT et les contradictions de domaine
  donnent UNSAT. Ce sont des contrôles de traduction, jamais des préimages.
- Sur les contrôles sans trace mais avec message fixé, 176
  verdicts restent UNKNOWN au délai de 150 ms. On ne les transforme pas en validations.
  L'audit initial avait été interrompu par une assertion trop forte attendant SAT :
  le cas, son code et le correctif de comptage sont conservés dans incidents/provenance.
- La variante à conséquences redondantes passe séparément 28 décisions attendues
  à message fixé, vrai/faux hash, avec un budget différent de 2 secondes. Ce n'est
  pas une comparaison chronométrique équitable avec l'audit précédent.
- Sept contrôles négatifs détectent les erreurs volontairement introduites ou les
  violations de portée : signe, équation, domaine, chi, digest tronqué, encodage,
  accès accidentel aux sources privées.

Les contrôles et décisions proviennent du même assistant, du même hôte et d'un
même moteur Z3. Il n'existe pas de certificat vérifié par un second prouveur.
Les identités algébriques et la preuve de substitution accompagnent les tests.

## 8. Reproduction

La copie distincte reconstruit 140 reçus de graphes,
14 requêtes de lemmes et rehashe
4 enregistrements SAT de recherche. Le reçu déterministe
est identique octet pour octet : `aec4ad04d1e213e047791ca23f0c79ade19ad682e6bb6ef149c0755f33aa520f`.
Les recherches longues UNKNOWN ne sont pas toutes relancées. Les replays de succès,
lorsqu'ils existent, sont consignés séparément et ne deviennent pas de nouvelles
cibles. La reproduction reste locale, pas une validation externe indépendante.

## 9. Comment avancer sans confondre reformulation et découverte

Le blocage constaté n'est plus l'impossibilité logicielle d'écrire un inverse avec
frontières inconnues : ces relations sont exportées et auditées. Il reste à en tirer
une réduction effective de la recherche. Des conséquences redondantes peuvent
maintenir la propagation directe, mais n'ont pas établi le gain final ici.

La prochaine hypothèse devrait prouver qu'une relation dérivée réduit un domaine
ou apprend une exclusion nouvelle dans le système couplé, sans connaître les états.
Elle doit être comparée à l'élimination classique déjà disponible dans les solveurs,
avec de nouvelles cibles après adaptation. Recompter les mêmes substitutions, agrandir
une table de cibles ou supposer des constantes inconnues ne répondrait pas à ce critère.

**Bilan : applicabilité symbolique vérifiée pour les inverses précisés ; avantage
réutilisable sur chacun des sept hashes complets non établi ; inversion générale
non obtenue ; aucune impossibilité générale déduite.**

Les sources primaires et les antériorités sont détaillées dans SOURCES.md. Le code
et les reçus justifient nos mesures, pas les publications externes.
