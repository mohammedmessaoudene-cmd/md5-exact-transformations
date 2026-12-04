# Audit historique R3–R32 : acquis, répétitions et prochain test

4 décembre 2026. Revue du dossier disponible, avec traçabilité des lectures et une nouvelle sonde structurelle courte.

## Résultat principal

**Les 27 rapports R3 à R29 ont été lus, ainsi que les rapports R30 et R31 et les deux annexes numériques non numérotées.** Le total est de 31 rapports, représentant 332 550 octets de texte. Les preuves et résultats courants R32 ont été rapprochés de cet historique. Cette couverture porte sur les rapports ; elle ne signifie ni que toutes les pièces jointes ont été intégralement lues, ni que toutes les anciennes expériences ont été reproduites.

Le dossier contient plusieurs résultats locaux exacts, des exclusions précises de familles et un gain constant mesuré en R30. Il ne contient pas de méthode générale pratique vérifiée pour retrouver une préimage de MD5. La pièce manquante est une procédure qui **construit des solutions ou rejette de grandes familles à un coût total inférieur à leur examen**, tout en conservant le hash complet et toutes ses contraintes.

Un doublon a effectivement été détecté : **la non-injectivité de Q2 était déjà démontrée en R4**. Les témoins Q2 de R32 sont une nouvelle vérification, pas une nouvelle découverte du dossier. La preuve R32 a été corrigée en conséquence.

## 1. Ce qui a été vérifié dans cette revue

| Couverture | État réel |
| --- | --- |
| Rapports R3–R14 | Copies locales présentes, contenus lus et empreintes calculées ; aucune identité de transfert n'est supposée à partir d'une erreur globale d'outil. |
| Rapport R15 | Titre exact rafraîchi ; version `RAPPORT_R15(1).md` du fil d'origine sélectionnée. L'autre rapport R15 trouvé n'a pas été fusionné avec lui. |
| Rapports R16–R28 | Extraits des ZIP propres à chaque campagne, retrouvés par leurs titres uniques ; noms de membres et SHA-256 conservés. |
| Rapport R29 | Titre unique rafraîchi, rapport lu ; preuve, prompt et résumé locaux également lus. |
| Dossiers R30 et R31 | Rapports et décisions lus ; inspection ciblée des modèles, résidus et interfaces. Les grands benchmarks historiques n'ont pas été relancés. |
| Annexes non numérotées | `MD5_NUMERIQUE`, datée du 4 novembre, et `MD5_FONCTION_GLOBALE_VERIFIEE`, datée du 5 novembre. Elles ne sont pas assimilées à des campagnes R1/R2. |
| Campagne courante R32 | Preuves des coordonnées et des facteurs impairs examinées ; résultats de coordonnées déjà exécutés et audités dans cette session. |
| Nouvelle sonde de frontière | Exécutée sur le compilateur de facteurs R25 repris et contrôlé ; aucune recherche de préimage ni aucun appel SMT. |

Les noms génériques `RAPPORT.md` du catalogue partageaient parfois le même identifiant Library. Ils ne permettent pas de distinguer les anciennes versions. La récupération a donc utilisé les archives uniques et des titres identifiables ; aucun identifiant incohérent n'a été remplacé au hasard. Une erreur globale de téléchargement antérieure n'a pas été prise pour preuve qu'aucun fichier local n'avait été créé.

Les fichiers [HISTORY_COVERAGE.json](HISTORY_COVERAGE.json) et [ARCHIVE_PROVENANCE.json](ARCHIVE_PROVENANCE.json) détaillent cette couverture. La [matrice campagne par campagne](CAMPAIGN_MATRIX.md) donne les mécanismes et conclusions sans additionner les compteurs anciens comme s'il s'agissait d'une nouvelle expérience.

## 2. Matrice des familles et règle de non-répétition

La colonne « résultat » rapporte ce qu'établissent ou déclarent les dossiers lus, avec leur portée. Une réfutation exacte d'une famille n'est pas interchangeable avec un essai resté indécis.

