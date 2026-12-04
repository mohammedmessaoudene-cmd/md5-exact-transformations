# R10 — Boucle de recherche sur l'inversion du MD5 complet

**Mohammed Messaoudene · 2 novembre 2026 · dossier privé**

## Résultat principal

**L'objectif général n'est pas atteint.** Le protocole demandé est écrit et six
phases de recherche ont été exécutées. Elles comptent 29 recherches achevées sur
12 cibles distinctes de MD5 complet : six verdicts SAT, correspondant à quatre
textes distincts courts, et 23 recherches indécises. Deux appels interrompus
avant un reçu ne sont pas comptés parmi les 29.

Les nouveaux modèles retrouvent notamment deux textes de trois caractères,
chacun dans un domaine de 4096 possibilités. Aucun essai à quatre caractères
ou davantage n'a produit de préimage dans cette campagne. Ces résultats ne
constituent pas une méthode efficace sur les grands domaines recherchés.

Le résultat mathématique supplémentaire est un algorithme exact pour les racines
d'une somme de rotations translatées avec constantes connues. Il est contrôlé
sur 2016 sorties exhaustives de petites configurations et 1000 cas à 32 bits.
Il ne s'agit pas d'un inverse du MD5 complet.

## 1. Mission et différence avec R9

La mission reste : partir du hash, retrouver un texte compatible, puis vérifier
les 128 bits du vrai MD5. La numérotation du texte entier en base 2^21 est gardée.
Le problème n'est pas de rendre le calcul direct plus rapide. Les domaines
réduits restent des contrôles, pas un remplacement de la mission.

R9 avait utilisé le module 2^32-1 pour une équation locale. R10 met explicitement
en relation ce module, les reports des additions, les bornes de mots et les
fonctions logiques, dans des modèles qui conservent toutes les 64 étapes.
Il n'y a aucune copie indépendante d'un mot réutilisé dans ces modèles.
Les recherches R10 portent sur un bloc, de 1 à 55 octets. Elles n'établissent
aucun résultat nouveau pour les messages multiblocs ou pour tout Unicode.

## 2. Ce que la boucle a fait

Le contrôleur conserve le journal après chaque recherche et vérifie chaque témoin
avant de le compter. Il ne reçoit pas le fichier séparé des sources de contrôle.
Les cibles ont été générées avant la sélection des modèles, avec des empreintes
d'intégrité dans TARGET_COMMITMENT.json. Cette séparation n'est pas une validation
par un tiers ni une sandbox de sécurité.

| Phase | Hypothèse, observation ou adaptation | Recherches achevées |
|---|---|---:|
| 1 | Congruences cycliques exactes, entiers et vecteurs de bits | 4 |
| 2 | Même calcul avec parties haute/basse et reports explicites ; comparaison des ordres | 6 |
| 3 | Élimination exacte des variables de report, sans relâcher les égalités | 6 |
| 4 | Référence inverse héritée, sur les mêmes cibles d'exploration | 4 |
| 5 | Sélection du modèle ayant retrouvé la cible exploratoire de trois caractères ; cinq cibles réservées | 5 |
| 6 | Prolongation du modèle sélectionné et de la référence sur deux cibles devenues exploratoires | 4 |

La sélection de phase 5 repose sur le nombre de témoins vérifiés des cibles
explore3/explore4, non sur le seul meilleur chronométrage. Les cinq cibles de
confirmation n'avaient pas été recherchées pendant les phases 1 à 4.
Les prolongations ne constituent ensuite plus une réserve fraîche.

Les consignes appliquées et les observations sont dans LOOP_LEDGER_R10.json.
Le runner peut reprendre les étapes non terminées avec `--all`; il ne redémarre
pas invisiblement une recherche infinie. Son checkpoint ne déclare pas le but
atteint. Les modèles sont construits par le code fourni et les adaptations
restent dans les familles décrites, pas dans toutes les mathématiques possibles.

## 3. Résultats du système complet

