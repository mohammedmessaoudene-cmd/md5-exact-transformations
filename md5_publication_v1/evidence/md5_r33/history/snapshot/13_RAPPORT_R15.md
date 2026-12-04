# R15 — Sortir de l'expansion dense, tester des exclusions explicables

**Mohammed Messaoudene — 3 novembre 2026 — dossier privé, non publié**

## Verdict

Les sept hashes complets disposent d'une représentation creuse testée, y compris
avec les 128 bits du message encore inconnus. Le programme n'alloue plus la table
globale de 2^k coefficients par signal de R14. Une branche distincte a généralisé
une contradiction MD5 en retirant quatre hypothèses : 124 deviennent 120 et le
cube exclu passe de 16 à 256 messages. Ce noyau est rejoué et audité.

**Aucun bénéfice d'inversion sur les grands domaines des sept fonctions n'est établi.**
La généralisation reste conditionnée par 120 bits supposés; elle est plus lente
que l'énumération du cube. Aucun grand problème de confirmation n'est résolu.
Les méthodes de circuit partagé, coupes et noyaux sont classiques, sans nouveauté
cryptanalytique revendiquée. Le sous-solveur R10 n'est pas activé ici.

## 1. Décision après examen de R14

R14 construit jusqu'à 2^k coefficients par signal, borne k à 10 et rejette des
groupes après 118 hypothèses sur 128. Le coût dépasse l'énumération native dans
ses confirmations. Les chiffres de R14 n'ont pas été réexécutés ni importés comme
mesures R15. Ses quatre modules de graphes ont été repris depuis l'archive jointe,
puis revérifiés dans les nouvelles compilations.

R15 change de représentation : XOR, AND, arêtes complémentées et partage de
sous-expressions. Les additions conservent tous les reports; aucune opération de
hash ni aucun bit de digest n'est supprimé. L'espace initial est lié à la taille
du circuit, pas à toutes les affectations du message. La résolution SAT peut
néanmoins rester exponentielle : la compacité n'est pas une inversion obtenue.

## 2. Coupes locales et adaptation mesurée

Une coupe de quatre variables-frontières manipule au plus 16 valeurs. L'identité
est valable pour toutes leurs valeurs, donc aussi si ces frontières sont liées.
On ne tronque pas un polynôme global : une coupe trop grande conserve le circuit
exact. Une exploration MD5 à six frontières a également été faite; elle n'a pas
justifié son coût supplémentaire.

Sur les graphes à 128 bits inconnus :

| Fonction | Nœuds utiles, circuit partagé | Avec coupes de 4 | Réduction |
|---|---:|---:|---:|
| md5 | 32,966 | 32,709 | 0.780 % |
| sha1 | 52,445 | 52,127 | 0.606 % |
| sha256 | 106,061 | 105,935 | 0.119 % |
| sha512 | 275,803 | 275,632 | 0.062 % |
| blake2s | 67,067 | 66,884 | 0.273 % |
| blake2b | 150,333 | 150,156 | 0.118 % |
| sha3_256 | 144,136 | 144,136 | 0.000 % |

Ces petites diminutions ne sont pas des bits du message retrouvés. La préparation
avec coupes est nettement plus coûteuse. Le candidat figé utilise donc les coupes
seulement lorsque le domaine résiduel possède au plus quatre bits; sinon, le
circuit partagé simple est conservé. Avec quatre bits, les coupes peuvent décrire
le domaine entier de seize messages : ne pas transformer ce cas en gain général.

## 3. Vraies contradictions et retrait d'hypothèses

Sur un hash MD5 de 32 caractères @..O, les 128 bits d'entrée sont libres au départ.
Un préfixe d'essai choisi indépendamment de la source en fixe 124; 16 messages
restent. Le solveur conclut UNSAT et retourne un ensemble d’hypothèses suffisant pour sa
contradiction. Ces hypothèses sont des suppositions du parcours, pas les bons bits cachés.