| Famille | Campagnes | Résultat et restriction | Condition nécessaire avant une nouvelle exécution |
| --- | --- | --- | --- |
| Encodage réversible et fonction directe | R3–R6, R16, annexes numériques | Texte ou entier correctement représenté ; calcul MD5 exact déjà construit. | Un besoin réel de correction d'encodage, ou un mécanisme inverse supplémentaire. Renommer x et y ne suffit pas. |
| Interpolation polynomiale, rationnelle et série | R3, R4, R7, annexes | Ajustement exact des données finies ; prédictions testées en échec ; inverse de 256 valeurs entièrement préparées. | Nouvelle classe identifiée et moyen de calculer ses paramètres sans préimages cachées ; coût de préparation compris. |
| Petites expressions de rotations et masques | R3–R6 | Plusieurs sous-familles réfutées par différences ou requêtes exactes ; certaines variantes restent UNKNOWN. | Vérifier que le nouveau squelette n'est pas inclus dans une famille exclue. Un timeout ancien ne constitue pas une réfutation. |
| Décomposition locale par morceaux et facteurs | R4–R6 | Deux puis trois étapes séparées ; quatre étapes avec interactions de rang 7/10 ; aucun gain confirmé du hash complet. | Une relation franchissant le couplage ultérieur, accompagnée d'un coût complet favorable. |
| Composition matricielle et corrections | R3 | Composition exacte, mais les corrections exigent encore les états internes. | Donner un calcul effectivement moins coûteux des corrections ou les éliminer sans oracle. |
| Inversion d'étapes et variantes réduites | R7–R10, R22 | H16, H21, H23, H24, H31 fournissent des résultats locaux ou réduits. Les réemplois du message rétablissent la difficulté. | Conserver les 64 étapes, l'IV et le padding, et chiffrer le coût du raccord complet. |
| Racines de rotations translatées | R9, R10, R20, R24 | Inverses locaux exacts ; ensembles parfois très grands mais compressibles. Constantes et frontières doivent être disponibles. | Une activation réelle dans le problème complet sans fournir ces inconnues, puis un gain comparatif. |
| Résolution SMT directe, inverse ou à jonction | R7–R12, R20–R23, R26–R29, R31 | Petits témoins ; grands essais indécis ; aucun avantage général. | Un changement de mécanisme ou un diagnostic précis justifiant l'essai. Répéter seulement un délai plus long est insuffisant pour parler d'innovation. |
| Relâchement puis restauration des copies ou bits | R9, R26 | Faux modèles détectés au rehash ; restauration correcte nécessaire ; aucun gain général. | Preuve que le modèle reste une relaxation sûre et que les raffinements réduisent le coût total. |
| Retenues, additions parallèles, MILP | R9, R10, R22 | Encodages exacts ou sous-solveurs de retenues ; transfert complet non résolu. | Une déduction exploitable sur les inconnues, au-delà d'un autre circuit d'addition. |
| Propagation de domaines, parités et relations | R11–R13 | Relations applicables avec frontières inconnues ; exclusions conditionnelles de petits groupes ; aucun bit d'entrée fixé à la racine des grands cas. | Des exclusions plus larges avec coût mesuré inférieur au traitement des groupes. |
| Polynômes booléens denses et certificats XL | R14 | Groupes de 1 024 exclus après 118 hypothèses ; stockage exponentiel en bits libres ; plus lent que l'énumération. | Une représentation dont la taille ne cache pas les 2^k coefficients par signal. |
| Circuits partagés, coupes, noyaux de conflit | R15 | Représentation compacte et clause conditionnelle élargie ; aucune inversion générale plus rapide. | Une économie du travail de résolution, pas seulement moins de nœuds de circuit. |
| Lois implicites et relations mixtes | R16, R18 | Supports de monômes explicites exclus par rang plein ; témoins synthétiques inversés. | Support ou mécanisme distinct et justification du coût ; pas un agrandissement arbitraire présenté comme découvert. |
| Triangularisation et coordonnées | R17, R18, R31, R32 | Certaines classes affines ou non linéaires explicites sont diagnostiquées ; pas toutes les coordonnées possibles. | Inverse de coordonnées effectif, contraintes de domaine transportées exactement, puis gain de résolution. |
| Correction locale, Jacobien binaire, projection | R16, R21 | Pas de préimage sur les grands cas ; une projection locale peut éloigner du contrôle vrai. | Une propriété de progrès démontrée ou un mécanisme de recherche nouveau et mesurable. |
| Récurrences d'orbites propres à la cible | R19 | Témoins construits inversés ; aucune loi exploitable obtenue pour les hashes testés. | Nouvelle classe de récurrence justifiée, validation hors préfixe et traitement du transitoire. |
| Rencontre au milieu et clés de séparation | R22, R23, R31 | Gain réel H31 ; classes précises de clés/résidus exclues ; contraintes IV et réemplois non supprimées. | Une clé calculable indépendamment des deux côtés, ou des conditions dont le coût est explicite. |
| Segmentation, parallélisme et signal spectral | R24 | Blocs MD5 chaînés ; parallélisme de messages possible ; reconstruction spectrale exhaustive distincte d'une inversion. | Un mécanisme tenant compte des états de chaînage inconnus ; le nombre de processus n'est pas une réduction cryptanalytique. |
| Messages probabilistes sur facteurs | R25 | Regroupements exacts locaux jusqu'à six bits déjà essayés ; marginales approximatives insuffisantes. | Préserver les corrélations conjointes nécessaires et compter leur taille, sans assimiler un biais à une exclusion. |
| Une seule équation après élimination | R26, R32 | Équation zéro exacte, y compris traitement du suffixe ; l'inconnue conserve ses bits. | Un algorithme de racines à coût favorable. La seule équivalence est déjà acquise. |
| Petits ensembles de bits rendant le calcul affine | R27, R28 | Partitions arbitraires sans gain ; bornes exactes pour la linéarisation uniforme par bits d'entrée. | Autre classe : variables internes, contraintes de cible ou représentation différente ; ne pas étendre abusivement les bornes de R28. |
| Projection existentielle polynomiale interne | R29 | Règle exacte ; tous les pivots MD5 choisis avaient un coefficient unitaire ; le cas non unitaire ne s'active pas. | Activation réelle du mécanisme distinct de la substitution, avec contrôle de croissance et coût de résolution. |
| Filtre de rejet précoce | R30 | Gain constant rapporté, médiane 1,422 sur six cibles ; parcours toujours exhaustif. | Pour une nouvelle avancée générale, produire les candidats sans tous les visiter ; pour une optimisation, confirmer honnêtement le gain constant. |
| Relèvement naturel et facteurs impairs | R31, R32 | Le relèvement naïf perd de vraies solutions ; les facteurs impairs préservent les tests de zéro modulo 2^k. | Changer la filtration, les coordonnées ou le mécanisme de résolution. Multiplier par une unité ne répare pas ce relèvement. |

