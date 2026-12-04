R35 — Réduction effective et clôture affine conditionnelle

Ouvrir RAPPORT_R35.md pour les résultats.
PROMPT_DIRECTEUR_REDUCTION_REELLE_MD5.md : programme de recherche appliqué.
engine/ : moteur, protocoles, instantanés scalaire/DAG, références et reçus.
audit/ : contrôles indépendants et oracles.
history/ : non-répétition, précédents et résumé R34 accessible.
results/ : décision, synthèse, rôles et journal des cycles.
NEXT_HYPOTHESIS.md : proposition non testée, à filtrer par l'historique.

Résultat : contrôle synthétique positif ; zéro groupe MD5 exclu et aucun gain
d'inversion établi dans les douze essais. Les cinq points fixes de la variante
DAG ne justifient pas une répétition identique avec plus de temps.

Les groupes sont imbriqués ; les messages sources sont ceux des contrôles
locaux et ne sont jamais fournis comme entrées au solveur.
Les résultats positifs synthétiques ne sont pas une percée sur MD5.

Python 3.12 ; bibliothèque standard ; compilateur C pour la référence native.
Les commandes de reproduction et limites sont dans RAPPORT_R35.md.
État scientifique OPEN ; exécution CHECKPOINT.
