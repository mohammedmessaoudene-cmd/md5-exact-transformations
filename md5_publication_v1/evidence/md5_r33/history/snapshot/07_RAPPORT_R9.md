# R9 — Recherche d’une préimage de MD5 complet

**Mohammed Messaoudene · 2 novembre 2026 · dossier privé**

## Résultat principal

**L’objectif général n’est pas atteint.** La boucle R9 a été exécutée, avec des
changements de représentation et de stratégie. Ses nouvelles méthodes n’ont
fourni aucune préimage de MD5 complet sur les cibles testées. Un solveur de
référence hérité retrouve un texte très court; ce témoin ne constitue pas une
nouvelle méthode. Deux constructions utiles sont obtenues pour des variantes
réduites, clairement séparées du but général.

Les reçus comptent **50 appels de solveur achevés** : 48 concernent neuf cibles de
MD5 complet et deux la frontière réduite H22. Parmi les 48 appels complets,
21 donnent des solutions artificielles de modèles relâchés, toutes rejetées au
contrôle du vrai MD5; 26 restent indécis; un contrôle hérité retrouve `I@A`.
Une tentative additionnelle interrompue au niveau du processus n’est pas comptée
comme un appel achevé. Les appels réutilisent certaines cibles; il ne s’agit pas
de 50 échantillons indépendants. Voir `SEARCH_LEDGER_R9.json`.

## 1. Ce qui a changé dans cette campagne

La condition scientifique reste : recevoir le hash et retrouver un texte
compatible, sans table préparant déjà toutes les réponses ni énumération
exhaustive du domaine. La représentation Unicode en base 2^21 est conservée.
Un hash seul ne distingue pas nécessairement l’original historique d’un autre
message compatible.

R9 ne se limite pas à augmenter les délais de R8. Quatre pistes sont exécutées :

| Piste | Action réelle | Résultat |
|---|---|---|
| Fenêtres et masques | Construire les états nécessaires en annulant certaines interactions | Inverse exact H23; construction H24 vérifiée, pas MD5 complet |
| Réutilisations des mots | Résoudre les compatibilités, puis réintroduire progressivement leurs égalités | Modèles relâchés rejetés; système complet indécis |
| Retenues | Circuits carry-save et préfixes parallèles, puis contraintes bit à bit | Identités vérifiées; recherches complètes indécises |
| Moteur différent | Modèle linéaire entier avec SciPy/HiGHS | Traduction contrôlée; aucune préimage obtenue |

Le protocole complet est `GIGA_PROMPT_R9.txt`. Les rôles de construction et de
contre-examen sont internes : aucun comité scientifique externe n’est simulé.

## 2. Une construction inverse pour H23

Une autre famille de messages permet de coupler deux fenêtres de calcul.
Certains états sont volontairement construits avec tous leurs bits à 1. Les
fonctions logiques correspondantes cessent de dépendre de certaines inconnues.
Les mots du message sont ensuite isolés par rotations et soustractions.

**Une preuve constructive donne une préimage pour chaque cible H23 de 128 bits.**
4096 cibles choisies sans message source préalable donnent 4096 réponses correctes.
Le message comporte 40 octets; seuls 16 octets sont fixés, les 24 autres sont
reconstruits. Il ne s’agit pas du même domaine que H21 dans R8.

Les 4096 candidats donnent zéro correspondance avec MD5 complet pour les mêmes
cibles. Aucun des 4096 n’est un texte UTF-8 valide dans cet échantillon. Ce
résultat est donc un résultat sur octets bruts et variante réduite, pas une
solution au but textuel général.

Source et reçus : `src/masked_bridge.py`, `results/masked_bridge_*.json`.

## 3. Une réutilisation supplémentaire traitée dans H24

Une seconde construction choisit au contraire deux états égaux à zéro. Le mot
réutilisé par la 24e mise à jour devient alors calculable sans connaître l’entrée.
En ajustant deux constantes publiques, la compatibilité restante se ramène à

    z + rotation_gauche_5(z) = T modulo 2^32.

Cette équation est résolue à travers la congruence

    33 z = T + e modulo (2^32−1), avec e dans {0,1}.

Les racines possibles sont calculées par inverse modulaire puis contrôlées dans
l’équation initiale. Pour cette rotation, au plus quatre candidats algébriques
sont contrôlés. Le cas particulier du mot tout à 1 est explicitement conservé.
Le sous-solveur est aussi vérifié exhaustivement sur de petites tailles.

Lorsque le paramètre public ne donne pas de racine, le programme le modifie et
recalcule la frontière inversée. Les 4096 cibles H24 sont toutes résolues avec
au plus neuf essais observés; la limite déclarée du programme est 32. La moyenne
est 1,771484375 essai. **Une preuve que ces 32 essais suffisent pour toute cible
possible n’est pas établie.** Chaque réponse produite est en revanche vérifiée.

Là encore : zéro correspondance sous MD5 complet; aucun candidat UTF-8 valide
dans l’échantillon. Ce ne sont pas des pourcentages de résolution de MD5.
Les deux constructions locales n’ont pas de nouveauté scientifique établie.

Source et reçus : `src/cyclic_bridge.py`, `results/cyclic_bridge_*.json`.

## 4. Le transfert aux 64 étapes a été tenté, pas seulement annoncé

Les états utilisés par la construction cyclique paramètrent une famille de
2^128 messages bruts distincts de 40 octets. Pour les véritables 64 étapes, les
mots reconstruits sont réemployés à toutes leurs occurrences. Les quatre
contrôles internes restent des inconnues à résoudre : ils ne sont pas fournis.

Deux nouvelles cibles MD5 complètes ont été préparées après la construction du
modèle et avant la résolution, sans transmettre leurs contrôles au solveur.
Les orientations directe et inverse restent UNKNOWN dans leur budget. Les
contrôles à paramètres fixés confirment la cohérence des modèles : le vrai hash
est accepté, le hash volontairement altéré est rejeté.