## 3. Correction issue de l'audit : Q2 était déjà connu

R4, §7, donne deux textes de quatre octets, `qE^8` et `Og<Z`, avec le même registre B2 = 29772783. Ils sont distincts et appartiennent au domaine de quatre octets. Cela suffit déjà à réfuter la bijectivité de Q2 sur ce domaine entier.

R32 a retrouvé d'autres témoins Q2 et un témoin Q3, mais ne doit pas créditer Q2 comme une nouveauté. La correction figure dans `coordinates/PROOF_AND_RESULT.md`. Les 7 936 lignes des certificats R32 sont également décrites correctement : **32 vecteurs indépendants par arête**, sans prétendre que 7 936 vecteurs de GF(2)^32 seraient globalement indépendants.

Cette correction illustre l'utilité du registre historique : un résultat exact peut être une redécouverte. Son exactitude et sa nouveauté sont deux questions séparées.

## 4. Prochaine expérience commune : contraction exacte de la fibre

La proposition commune avec la revue des ensembles de zéros est détaillée dans `../NEXT_CRITICAL_EXPERIMENT.txt`.

Pour une cible Y et un préfixe p, le prédicat utile serait :

\[
P_{Y,k}(p)=\exists s\;[\mathrm{MD5}(p+2^k s)=Y],
\]

avec les longueurs et les bornes exactes du domaine. Si ce prédicat est calculable à faible coût, on peut construire une préimage par choix successifs de branches compatibles. L'écriture existentielle ne fournit pas ce coût à elle seule.

La réalisation proposée représente les opérations par facteurs booléens exacts. Une élimination joint les facteurs concernés par AND, puis projette une variable par OR. Les choix d'extension sont conservés pour reconstruire le message. Les corrélations conjointes restent exactes. Cette méthode est classique ; sa présence dans un nouveau script ne serait pas une invention.

La différence vérifiable avec R25 est l'abandon des seules marginales approximatives au profit de relations conjointes exactes. La différence avec R29 est le suivi de la frontière, des supports et du coût de jointure, au lieu de compter surtout les variables et monômes supprimés. **Cela ne garantit pas qu'une telle contraction reste petite pour MD5.**