Le programme a tenté de supprimer h0, h31, h63 et h95. Quatre nouveaux verdicts
UNSAT justifient ces suppressions. La clause finale exclut donc 256 messages sous
120 hypothèses. Les autres groupes du domaine ne sont pas exclus.

Le rejeu final coûte **3.728 s** dans l'exécution conservée.
La référence exhaustive OpenSSL vérifie les mêmes 256 messages en médiane
**0.038338 ms** pour son noyau, ou
**3.997 ms** lancement compris, sur trois répétitions.
Le coût de découvrir la généralisation et les audits s'ajoute au rejeu du candidat.
La série est descriptive, non un benchmark matériel isolé. Elle n'établit aucun gain.

Les premières recherches de noyaux sur les autres fonctions ne suppriment pas
d'hypothèses lorsqu'elles concluent; plusieurs restent indécises. Le cas MD5 est
une exploration unique, pas une généralisation confirmée sur de nouvelles cibles.
La clause est enregistrée dans results/EXCLUSION_MD5_R15.json. Elle reste attachée
au hash, à l'alphabet et à la longueur annoncés; elle n'est pas valable pour un
autre hash. Ce sont des reçus Z3 rejouables, pas des preuves certifiées par un
prouveur indépendant.

## 4. Confirmation après gel, sans nouvelle adaptation du candidat

Les empreintes de onze fichiers du candidat sont figées avant la création de
21 nouvelles cibles. Les textes sources restent dans private_control et ne sont
pas lus par run_case.py. Le garde Python est un contrôle d'accès applicatif, pas
une sandbox ni une évaluation par une tierce équipe.

**42 recherches : 8 SAT vérifiés et 34 UNKNOWN.** Les huit SAT correspondent à
sept hashes distincts, tous issus d'un texte d'un caractère : seize possibilités.
La cible SHA-1 a été trouvée par les deux méthodes. Les domaines de 4096 textes et
les domaines de 2^128 textes restent tous indécis. Les plafonds moteurs sont de
2500 ms pour les petits cas et 4000 ms pour les grands; les temps totaux incluent
préparation, export de la requête, parsing et vérification, mais pas les imports.
Ils peuvent donc dépasser ces plafonds. UNKNOWN n'est ni UNSAT ni une impossibilité.

Dans le tableau, chaque cellule donne **candidat / référence à mots** :

| Fonction | 16 textes | 4096 textes | 2^128 textes |
|---|---|---|---|
| md5 | SAT / UNKNOWN | UNKNOWN / UNKNOWN | UNKNOWN / UNKNOWN |
| sha1 | SAT / SAT | UNKNOWN / UNKNOWN | UNKNOWN / UNKNOWN |
| sha256 | SAT / UNKNOWN | UNKNOWN / UNKNOWN | UNKNOWN / UNKNOWN |
| sha512 | SAT / UNKNOWN | UNKNOWN / UNKNOWN | UNKNOWN / UNKNOWN |
| blake2s | SAT / UNKNOWN | UNKNOWN / UNKNOWN | UNKNOWN / UNKNOWN |
| blake2b | SAT / UNKNOWN | UNKNOWN / UNKNOWN | UNKNOWN / UNKNOWN |
| sha3_256 | SAT / UNKNOWN | UNKNOWN / UNKNOWN | UNKNOWN / UNKNOWN |

La référence utilise les opérations à mots avec simplification, résolution
d'équations, traduction binaire et SAT. Le candidat utilise un circuit partagé
et le même moteur natif Z3. Il ne s'agit pas d'une comparaison avec tous les
solveurs existants. Les essais de confirmation sont séquentiels, avec l'ordre
des méthodes choisi aléatoirement. Il n'y a qu'une cible par famille/taille;
aucune statistique de supériorité générale ne peut en être tirée.

