# R33 — Prompts spécialisés et élimination exacte des supports MD5

**Date : 4 décembre 2026. État scientifique : OPEN. Méthode générale d’inversion trouvée : non.**

La demande de prompts a été concrétisée : neuf modules, un prompt maître,
une mémoire compacte du projet et une attribution effective des tâches à
Astra Pro, Sol, Luna et Terra. La série a ensuite été appliquée à une expérience
nouvelle par rapport à la sonde R32 : construire et joindre réellement les
ensembles d’affectations autorisées, puis conserver de quoi reconstruire une
solution. Une adaptation motivée par les premiers résultats a également été
exécutée. Aucun des quatre essais de recherche n’a produit de préimage.

## 1. Livrables et exécution réelle

- `SERIE_PROMPTS_MD5_MODELES.txt` : les neuf modules complets, numérotés 0 à 8.
- `PROMPT_MAITRE_MD5.txt` : point d’entrée compact pour leur enchaînement.
- `prompts/CONTEXTE_COMPACT.txt` : mémoire R3–R33, résultats et limites.
- `results/TEAM_EXECUTION.json` : modèles demandés, agents confirmés et travail livré.
- `results/LOOP_LEDGER_R33.json` : modules exécutés et décisions des deux cycles.
- `engine/` : moteur, protocoles gelés, sources de référence, cibles et reçus.
- `audit/` : contrôles indépendants, contre-exemples et contre-revue.

Le coordinateur de cette conversation a assuré les dérivations, la correction
du comptage mémoire, l’exécution des quatre essais et l’adaptation. Sol
(`gpt-6.2-sol`, effort `xhigh`) a écrit le moteur initial et le programme pilote.
Son tour s’est terminé par une erreur de plateforme signalant un risque cyber
possible ; il n’a pas été relancé et aucune exécution non livrée ne lui est
attribuée. Luna (`gpt-6-luna`, `high`) a fait l’audit documentaire et la mémoire
compacte. Terra (`gpt-6.1-terra`, `high`) a réalisé les contrôles indépendants.

Ce routage est un choix de travail, pas une mesure de supériorité des modèles.
Aucun comité humain ni autre compte ChatGPT Pro n’a été consulté. Le critère
scientifique ne dépend ni de la longueur du prompt ni du nombre d’agents.

Les modules organisent : coordination ; audit de l’historique ; hypothèse et
coût ; connexion au MD5 complet ; réalisation ; contre-revue ; adaptation ;
validation du gain ; conservation de l’état. Les opérations de cette campagne
ont été exécutées dans le contexte actif de cette conversation. Une reprise
future doit lire les reçus et respecter le même critère de succès.

## 2. Historique effectivement contrôlé

Le registre R32 contenait 29 rapports numérotés R3–R31 et deux annexes, soit
31 rapports et 332 550 octets. Leur intégrité a été vérifiée à nouveau :
31 empreintes identiques. Les 31 textes sont copiés dans `history/snapshot/`
pour rendre ce contrôle reproductible sans retrouver leur ancien emplacement.
Cela ne signifie pas que les anciennes expériences ont toutes été réexécutées.

La revue ciblée de cette campagne a utilisé les synthèses R32 ainsi que les
preuves et descriptions directement pertinentes de R25 et R29. Elle distingue
les résultats déjà établis de ce qui était encore à tester :

- R25 avait déjà des facteurs exacts, de petites jointures locales et des
  approches de messages. Les refaire seuls n’aurait pas constitué une avancée.
- R29 disposait d’une projection existentielle exacte ; une élimination
  symbolique ne prouvait pas que sa réalisation serait moins coûteuse.
- R30 avait un bénéfice constant mesuré sur un domaine de quatre octets,
  avec parcours de tous les candidats. Ce résultat ne devenait pas une
  inversion générale.
- R32 avait calculé l’évolution des portées de facteurs et des tailles denses
  théoriques pour certains ordres. Les énormes tables correspondantes n’avaient
  pas été construites. Ces observations ne bornaient pas tous les ordres,
  toutes les simplifications ni toutes les représentations creuses.

