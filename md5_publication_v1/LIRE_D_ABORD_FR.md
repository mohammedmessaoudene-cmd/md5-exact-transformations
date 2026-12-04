# À lire avant la reprise

## Ce qui est livré

Un article scientifique complet en anglais, composé avec la classe LaTeX
IEEEtran, et un dossier de preuves et de reproduction. Le manuscrit est un
**rapport de recherche / préprint préparé pour revue de l'auteur**.
La mise en forme IEEE ne signifie pas une publication ou une acceptation IEEE.

L'article porte le titre :

**Exact Transformations and Search Cost in MD5: A Reproducible Study on Short Messages**

Il présente le filtre connu de R30 et son antériorité Hashcat, les certificats
mathématiques limités de R31/R32, l'élimination exacte de R33 et la propagation
affine de R35. Les méthodes, résultats et limites sont séparés.

## Résultat scientifique à retenir

Le filtre R30 économise du travail par candidat dans la comparaison scalaire
mesurée. Il examine encore toutes les entrées, et sa condition figure déjà
dans Hashcat. R35 montre une exclusion collective sur un contrôle synthétique,
mais aucune exclusion de groupe MD5 dans son pilote.

L'article valorise une étude reproductible et l'analyse de ses limites.
Il ne prétend pas avoir découvert l'inversion générale de MD5.

## Les fichiers les plus utiles

1. MD5_Exact_Transformations_Research_Report.pdf : le texte à lire.
2. manuscript/main.tex : le document source.
3. handoff/CODEX_MASTER_PROMPT_FR.md : le prompt de reprise détaillé.
4. reviews/DECISIONS_AND_CORRECTIONS.md : les corrections issues des revues.
5. REPRODUCE.md : les commandes.
6. release/PUBLICATION_GUIDE_FR.md : la préparation GitHub / Zenodo.

## Pour reprendre dans Codex

Importer le ZIP et demander :

> Lis AGENTS.md puis exécute handoff/CODEX_MASTER_PROMPT_FR.md sur ce dossier.

Le dossier contient les données et les preuves nécessaires ; il ne dépend
pas d'une lecture intégrale de l'ancienne conversation. Les observations
historiques restent conservées et ne doivent pas être modifiées pour rendre
un résultat artificiellement meilleur.

## État éditorial

Plusieurs relectures internes ont examiné les mathématiques, les expériences,
les antériorités et les citations. Des vérifications exécutables supplémentaires
rejouent les certificats et un cas conservé. Les résultats des contrôles se
trouvent dans reproduction/ et reviews/.

La publication publique n'a pas été effectuée. Aucun DOI n'est inventé.
La dernière passe Codex peut améliorer le texte, la présentation et la
reproductibilité ; elle ne peut pas garantir une acceptation par une revue
ni transformer une antériorité connue en découverte nouvelle.