L'énumération native retrouve les réponses des petits domaines plus rapidement
que le candidat. Ses succès sont des références, jamais attribués au traitement
symbolique. Les 14 recherches sur les sept domaines à 2^128 restent UNKNOWN.

## 5. Comptages sans gonflement des résultats

- 58 appels archivés dans results/cases : 42 confirmations, 11 explorations,
  quatre tentatives de généralisation et un rejeu final de noyau.
- Statuts de ces 58 reçus : 9 SAT, 10 UNSAT, 39 UNKNOWN, sur 29 cibles distinctes.
  Les neuf reçus SAT couvrent huit hashes distincts; tous concernent seize textes.
- Trois comparaisons préliminaires sur une cible MD5 de source connue sont dans
  explore_md5.json (trois UNKNOWN); elles sont séparées des recherches aveugles.
- Les contrôles à message fixé, mutants, audits, références et replays de la copie
  séparée ne sont pas ajoutés aux recherches de confirmation.
- Les noms de campagnes ne représentent pas des agents autonomes ni des équipes
  scientifiques. Trois processus locaux ont été utilisés sur une courte exploration;
  aucune mesure de cette exploration parallèle n'est vendue comme benchmark isolé.

## 6. Audit

**392 comparaisons** des circuits avec hashlib et le scalaire hérité couvrent les
sept familles, les deux représentations et les trois longueurs. Les domaines à
un caractère sont exhaustifs; les autres contrôles de circuit sont des échantillons.
**80 petits réseaux aléatoires, 1644 valuations exhaustives au total**, contrôlent
les simplifications, répétitions et compléments des variables.

Les neuf reçus SAT sont rehashés. Les dix exclusions enregistrées sont contrôlées
avec OpenSSL et hashlib : **816 vérifications de membres**, avec recouvrements
entre noyaux emboîtés. Les références OpenSSL, répétées trois fois, totalisent
**175152 évaluations** sur les petits domaines et exclusions. Ce sont des audits
et références, pas des données ou résultats du candidat.

Les 14 contrôles à message fixé (vrai/faux hash) donnent les décisions attendues.
Supprimer le seul bit contradictoire du digest produit sept faux SAT, tous rejetés
par la vérification du hash complet. Les largeurs tronquées, la table globale
hors limite et l'accès au dossier privé sont également refusés. Le changement
abusif de cible d'une clause d'exclusion est couvert par un contre-exemple explicite.

Dans une copie distincte sans originaux privés : sept requêtes à 128 bits libres
sont reconstruites à l'identique, deux petites recherches SAT sont rejouées et le
noyau MD5 final à 120 hypothèses est de nouveau UNSAT. Le contrôle reste interne,
avec le même moteur et le même environnement; aucune validation externe simulée.

## 7. Incidents et ressources

L'installation d'autres moteurs n'a pas abouti (DNS), et le téléchargement direct
d'un moteur supplémentaire a échoué. La bibliothèque locale Z3 4.13.3.0 a été utilisée.
Une erreur initiale de signature dans la reconstruction du message a été corrigée
avant les audits et le gel. Deux lots ont atteint un plafond externe; les cas
sans reçu sont exclus des résultats achevés puis repris séparément. Les archives
INCIDENTS_R15.json et ENVIRONMENT.json en conservent la portée.

Aucun agent extérieur, GPU, service distant payant, contact ou publication n'est
revendiqué. Aucun processus de cette campagne ne reste en cours après livraison.

## Conclusion

Le coût d'une expansion dense a été retiré de la représentation initiale, et une
contradiction a pu être généralisée sans cette expansion. **La recherche complète
n'en devient pas encore efficace.** Les 120 hypothèses restantes et le coût du
solveur empêchent de présenter ce résultat comme une réduction utile à grande
échelle. Cette réalisation n'apporte pas le bénéfice demandé pour chacune des
sept fonctions. Elle ne prouve pas qu'un tel bénéfice soit impossible.
