MD5 R30 — INVERSIONS LOCALES : BÉNÉFICE MESURÉ ET LIMITE GÉNÉRALE

Lire RAPPORT_R30.txt pour les résultats et leur portée.
Le protocole utilisé est GIGA_PROMPT_MISSION_R30.txt.
La preuve complète est theory/suffix_theory.txt.
Le mécanisme conserve le MD5 standard complet : ses filtres sont nécessaires,
et tous les survivants sont vérifiés sur les 128 bits du digest.

CONVENTION
x représente x.to_bytes(L,'little'), avec L public et fixe (1..4 dans le code C).
Pour la confirmation principale, L=3 ou4 et 0<=x<2^24.
L'expérience full32 porte sur L=4 et 0<=x<2^32.
Les octets n'ont pas à constituer un texte UTF-8.

PRÉREQUIS
Python3 standard, GCC compatible C11. Aucun paquet Python additionnel requis.
Les binaires partagés inclus sont ceux mesurés sur l'hôte d'exécution ; recompiler
sur une autre architecture. Aucun accès réseau n'est requis pour les calculs.

COMPILER depuis la racine de ce dossier
    python3 src/generate_c.py
    gcc -O3 -fno-tree-vectorize -std=c11 -shared -fPIC -Wall -Wextra src/kernels.c -o src/kernels.so

REJOUER UNE CIBLE EXISTANTE
    python3 src/engine.py c66ec34b67e8850f1649c59b0a3dbfd0 --length 4 --bits 24 --cut 43

La commande parcourt les 2^24 candidats. Ajouter --stop pour s'arrêter à la
première préimage (mode distinct des chronométrages principaux).
--cut 61 utilise la référence avec premier rejet anticipé.
--cut 64 utilise la référence sans filtre.
--cut 43,44,45,46 utilise les relations rétrogrades.

AUDITS DISPONIBLES
    python3 audit/independent_reference.py
    python3 audit/audit_c_kernels.py
    python3 theory/audit_suffix_theory.py
Ces programmes réécrivent leurs reçus ; travailler dans une copie pour conserver
les mesures historiques de cette livraison. Les audits numériques sont terminés
dans le dossier fourni ; il n'est pas nécessaire de les lancer pour lire le résultat.

NOUVELLE CAMPAGNE
    python3 src/experiment.py
Crée de nouvelles cibles, un nouveau pilote, une nouvelle sélection et réécrit
les reçus de benchmark. Utiliser une copie du dossier. Cette commande consomme
quelques minutes selon l'hôte. Les temps historiques ne sont pas garantis.

UNE NOUVELLE CIBLE SUR TOUT LE DOMAINE32 BITS
    python3 src/full32.py
Cette commande parcourt deux fois4 294 967 296 valeurs et crée4 processus.
Elle est volontairement séparée des audits rapides et des benchmarks24 bits.
Elle peut prendre plusieurs minutes ou davantage selon l'ordinateur.
Elle suppose que src/experiment.py a déjà produit results/frozen_policy.json.

INTÉGRITÉ
results/frozen_policy.json conserve les empreintes des sources au gel de la
politique. MANIFEST_SHA256.json couvre les fichiers de la livraison, hors lui-même.
private_control contient les messages générateurs uniquement pour l'audit ;
src/engine.py ne lit aucun fichier de ce dossier. Ce cloisonnement logiciel n'est
pas un test aveugle externe. Les messages sources sont publiés avec les reçus.

COÛT
Les chronométrages principaux comprennent préparation de cible, scan C et MD5
complet des survivants. Le contrôle final hashlib, la conception, la compilation
et les audits sont séparés ; la compilation est amortissable dans un outil réutilisé.
Ce dossier ne démontre pas un avantage face à toutes les implémentations SIMD,
GPU ou autres moteurs spécialisés. Aucun GPU n'a été utilisé.
L'optimisation ne réduit pas l'exposant du nombre de candidats explorés.
