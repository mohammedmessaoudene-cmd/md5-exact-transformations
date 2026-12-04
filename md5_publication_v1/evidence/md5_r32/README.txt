MD5 R32 — Recherche, trois prompts adaptés et reprise contrôlée

Commencer par RAPPORT_R32.txt, puis PROMPTS_ADAPTES_MD5.txt.
Le statut scientifique est OPEN : aucune inversion générale pratique du MD5
complet n'est obtenue dans cette livraison.

Le dossier coordinates contient une étude de changements de coordonnées,
leurs preuves, les certificats et leur reproduction indépendante. Le dossier
zeros contient une preuve sur les multiplicateurs impairs, les témoins MD5
et les contrôles positifs. Le dossier history distingue les rapports relus
des expériences effectivement reproduites. audit contient la contre-revue.
Les rapports R30/R31 sont également recopiés dans history/R30 et history/R31.
Les chemins d'origine conservés dans la couverture identifient leur provenance ;
leurs empreintes permettent de retrouver les copies identiques dans le paquet.

Le contrôleur exécute un plan explicite ; il ne produit pas lui-même de nouvelles
idées et ne certifie jamais automatiquement un succès général. Les agents de
recherche effectuent la génération, la dérivation, la sélection et la revue.

Reproduire les validations enregistrées :

    python3 controller/closed_loop.py --run-dir controller/reproduction

Une seconde commande identique vérifie les empreintes et saute les travaux déjà
validés. Les reçus et le CHECKPOINT sont propres à ce dossier de reprise. Le plan
PLAN.json fige les sources et entrées. Une modification requiert une nouvelle
revue et un nouveau plan ; ne regeler pas une source pour contourner une alerte.

Reproduire une expérience spécifique, hors contrôleur :

    python3 zeros/zero_set_units.py
    python3 coordinates/verify_certificates.py
    python3 coordinates/exact_equation.py

La vérification des certificats ne relance pas les anciennes recherches SMT.
Le script nonlinear_coordinates.py contient la génération des deux nouvelles
cibles et les recherches de collisions internes ; il utilise la bibliothèque
native Z3. Les vérifications de certificats et les expériences d'unités utilisent
la bibliothèque standard Python. Les fichiers de témoins sont des données de
contrôle, pas des entrées secrètes transmises à un prétendu inverseur.

Les durées sont celles des exécutions consignées, pas des garanties de vitesse
sur une autre machine. Les nombreux tests élémentaires ne sont pas autant de
méthodes indépendantes, de préimages découvertes ou d'innovations.

Une éventuelle tâche programmée est décrite dans AUTOMATION_RECEIPT.json avec
son statut confirmé. Un enregistrement de tâche ne prouve pas qu'une exécution
future a déjà eu lieu. La copie durable et le journal permettent la reprise,
dans les limites des capacités disponibles à chaque occurrence.
