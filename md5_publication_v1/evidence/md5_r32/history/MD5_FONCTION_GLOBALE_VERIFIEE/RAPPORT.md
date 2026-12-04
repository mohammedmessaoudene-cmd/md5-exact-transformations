# Résultat de la reconstruction numérique de MD5

5 novembre 2026 — exécution locale, sans publication externe.

## Résultat

La proposition « identifier les sous-fonctions puis les composer » est exécutée
sous un modèle de structure explicitement donné. Les paramètres de toutes les
étapes sont retrouvés, puis une fonction numérique exacte est assemblée. Ce n'est
pas un nouvel algorithme de hash ni une méthode générale d'inversion.

## Mesures de cette exécution

| Contrôle | Résultat |
|---|---:|
| Observations des quatre tables binaires | 32 |
| Observations des sous-étapes | 1728 |
| Jeux de paramètres identifiés sans ambiguïté dans la famille déclarée | 64 / 64 |
| Contrôles d'étape sur états et mots aléatoires | 2048 / 2048 |
| Comparaisons des digests complets dans le programme principal | 4297 / 4297 |
| Nouvelles comparaisons de l'auditeur séparé | 256 / 256 |
| Valeurs utilisées pour la série de Newton | 4096 |
| Reconstitutions exactes de cette grille | 4096 / 4096 |
| Evaluations binomiales directes dans le programme principal | 63 / 63 |
| Coefficients revérifiés par somme binomiale indépendante | 64 / 64 |
| Erreurs introduites et détectées | 4 / 4 |
| Entrées invalides refusées | 6 / 6 |
| Prédictions nouvelles du témoin cubique | 1024 / 1024 |
| Fichiers de résultat régénérés et concordants | 8 / 8 |

Les comparaisons des digests incluent 4097 nombres consécutifs de 0 à 4096,
128 entiers de longueurs variées et 72 contrôles à longueur explicite. Certaines
catégories se recouvrent ; ces nombres ne représentent pas des tests statistiquement
indépendants. Les 256 comparaisons supplémentaires utilisent un autre tirage local.

La bibliothèque hashlib est seulement un vérificateur, pas le moteur de la fonction
reconstruite. Le calcul de celle-ci utilise les polynômes de bits, parties entières
et opérations arithmétiques exactes. La source héritée est conservée et identifiée.

## Ce que les observations permettent

L'observation des sous-étapes suppose un accès instrumenté aux opérations internes
et la connaissance de la structure d'une étape. Ce n'est pas une boîte noire
limitée aux nombres x,y. La comparaison de tous les paramètres identifiés avec
ceux du standard, et la vérification exhaustive des petites tables primitives,
justifient la composition générale. Les tests ne sont pas une preuve par
extrapolation à tous les entiers.

## Série et point non observé

Les 4096 coefficients de Newton sont tous non nuls. Leur polynôme fini reproduit
les 4096 exemples, mais sa réponse en 4096 diffère de la sortie véritable :
98023106111710802950481192181813823154. Cette erreur ne vient pas d'un changement
de longueur du message : 4095 et 4096 occupent tous deux deux octets.

L'identité globale en série est démontrée dans FORMULE_GLOBALE.md. Elle ne signifie
pas qu'une infinité de coefficients a été calculée, ni qu'une valeur manquante
se déduit gratuitement des précédentes. La composition par étapes est le moyen
entièrement spécifié de calculer f pour toute entrée numérique finie.

## Reproduction et portée

La reproduction repart d'un répertoire temporaire avec les sources et la référence
seulement. Elle réidentifie les paramètres et régénère les coefficients ainsi que
les comparaisons. Tous les champs déterministes des huit fichiers concordent ;
seul le temps d'exécution de SUMMARY est ignoré. Les vérifications restent internes,
sur le même environnement, sans second organisme ni comité scientifique extérieur.

## Utilisation

Depuis le dossier décompressé :

```bash
python src/fonction_globale.py 1
python src/identification_experimentale.py
python src/auditer.py
```

Le premier appel renvoie :

```text
113842407384990359002707962975597223745
```

## Verdict

Fonction globale directe explicite : oui. Composition calculable sur tous les
entiers non négatifs selon la convention : oui. Série exacte globalement définie :
oui, avec seulement 4096 coefficients calculés dans cette exécution. Nouvelle
méthode générale de récupération d'une entrée depuis un hash : non obtenue ici.
Les essais ne démontrent aucune impossibilité générale d'inversion.