R33 devait donc manipuler les valeurs des relations, enregistrer le travail
réel de jointure et maintenir une reconstruction. C’est ce qui a été fait.


Une reprise programmée antérieure porte aussi le libellé R33, avec un paquet
annoncé MD5_R33_SUPPORTS_PROJETES_CHECKPOINT.zip. Le service rapporte un contrôle
de corrélations locales (62 configurations et 5 contrôles positifs), ainsi
qu’un échec de sauvegarde. Seul ce compte rendu est accessible ici ; le paquet
n’a pas été récupéré et ces essais ne sont pas comptés comme audités ou refaits.
Cette branche est consignée séparément dans history/PARALLEL_BRANCH_NOTE.json.
L’identifiant stable de la présente campagne est R33_PROMPTS_MODELES_SUPPORTS.
Les deux branches ne doivent pas être fusionnées par leur seul numéro.

## 3. Domaine et modèle exacts

L’entrée est un entier de 32 bits encodé en quatre octets little-endian.
La sortie est le digest MD5 complet de 128 bits. Les 64 étapes, le bourrage,
l’état initial et l’addition finale sont conservés. Il s’agit donc du vrai MD5
sur un domaine restreint de messages, et non d’un MD5 à moins d’étapes.

Le même mot inconnu M0 est utilisé aux étapes 1, 20, 42 et 49. Créer quatre
inconnues indépendantes à ces emplacements aurait changé le problème ; le
programme vérifie qu’elles sont reliées au même mot. Les bits internes de
portes et retenues sont des inconnues auxiliaires, pas des bits supplémentaires
de message.

Le graphe initial contient 12 956 facteurs et 19 612 variables booléennes non
constantes. Fixer les 128 bits de sortie laisse 19 484 variables de portée.
Deux messages de quatre octets ont été tirés avec `secrets.token_bytes` après
le gel du protocole. Le programme de résolution n’a reçu que leurs digests.
Les messages sources ont été conservés séparément pour l’audit. Cette séparation
est logique ; elle n’est pas un dispositif de confidentialité ou un aveuglement
par une équipe externe.