| Formulation | Recherches | SAT vérifiés | Indécis |
|---|---:|---:|---:|
| Congruences sur les entiers | 4 | 0 | 4 |
| Parties haute/basse et reports, ordre direct | 10 | 3 | 7 |
| Parties haute/basse et reports, ordre inverse | 3 | 1 | 2 |
| Reports éliminés exactement | 6 | 1 | 5 |
| Modèle inverse hérité | 6 | 1 | 5 |
| **Total** | **29** | **6** | **23** |

Plusieurs SAT désignent le même hash : les quatre cibles effectivement résolues
sont les suivantes.

| Hash complet | Texte | Domaine déclaré | Origine du résultat |
|---|---|---:|---|
| ff44570aca8241914870afbc310cdb85 | J | 16 textes | Trois formes du nouveau dossier |
| 9ee9d85a86f0118c40ba2385bb314fd7 | ME | 256 textes | Référence héritée |
| 449f91cbfbe321cef20a9acc76eb06b7 | GEK | 4096 textes | Nouveau modèle à parties et reports |
| 8303325a9f58e0792bdbc46e96ee4d29 | KOL | 4096 textes | Confirmation du même modèle |

Pour chaque candidat, hashlib et la référence scalaire concordent avec la cible.
L'alphabet @..O et la longueur sont fournis. Les états source et le texte ne sont
pas fournis aux recherches. Les textes GEK et KOL sont retrouvés encore lors du
rejeu de leurs deux requêtes sauvegardées.

Les recherches plus grandes portent notamment sur deux cibles de huit caractères
parmi @..O (2^32 messages chacune) et des textes de 16 et 55 caractères ASCII
imprimables. Elles sont UNKNOWN. Aucun cas général n'est déclaré UNSAT.
Les budgets déclarés vont de 1,5 à 8 secondes par recherche, parfois dépassés
en temps mural natif. Des budgets différents interdisent une conclusion de
supériorité générale entre modèles. Ce sont des sondes, pas une étude exhaustive
de performance ni une preuve que des budgets plus longs ne changeraient rien.

## 4. Le résultat algébrique local

Le sous-solveur reçoit la cible T et les constantes d'une fonction

    F(z)=sum_i ROL_(s_i)((z+c_i) mod 2^w) mod 2^w.

Il retourne toutes ses racines par divisions, PGCD, inverses modulaires et
vérifications exactes. Il ne teste pas successivement les 2^32 entrées dans
les cas courants du contrôle à 32 bits.

Le changement utile consiste à ne pas supposer indépendants les reports des
translations z+c_i. Ils changent aux seuils 2^w-c_i, donc au plus k+1 intervalles
suffisent pour k termes, au lieu d'essayer 2^k configurations de ces reports.
Dans chaque intervalle, la recherche devient une congruence linéaire modulo
2^w-1. Les reports extérieurs et les racines multiples restent explicitement
comptés. La preuve de correction et de couverture est dans DERIVATIONS_R10.md.

**Limite importante :** cela exige des translations c_i connues. Les dépendances
globales de MD5 ne deviennent pas connues par ce changement de représentation.
La technique ne garantit pas non plus un petit nombre de racines pour toutes
les rotations : un exemple enregistré exige 65537 contrôles et possède 54385
racines. Ce contre-exemple empêche d'annoncer un coût constant universel.

## 5. Connexion expérimentale à H24 — clairement séparée

Le sous-solveur permet de reconstruire H24 sans imposer l'ancienne égalité entre
deux translations. W5 et W6 sont maintenant des constantes indépendantes.
512 cibles synthétiques de 128 bits donnent 512 préimages H24 vérifiées, avec
au maximum sept essais observés pour une limite de 32.

Ces trois restrictions restent essentielles : H24 n'est pas MD5 complet ;
la réussite des 32 essais n'est pas prouvée pour toutes les cibles ; les messages
sont des octets bruts. Aucun des 512 n'est un texte UTF-8 valide et aucun ne
produit le même digest sous MD5 complet. Ce résultat est un contrôle de raccordement
local du sous-solveur, pas la réussite de la mission.

## 6. Exactitude des nouveaux modèles complets

Pour une étape, les nouvelles équations introduisent la somme entière T,
le reste U de son addition et la rotation V :

    U=T-2^32*c,                 0<=U<2^32, c=0..3,
    V=B_suivant-B+2^32*d,       0<=V<2^32, d=0..1,
    2^s U = V+(2^32-1)*h,       0<=h<2^s.