Si la jointure d'un pivot porte sur b variables, une table dense comporte 2^b lignes. Une frontière de w voisins après élimination correspond à b = w+1. Il faut encore compter les facteurs consultés, les tables intermédiaires, la mémoire, les projections et la reconstruction. Un support creux peut changer ce coût ; il doit alors être réellement construit ou rigoureusement borné.

## 5. Test discriminant exécuté dans ce tour

Le compilateur exact de facteurs de R25 a été repris pour le MD5 standard de quatre octets, soit 32 bits d'entrée inconnus, avec 64 étapes et 128 bits de cible. La cible est publique et déjà présente en R30 : ce n'est pas une nouvelle cible indépendante. Les valeurs du digest ne sont utilisées que pour fixer leurs variables ; aucune propagation supplémentaire fondée sur les valeurs n'est effectuée.

Le graphe possède 12 956 facteurs et 19 484 variables non fixées après retrait des constantes choisies. Trois ordres ont été définis : ordre de création, ordre inverse et choix du degré minimal courant. La sonde ne manipule que les ensembles de variables des facteurs. **Aucune grande table de jointure n'a été construite ou évaluée.**

Budgets de cette sonde : au plus 18 voisins après élimination et au plus 2^22 assignations denses cumulées estimées.

| Ordre | Pivots simulés avant arrêt | Prochaine frontière | Résultat du budget |
| --- | ---: | ---: | --- |
| Création | 33 | 22 voisins, donc jointure sur 23 bits | STOP_FRONTIER ; 2^23 lignes pour cette prochaine jointure dense. |
| Inverse | 17 | 19 voisins, donc jointure sur 20 bits | STOP_FRONTIER. |
| Degré minimal | 9 918 | 12 voisins, donc jointure sur 13 bits | STOP_DENSE_STATE_BUDGET : 4 189 824 assignations cumulées ; les 8 192 suivantes dépasseraient 2^22. |

Temps descriptif de toute la sonde et de ses contrôles : environ **0,463 seconde**. Aucun solveur, aucune recherche de préimage et aucun nouveau témoin MD5 n'ont été produits.

Contrôles exécutés : trois traces complètes contre hashlib ; 38 868 appartenances aux facteurs ; chaîne de 21 variables de largeur 1 dans les trois ordres ; clique de 19 variables acceptée et clique de 20 refusée ; 96 comparaisons de la simulation sur graphe primal avec une élimination indépendante des ensembles de facteurs.

Le reçu est [width_probe/SUMMARY.json](width_probe/SUMMARY.json), avec le script et les séquences de pivots.

### Portée exacte du résultat

L'arrêt signifie seulement que **ces exécutions denses, avec ces ordres et ces budgets**, ne sont pas lancées. La largeur d'un ordre heuristique n'est pas une borne inférieure sur la meilleure largeur possible. Les scopes ignorent les supports, les éventuelles égalités déduites et les simplifications dépendant des valeurs. Les comptes de lignes ne sont pas des mesures de coût CPU d'une contraction réellement exécutée.

Le retrait simulé de 9 918 variables ne signifie donc pas que 9 918 bits d'information ont été récupérés ou que la recherche de préimages a été réduite. Le résultat est un diagnostic de préparation. L'étape manquante reste un ordre ou une représentation dont le coût effectif des jointures et de la reconstruction est favorable.

## 6. Règle opérationnelle pour la boucle suivante

Toute proposition doit enregistrer avant exécution : son domaine exact, ses informations autorisées, l'équation ou le mécanisme choisi, la famille historique la plus proche, la différence substantielle, le coût prévu et un résultat discriminant.

Une expérience est une répétition si elle conserve le même mécanisme, la même classe de relations et les mêmes hypothèses tout en ne changeant que le nom, le rôle attribué aux agents ou un budget sans diagnostic. Une réfutation historique peut être réutilisée seulement dans sa portée : cible, domaine, support et type de coordonnées. Un ancien UNKNOWN conserve ce statut.

Les verdicts doivent rester séparés : exactitude de représentation, inversion d'une variante réduite, témoin synthétique, préimage restreinte, gain constant, réduction du travail sur un grand domaine, inverse général. Une nouvelle campagne ne gagne pas un statut plus élevé par le nombre de rapports qu'elle produit.

**Décision de cette revue : le corpus est désormais indexé pour éviter les redécouvertes ; une sonde nouvelle a été exécutée ; aucun bénéfice général d'inversion supplémentaire n'est établi.**
