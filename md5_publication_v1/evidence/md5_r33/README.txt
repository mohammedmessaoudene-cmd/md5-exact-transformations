R33 — Série de prompts, modèles spécialisés et supports MD5 exacts

Ouvrir RAPPORT_R33.md pour les résultats et les commandes de reproduction.
SERIE_PROMPTS_MD5_MODELES.txt contient les neuf modules complets ;
PROMPT_MAITRE_MD5.txt en fournit le point d’entrée compact.

Les quatre résolutions budgétées ont terminé : deux pilotes STOP_SIZE,
puis une adaptation unique STOP_OPS. Aucun résultat de cette campagne ne
constitue une préimage MD5 trouvée ou un gain global d’inversion démontré.
La compression affine des témoins est exacte sur leur support, mais son coût
d’ajustement a épuisé le plafond de travail dans ces essais.

engine/ contient les protocoles gelés, les sources, les instantanés du pilote,
les reçus et les deux messages de contrôle séparés des arguments du solveur.
engine/replay.py préserve ces reçus et permet une reproduction isolée.
audit/ contient la contre-revue et les contrôles indépendants exécutables.
results/ contient les décisions, les mesures et l’affectation réelle des modèles.
history/snapshot/ contient les 31 rapports historiques dont les empreintes ont
été revérifiées ; ce contrôle ne réexécute pas les anciennes expériences.

Dépendances : Python 3.12 et NumPy pour les modules historiques de référence.
Les tests nouveaux sont autonomes dans le paquet. Les originaux historiques
sont comparés en plus de leurs empreintes lorsqu’ils sont disponibles.
MANIFEST_SHA256.json couvre chaque fichier inclus sauf lui-même.

État scientifique OPEN. État de cette campagne CHECKPOINT.
Une condition de succès scientifique ne garantit pas une session infinie.

Identifiant stable : R33_PROMPTS_MODELES_SUPPORTS. Une autre branche R33
programmée est identifiée séparément dans history/PARALLEL_BRANCH_NOTE.json.