Une preuve traite aussi les mots tout à zéro et tout à un. Supprimer les bornes
produit de fausses solutions ; un contre-exemple explicite est sauvegardé.
Les modèles suivants expriment la même égalité sur des mots de 33/34 bits,
puis éliminent les reports qui n'ajoutent pas de contrainte sur le message.
Aucune de ces réécritures n'est annoncée comme un inverse déjà calculé.

La documentation officielle de Z3 signale le coût potentiel du mélange entre
entiers et vecteurs de bits. Cela motive la comparaison des représentations,
mais n'est pas une preuve de la cause des UNKNOWN de cette campagne.

## 7. Efficacité : le contrôle défavorable est conservé

Une référence exhaustive distincte, exécutée après les recherches, retrouve les
petites cibles sans aucune table préparée. Elle est plus rapide dans cette
exécution : GEK demande 1884 hashes et environ 0,001 seconde ; KOL, 3069 hashes
et environ 0,0015 seconde. Les solveurs prennent environ 1,2 à 1,6 seconde pour
ces mêmes témoins dans leurs essais fructueux. Les chronométrages sont descriptifs,
pas des intervalles statistiques.

Les réponses de cette référence ne sont jamais envoyées aux modèles évalués.
Les deux cibles de quatre caractères qu'elle retrouve ne sont pas comptées comme
succès des équations. Ces données n'établissent aucun gain cryptanalytique global.
Le coût interne des solveurs ne doit pas être décrit comme exempt d'énumération
ou de recherche combinatoire simplement parce qu'il ne s'agit pas d'une boucle
Python sur les messages.

## 8. Contre-vérification, reproduction et incidents

- 109 comparaisons MD5 scalaire/hashlib, dont des cas multiblocs pour cette
  référence, sans prétendre que les nouveaux solveurs soient multiblocs.
- 2688 contrôles numériques des nouvelles équations sur des étapes réelles.
- 3076 cas exhaustifs du lemme de rotation à petites largeurs et 16 vérifications
  symboliques des identités de découpage, couvrant les rotations de MD5.
- 20 contrôles à états connus des cinq modèles, vrais et faux hashes, tous conformes.
  Ce sont des tests de traduction, pas 20 inversions supplémentaires.
- 262 aller-retours Unicode, et quatre encodages invalides rejetés.
- 2016 cibles de contrôle local exhaustif et 1000 cas à 32 bits.

La reproduction recalcule les reçus des inverses locaux et H24 dans un nouveau
répertoire : trois fichiers sont identiques octet pour octet ; la synthèse locale
est identique après retrait du seul chronométrage. Deux requêtes complètes de
petit domaine sont rejouées avec succès. Les UNKNOWN ne sont pas tous rejoués.

Le premier audit local a été interrompu par une erreur de clé de métadonnées,
corrigée avant toute conclusion. Deux appels de recherche ont été interrompus
par la limite extérieure ; ils sont archivés sans verdict, puis la boucle a
repris sans effacer les reçus achevés. Des contrôles initiaux avec seulement le
message fixé étaient restés UNKNOWN et sont gardés séparément des contrôles
à trace fixée réussis.

Tous ces contrôles sont internes, sur le même environnement. Il n'y a ni comité
externe, ni certificat vérifié par un autre prouveur, ni nouveauté bibliographique
établie. La revue critique est fournie dans CONTRE_REVUE_R10.md.

## 9. Décision

**CHECKPOINT_GENERAL_NOT_ESTABLISHED.** Les six phases prévues sont terminées.
La mission scientifique reste ouverte : résoudre efficacement le système complet
sur de grands domaines, sans supposer les mots cherchés et sans réponses préparées.

Une question issue du résultat local est d'intégrer l'inversion des rotations
connues comme propagateur exact dans un système où les autres mots deviennent
progressivement déterminés. Il faudrait démontrer que cela élimine une dépendance,
plutôt que déplacer l'inconnue dans les constantes c_i. Cette nouvelle intégration
n'a pas été réalisée dans R10. Aucun travail ne continue après la livraison.

Les sources effectivement consultées, et leur portée, figurent dans SOURCES.md.