`src/cyclic_full64.py` contient le transfert exact; les résultats sont dans
`results/cyclic_full_*.json`. La cible générale n’est pas remplacée par H24.

## 5. Boucle fermée sur les égalités de réutilisation

Le modèle initial autorise provisoirement des copies différentes d’un mot à
certaines de ses occurrences. Il conserve 64 mises à jour et une cible de 128
bits, mais ce n’est pas encore nécessairement le vrai MD5.

Chaque modèle SAT est traité comme une proposition : reconstruire le message,
calculer son vrai MD5 et, en cas d’échec, identifier les copies divergentes.
La prochaine itération restaure une partie des égalités requises. Les priorités
« tôt », « tard » et « plus forte divergence » ont été comparées.

Sur une cible de 55 caractères ASCII imprimables, une stratégie a trouvé des
modèles artificiels avec jusqu’à 36 égalités de mots rétablies; le niveau 40,
puis le système complètement couplé, restent indécis. **Ce nombre ne signifie
pas que 36/42 de la cryptanalyse est résolue.** Les contraintes restantes
concentrent potentiellement toute la difficulté.

Une adaptation incrémentale a aussi été exécutée : après un délai dépassé, le
programme retire seulement le dernier ajout non conclu et essaie un groupe
plus petit, jusqu’à l’égalité de bits isolés. Il n’a pas produit de préimage.
Les 21 modèles artificiels SAT sont tous conservés et vérifiés comme rejetés.

Sources : `cegar.py`, `incremental.py`, `adaptive_reuse.py`.

## 6. Retenues et système linéaire entier

Les variantes carry-save et préfixe parallèle changent les circuits d’addition,
pas le nombre d’étapes ni le hash. Deux requêtes symboliques concluent UNSAT pour
la négation des identités. 10000 tests numériques de chacune concordent aussi.
Les recherches complètes, y compris sur un domaine de 2^32 messages de huit
caractères, n’ont pas fourni de réponse dans les budgets exécutés.

Un second moteur, HiGHS via SciPy, reçoit un système linéaire entier. Les bits
logiques sont contraints à 0/1; les retenues de la somme de quatre termes sont
entières entre 0 et 3. Sur 55 caractères, le modèle compte 12218 variables et
10807 contraintes. Vingt-huit traces connues satisfont exactement toutes ses
lignes. Les deux recherches de préimage exécutées restent indécises.

Toute solution numérique devrait être contrôlée sur les contraintes entières
et rehashée avant acceptation. Aucune solution fractionnaire n’est présentée
comme un texte. Voir `milp_model.py` et `results/milp_*.json`.

## 7. Contrôle de référence : une préimage complète, mais pas une découverte

Le solveur inverse hérité retrouve

    4520672086528118eb3b8649021a03ee -> I@A

La longueur trois et l’alphabet @..O sont fournis, soit 4096 entrées possibles.
`hashlib` et les deux représentations scalaires concordent. Ce contrôle positif
indique que l’environnement et la validation des témoins fonctionnent. Il ne
montre aucun progrès de l’une des nouvelles méthodes sur le système général.

## 8. Audit, incidents et reproduction

L’audit inclut : 142 comparaisons de MD5 complet entre trois représentations,
10000 inversions de pas, 10000 contrôles de chacun des deux circuits d’addition,
512 aller-retours de l’encodage Unicode, les 8192 témoins réduits revérifiés avec
une autre organisation des registres, et tous les modèles relâchés SAT.

Les contrôles à données fixées, vraies et fausses cibles, sont séparés des
recherches de préimage. La bibliothèque native locale Z3 4.13.3.0 a été utilisée;
l’installation réseau de modules supplémentaires n’a pas abouti. Un lot de
quatre prolongations a atteint sa limite murale : trois reçus étaient terminés,
le quatrième a été repris séparément et a rendu UNKNOWN. Un contrôle à message
fixé du circuit de préfixe a d’abord dépassé deux secondes; la reprise a donné
les verdicts attendus. Les incidents sont documentés, pas effacés.

Les deux fichiers de reçus réduits ont été reproduits octet pour octet depuis
un répertoire temporaire. Le témoin complet a aussi été rehashé. Les longues
recherches de solveur ne sont pas toutes rejouées. Cette reproduction reste sur
le même hôte, par le même assistant; ce n’est pas une validation externe.
Les temps de recherches parallèles sont descriptifs, pas des benchmarks.

## 9. Décision et résultat restant à établir

La campagne produit une construction H23 prouvée, une construction H24 avec
retours vérifiés et limite d’essais déclarée, des modèles complets supplémentaires
et un journal de raffinements réellement exécutés. **Aucune nouvelle méthode
ne résout efficacement MD5 complet dans les expériences achevées.**

Le problème restant n’est pas de renommer les caractères en nombres, ni de
remplacer la courbe par un polynôme. Il est de résoudre les compatibilités des
mots réutilisés sans recevoir leurs valeurs. Le transfert cyclique en fournit
une formulation exacte sur une grande famille, mais pas sa solution.

Une prochaine hypothèse issue des résultats consiste à coupler les congruences
modulo 2^32−1 avec les contraintes de reports et de masques au lieu de convertir
immédiatement l’ensemble en un circuit binaire générique. Cette variante précise
n’est pas présentée comme exécutée. Les autres branches décrites ci-dessus le sont.

L’état enregistré est `GENERAL_METHOD_NOT_ESTABLISHED`. Ce constat ne démontre
aucune impossibilité universelle et n’autorise aucune annonce de réussite finale.
Aucun travail ne continue en arrière-plan après cette livraison.