Le modèle MD5 suit la spécification publique : [RFC 1321](https://www.rfc-editor.org/rfc/rfc1321.html).
Cette référence justifie l’algorithme utilisé, pas une affirmation de sécurité
actuelle de MD5.

## 4. Ce que fait l’élimination

Pour une variable interne z, le moteur rassemble toutes les relations qui
la contiennent. Si leur conjonction est R(u,z), la relation transmise est :

P(u) = R(u,0) OU R(u,1).

Il s’agit d’une projection existentielle exacte. Chaque ligne u conservée
possède un témoin z. Stocker ce choix permet de reconstruire les valeurs
éliminées en parcourant les étapes en sens inverse, si la contraction termine.
Une relation vide prouve une contradiction ; un budget épuisé ne le fait pas.

Les jointures sont indexées sur les colonnes communes. Le nombre de paires
compatibles est compté avant matérialisation. Comme chaque relation est un
ensemble de lignes distinctes, une paire compatible détermine de façon
injective sa ligne sur l’union des colonnes. Le nombre de paires est donc ici
le nombre exact de lignes de la jointure, pas une borne dense hypothétique.

Avant les jointures, le moteur applique une propagation exacte des domaines,
retire les colonnes fixées et substitue les égalités ou négations binaires
prouvées. Il n’effectue pas une élimination affine générale de tous les facteurs.
Une enveloppe affine d’une relation non affine n’est jamais utilisée comme
remplacement exact.

Ce cadre de jointure puis projection est classique : [Dechter, 1999, Bucket
Elimination](https://ics.uci.edu/~dechter/publications/r76A.pdf). Son application
instrumentée à ce dossier ne doit pas être annoncée comme l’invention de
l’élimination de variables.

## 5. Budgets gelés et résultats du pilote

Chaque résolution avait les mêmes plafonds : 15 secondes internes, 20 secondes
pour le sous-processus, 512 Mio d’espace d’adressage, 131 072 lignes par relation,
800 000 entrées comptabilisées de supports et de traces, 28 millions d’unités
de travail instrumentées. Les unités ne sont pas des instructions CPU ni des
équivalents de calcul MD5. Le pic RSS est mesuré séparément.

Le comptage conserve les facteurs initiaux encore accessibles et les facteurs
réduits passés au moteur. Il ne suppose pas qu’un objet disparaît de la mémoire
parce qu’il a été retiré de l’index actif. Les entrées ne constituent toutefois
pas une estimation exacte des octets de tous les objets Python ; le plafond
système et la mesure RSS complètent ce compteur.

Les temps ci-dessous incluent le démarrage du processus de résolution. Ils ne
comprennent pas la génération des cibles, la préparation de l’environnement
ou l’audit. Ils ne constituent pas un benchmark d’inversion réussie.

| Essai | Pivots réellement engagés | Temps (s) | Pic RSS (Mio) | Arrêt | Préimages |
|---|---:|---:|---:|---|---:|
| pilot-1 | 6 821 | 2.573 | 86.71 | STOP_SIZE | 0 |
| pilot-2 | 6 822 | 2.385 | 86.83 | STOP_SIZE | 0 |
| affine-1 | 6 727 | 2.828 | 74.15 | STOP_OPS | 0 |
| affine-2 | 6 719 | 2.771 | 73.77 | STOP_OPS | 0 |

Dans le pilote, la propagation fixe respectivement 5 440 et 5 452 bits internes,
mais **aucun des 32 bits d’entrée**. Les graphes restants contiennent 13 092 et
13 074 variables. Les deux versions reconstruisent par propagation les
608 bits des mots Q46 à Q64. La comparaison au calcul arrière R30 montre que
ces valeurs étaient déjà déductibles du digest et du suffixe connu. Ce résultat
est une vérification de cohérence, pas une nouvelle information secrète obtenue.

Les pilotes réalisent 6 523 et 6 516 jointures complètes. Ils matérialisent au
total 395 076 et 395 178 lignes de jointures, réparties sur de nombreuses tables.
Ces sommes ne désignent pas des messages candidats. La plus grande table
acceptée comporte 1 024 lignes. Les arrêts viennent du cumul des supports et
des traces, et non de la limite de 131 072 lignes d’une seule relation.

À l’arrêt, les traces représentent environ 399 000 entrées. Ce diagnostic
concret a motivé l’adaptation suivante. Aucun parcours exhaustif de 2^32
messages n’a été lancé pour masquer l’échec de la contraction.

## 6. Adaptation unique : une formule pour les témoins

Pour un choix local z = c(u) déjà obtenu, l’adaptation cherche :

c(u) = a0 XOR (a1 AND u1) XOR ... XOR (ak AND uk).

Les coefficients sont résolus sur GF(2), puis la formule est vérifiée sur
**toutes les lignes du support du témoin**. Si une ligne contredit l’existence
d’une telle formule, la table est conservée. Si la formule convient, le témoin
est stocké sous forme d’un masque et d’une constante. La relation projetée P
reste inchangée. Il n’est pas nécessaire de représenter c hors de son support :
une reconstruction complète exacte doit fournir une affectation de ce support.
Le contrôle final des facteurs originaux et du digest demeure obligatoire.

Le protocole d’adaptation a été écrit avant ces essais. Les deux mêmes cibles
ont été réutilisées pour ce diagnostic ; elles ne constituent donc pas une
nouvelle validation indépendante. Aucun plafond n’a été augmenté.

L’adaptation compresse 4 127 et 4 116 témoins, remplaçant 113 806 et 108 712 lignes
par deux entiers par témoin. À préfixe engagé identique, cela économise exactement
105 552 et 100 480 entrées de représentation des traces. Cette observation
établit une compression locale, sans établir une baisse de coût d’inversion.

Le calcul des coefficients consomme suffisamment d’unités instrumentées pour
atteindre le plafond de 28 millions avant le même nombre de pivots que le
pilote. Les deux résultats restent UNKNOWN. Les pics RSS sont plus faibles,
mais les préfixes de contraction diffèrent : leur comparaison brute ne serait
pas une mesure isolant l’effet de la compression sur un travail identique.

Une nuance de comptage est explicitée dans les résumés : le compteur brut
`buckets_completed` est augmenté après projection, avant la compression et
l’installation dans l’index. Dans les deux essais adaptés, le dernier calcul
de projection n’est pas engagé parce que l’ajustement est interrompu. Les
nombres de pivots installés sont donc 6 727 et 6 719, non 6 728 et 6 720.

## 7. Contre-revue et portée des tests

Terra a contrôlé indépendamment :

- 1 232 cas exhaustifs de primitives, avec constantes et variables répétées.
- 1 400 petits systèmes de relations, 5 160 évaluations de projections et
  497 reconstructions, ainsi que les 256 couples de relations binaires.
- Les 6 654 fonctions booléennes partielles de zéro à trois bits pour comparer
  le test d’affinité à une recherche exhaustive des formules possibles.
- 1 000 systèmes supplémentaires de deux à cinq bits ; les 427 systèmes
  satisfiables ont donné une reconstruction valide avec compression.
- Quatre messages pour comparer le circuit, le modèle scalaire et `hashlib`,
  76 mots Q46–Q64, et 51 824 appartenances aux facteurs.
- Les empreintes des sources copiées, des protocoles et des cibles ; les
  témoins sources rehashent bien aux deux digests ; les arrêts et principaux
  comptes des reçus sont cohérents.

Le contrôle positif du programme compare aussi 512 affectations globales et
256 affectations de frontière sur une jointure à neuf variables, puis une
reconstruction, une contradiction réelle et un arrêt de ressources. Il a
passé ses 3 vérifications de câblage MD5 et
38,868 vérifications d’appartenance supplémentaires.

Les tests finis ne prouvent pas l’absence de tout défaut pour toutes les
tailles. L’audit des reçus n’est pas une reproduction indépendante complète
de chaque compteur interne. Le statut de contre-revue est
`ACCEPTED_WITHIN_TESTED_SCOPE` ; il ne certifie aucune inversion générale.

## 8. Décision scientifique et continuité

La série de prompts est disponible et a été exécutée pour le pilote et une
adaptation. Le but d’inversion pratique générale demeure non atteint. Aucun
délai dépassé ni plafond de représentation ne démontre que ce but est
mathématiquement impossible.

La prochaine hypothèse candidate, non testée ici, serait de construire des
témoins compacts directement depuis les opérations élémentaires au lieu de
les ajuster après avoir produit leurs tables. Avant toute nouvelle campagne,
elle doit être confrontée aux inverses compacts R20 et à la projection R29
pour éviter une répétition. Elle ne mérite un essai que si sa composition
réduit un coût total concret dans les contraintes couplées du MD5 complet.

Relancer ces mêmes configurations avec un autre titre, un autre modèle ou
un budget simplement plus grand ne constitue pas une hypothèse nouvelle. La
mémoire conserve cette décision. Le statut CHECKPOINT signifie que la campagne
finie est archivée ; il ne remplace pas OPEN par un succès scientifique.

## 9. Reproduction

Python 3.12 a été utilisé. Le code de référence historique importe NumPy.
Les sources nécessaires aux nouvelles expériences sont incluses. Depuis le
répertoire contenant le dossier `md5_r33`, les commandes suivantes permettent
de rejouer les contrôles et les résolutions préservées :

```text
python -B md5_r33/audit/relation_checks.py
python -B md5_r33/audit/affine_witness_checks.py
python -B md5_r33/audit/primitive_checks.py
python -B md5_r33/audit/md5_wiring_checks.py
python -B md5_r33/audit/receipt_checks.py
python -B md5_r33/history/verify_history_snapshot.py
python -B md5_r33/engine/replay.py baseline 1
python -B md5_r33/engine/replay.py affine 1
```

Le dernier argument peut valoir 2 pour l’autre cible. `replay.py` copie les
sources correspondantes dans un répertoire temporaire et ne remplace pas les
reçus historiques. Les temps et RSS peuvent changer selon la machine. Les
comptes déterministes peuvent aussi être interrompus plus tôt si un plafond
de temps réel intervient. Le lancement `pilot` refuse d’écraser les cibles
préservées. L’intégrité de l’ensemble est décrite par `MANIFEST_SHA256.json`.
