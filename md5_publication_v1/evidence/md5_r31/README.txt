MD5 R31 — RÉSOLUTION DIRECTE : CERTIFICATS, MODÈLES ET VERDICT

Commencer par BILAN_R31.txt. Le protocole directeur est PROTOCOLE_R31.txt.
Les trois branches sont dans structure/, rootlab/ et solver/. L'audit est séparé.
Le dossier n'annonce pas une inversion générale ni une réduction du coût obtenue
par ces nouvelles méthodes. Les certificats concernent les classes précisées.

L'archive contient deux dossiers frères : md5_r31/ et md5_r30/.
Conserver leur disposition après extraction. R30 fournit les dépendances exactes
utilisées pendant les essais, ainsi que le point de comparaison historique.

PRÉREQUIS
Python3 standard. Pour les appels symboliques : bibliothèque native libz3
compatible avec les API employées. Version utilisée :4.13.3.0.
Les vérifications numériques ne nécessitent pas Z3.

REJOUER LES CERTIFICATS SANS CHANGER LES CIBLES
Depuis md5_r31/ :
  python3 structure/verify_certificates.py
  python3 audit/audit_certificates.py
Consulter les autres scripts d'audit et leurs descriptions avant de les lancer.
Travailler dans une copie pour préserver les reçus fournis : les scripts d'audit
réécrivent leurs résultats avec les observations du nouvel hôte.

REJOUER UNE RECHERCHE SYMBOLIQUE
Depuis md5_r31/solver/ :
  PYTHONPATH=reference python3 run_case.py 5c26b43793dc76093184300ae91c5e4c --bits 16 --mode boundary46 --seconds 30
Cette recherche avait rendu UNKNOWN. Un délai peut être légèrement dépassé par
le solveur. Une nouvelle exécution peut présenter d'autres statistiques.

CRÉER DE NOUVEAUX CERTIFICATS
  python3 rootlab/certified_lifting.py
  python3 structure/separability.py
  python3 structure/all_partitions.py
Ces commandes génèrent de nouvelles cibles et remplacent les reçus correspondants.
Les compteurs de la livraison ne décrivent plus ces nouveaux fichiers après exécution.

PORTÉE
Toutes les entrées sont des entiers encodés sur quatre octets little-endian.
Pour les essais16/24bits, les bits de poids fort restants sont nuls. Le digest
cible reste le MD5 standard complet sur128bits. Un modèle à entrée fixée sert
uniquement à vérifier l'encodage et n'est pas compté comme une préimage trouvée.

Les scripts sources, témoins et requêtes sont fournis. Les variables SAT ne sont
pas des candidats MD5. Les partitions couvertes par une preuve ne sont pas un
nombre d'essais exécutés. Les contrôles positifs ne sont pas des attaques MD5.
