BRANCHE SYMBOLIQUE R31

Lire RESULTAT_BRANCHE.txt, puis PROOF_AND_PROTOCOL.txt.
Résultat : sept recherches, quatre digests distincts, zéro préimage
symbolique produite ; tous les verdicts sont UNKNOWN, jamais UNSAT.

Dépendances : Python3 standard et libz3.so.4 installée. Aucun paquet Python
z3 n'est nécessaire. Version mesurée : 4.13.3.0.

Depuis ce dossier, pour refaire une recherche :
  PYTHONPATH=reference python3 run_case.py HASH_HEXA --bits 16 --mode boundary46 --seconds 30 --output nouveau_resultat.json

Modes : full64, boundary46, filter43. Tous encodent x sur quatre octets.
filter43 valide les modèles avec le MD5 complet et bloque les faux candidats.
Le HASH_HEXA doit être remplacé par l'un des digests des fichiers *_target.json.

Chaîne de compilation adaptée :
  PYTHONPATH=reference python3 run_tactic.py HASH_HEXA --bits 32 --mode boundary46 --seconds 60 --output nouveau_resultat.json

Audit rapide du modèle (pas une recherche de préimage) :
  PYTHONPATH=reference python3 audit_models.py

La copie reference/md5_model.py est exactement celle de R30. DEPENDENCY.json
en conserve l'empreinte. Le chemin R30 voisin est utilisé lorsqu'il existe ;
PYTHONPATH=reference permet de reproduire la branche dans un dossier isolé.

POLICY.json et FREEZE.json couvrent la première campagne.
ADAPTATION_POLICY.json et ADAPTATION_FREEZE.json couvrent la seconde boucle.
ALL_SEARCHES.json donne le compte final sans inclure les audits à x fixé.
ENUMERATION_BASELINE.json donne deux mesures de référence réalisées ensuite,
sur les mêmes cibles, avec arrêt à la première préimage.

Les programmes campaign.py et adaptation.py écrivent de nouvelles cibles et
réécrivent des reçus. Utiliser une copie si l'on souhaite les relancer.
La nouvelle campagne initiale réserve jusqu'à 210 secondes de budgets moteur,
et l'adaptation jusqu'à 90 secondes supplémentaires. Aucun processus n'est
resté actif après cette livraison.

Source primaire du C API :
https://z3prover.github.io/api/html/group__capi.html
