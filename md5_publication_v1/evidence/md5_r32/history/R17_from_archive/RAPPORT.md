# R17 — Une structure cachée peut-elle rendre le hash inversible bit par bit ?

**Mohammed Messaoudene — 3 novembre 2026 — travail privé**

## Résultat principal

Une boucle de recherche a été exécutée sur une hypothèse différente de R16 : identifier des coordonnées de sortie qui rendent une fonction non linéaire triangulaire, donc inversible bit par bit.

La construction fonctionne avec preuve sur une classe témoin : 128 inversions sur 128 à largeur 128 bits et 128 sur 128 à largeur 256 bits. Les mélanges de sortie ne sont pas fournis au résolveur; ils sont retrouvés par une calibration à partir d'évaluations du calcul direct.

**Le transfert vers MD5 et SHA-256 échoue sur les 32 cibles exécutées : zéro préimage.** Une seconde branche fournit des certificats exacts expliquant pourquoi une grande famille de changements de coordonnées affines ne peut donner cette triangularité. Les sept hashes complets sont examinés, mais aucun bénéfice d'inversion n'est revendiqué sur eux.

Le résultat est un diagnostic structurel et une construction conditionnelle vérifiée, pas une cassure cryptographique. Aucun chercheur extérieur n'a été contacté. La nouveauté scientifique de la construction ou des certificats n'est pas établie.

## 1. Révision du point de départ

Le rapport et les dérivations R16 ont été relus. Le texte entier y était déjà correctement encodé en nombre, et la fonction directe MD5 était exacte. Les relations numériques implicites, certaines familles creuses et le modèle affine local n'avaient pas donné d'inverse générale. Les chiffres anciens ne sont pas réexécutés ni comptés comme mesures R17.

R17 reprend la référence scalaire MD5 et les fonctions Unicode de R7 conservées dans R16; l'empreinte du fichier hérité est enregistrée. Il garde l'objectif : recevoir une sortie standard et retrouver une entrée compatible, pas calculer MD5 plus rapidement.

## 2. Appui sur des travaux mathématiques réels

Les fonctions triangulaires de Klimov et Shamir montrent qu'une composition non linéaire peut rester inversible bit par bit. Leurs travaux ne disent pas que MD5 a cette propriété. L'analyse des degrés sous restrictions affines, étudiée notamment par Carlet, Feukoua et Sălăgean, fournit un moyen de tester certaines structures de coordonnées.

Ces publications sont consultées, pas utilisées comme autorité pour affirmer nos résultats numériques. La définition, la preuve du candidat et les certificats sont détaillés dans DERIVATIONS.md. Les références et les limites de consultation figurent dans SOURCES.md.

## 3. La construction qui fonctionne sous son hypothèse

L'hypothèse est F=L∘T+b, avec une transformation triangulaire unitaire T et un mélange de sortie binaire inversible L. Les valeurs de L et b restent cachées à la routine d'inversion.

Le programme calcule les différences F(a XOR e_i) XOR F(a), forme une matrice J, puis change les coordonnées de sortie par J⁻¹. Sous l'hypothèse annoncée, la fonction obtenue reste triangulaire : le bit i dépend de x_i et des bits inférieurs, jamais des suivants.

Il peut alors récupérer les bits l'un après l'autre. Ce n'est pas une estimation sur une droite : chaque décision est exacte dans cette classe. La preuve vaut pour tous les points de cette classe; les tests ne remplacent pas la preuve.

| Famille témoin | Préparation | Appels par inversion, contrôle final inclus | Réussites nouvelles |
|---|---:|---:|---:|
| 128 bits | 129 évaluations | 129 | 128/128 |
| 256 bits | 257 évaluations | 257 | 128/128 |

Le domaine de ces fonctions n'est pas énuméré. Les opérations matricielles et le coût du calcul direct s'ajoutent aux appels indiqués. Ces fonctions sont synthétiques, pas MD5 ou SHA-256. La routine reste un inverse avec accès au calcul direct, pas une formule autonome à coût constant.

## 4. Essais sous les vrais hashes

Pour MD5, le domaine comporte 32 caractères @..O, soit 128 bits libres. Pour SHA-256, il comporte 64 caractères @..O, soit 256 bits libres, avec le véritable remplissage et les blocs requis. Les digests sont complets.

La calibration MD5 a essayé quatre ancres, de rangs 126,127,127,128 : 516 appels. SHA-256 obtient directement un rang 256 : 257 appels. Ces préparations ne sont pas gratuites et sont conservées dans les reçus.

| Fonction | Cibles | Appels candidats après calibration | Préimages vérifiées | Référence aléatoire, mêmes appels par cible |
|---|---:|---:|---:|---:|
| MD5 complet | 16 | 2 064 | 0 | 0 |
| SHA-256 complet | 16 | 4 112 | 0 | 0 |

La référence aléatoire reçoit le même nombre d'appels de résolution par cible, sans bénéficier des appels de calibration; le candidat a donc un coût supplémentaire. Aucun avantage n'est déduit de deux séries sans succès.

Les bits apparemment corrigés se dérèglent ensuite : chaque essai MD5 enregistre 121 à 126 passages où des bits précédents ne correspondent plus à la cible; SHA-256 enregistre 246 à 254 passages. Cela confirme que la triangularité ne découle pas de la seule inversibilité de J.

Les fichiers publics contiennent les hashes et les conventions. Les messages sources sont générés séparément pour les contrôles, mais la routine d'inversion ne les reçoit pas. Il ne s'agit pas d'un aveugle externe ou d'une sandbox de sécurité.

## 5. Au lieu d'essayer toutes les matrices, calculer un certificat

Après l'échec du transfert, la boucle examine simultanément toutes les combinaisons XOR des bits de sortie. Pour MD5, cela couvre les 2^128−1 masques non nuls, sans les énumérer.

Sur une restriction affine de 16 variables, on calcule les coefficients booléens de tous les bits du digest. Les lignes contenant les coefficients d'un même monôme sont soumises à une élimination exacte. Un rang plein des lignes de haut degré garantit qu'aucune combinaison de sortie non nulle ne peut annuler tous ces termes.

Les calculs portent sur deux restrictions précises de 65 536 messages dans le domaine de 2^128 textes de 32 caractères. Dans l'une, les 16 bits variables sont contigus; dans l'autre, ils sont dispersés. Les 112 autres bits sont fixés publiquement pour l'analyse, pas fournis comme les bons bits d'une préimage. Le coût est 917 504 évaluations pour les 14 certificats. Cela reste une analyse exhaustive de sous-domaines, pas une inversion générale ni une réduction du travail de recherche démontrée.

| Fonction standard complète | Degré minimal de toute combinaison de sortie non nulle, sur chacune des deux restrictions |
|---|---:|
| MD5 | 14 |
| SHA-1 | 13 |
| SHA-256 | 13 |
| SHA-512 | 13 |
| BLAKE2s | 13 |
| BLAKE2b | 13 |
| SHA3-256 | 13 |

Pour chaque ligne, les certificats contiennent les vecteurs indépendants et un masque qui atteint le degré indiqué. Il s'agit du minimum sur toutes les combinaisons non nulles, pas du degré moyen des bits du digest. Le degré global sur le domaine entier est au moins cette valeur; son égalité avec cette valeur n'est pas établie.

Conséquence exacte : avec de simples changements affines inversibles des bits d'entrée et de sortie, MD5 ne peut commencer par une coordonnée dépendant d'au plus 13 nouvelles coordonnées d'entrée, sur tout ce domaine. Pour les autres fonctions, la borne exclut les premiers blocs d'au plus 12 bits dans cette classe. Une triangularisation bit par bit en fait partie et est donc exclue.

**Ce résultat ne concerne pas les changements de coordonnées non linéaires, ne borne pas le coût de tout inverse et ne démontre aucune impossibilité générale.** L'existence de deux restrictions ne prouve pas que toutes les restrictions possèdent les mêmes propriétés.

## 6. Revenir aux étapes internes

Le même diagnostic est appliqué à la famille MD5 contiguë aux checkpoints 1,2,4,5,6,7,8,12,16,24,32,48,64. La variante inclut l'addition de l'IV, comme indiqué dans la définition du code.

Les degrés minimaux observés sont 0 aux checkpoints 1,2,4; 1 à 5; 5 à 6; 14 à 7 et aux checkpoints suivants. « 0 » indique qu'une combinaison constante existe, pas que tout l'état est constant. Les checkpoints inférieurs à 64 sont des variantes réduites, pas des inversions de MD5.

Cette descente localise, pour la restriction choisie, une perte rapide de la structure de faible degré. Elle ne fournit pas de formule inverse pour les étapes finales et ne mesure pas une fraction de sécurité résolue.

## 7. Contre-examen d'une conclusion trop forte

Le programme étudie aussi l'inversion multiplicative de GF(256), x↦x^254 avec 0↦0. Il vérifie 255 produits non nuls, 256 inversions exactes et un degré minimal de composante égal à 7.

Cet exemple est essentiel : une fonction peut avoir un degré élevé dans ces coordonnées et rester facile à inverser. Les certificats R17 ne peuvent donc servir à dire « la cryptographie est impossible à inverser ». Ils éliminent seulement la classe de coordonnées visée. Le témoin de corps fini est classique et n'est pas une découverte revendiquée.

## 8. Audit, reproduction et incidents

L'audit régénère les 14 restrictions (917 504 évaluations supplémentaires), recalcule les coefficients par tableaux NumPy plutôt que par boucles d'entiers, et calcule les rangs dans l'autre direction de pivot. Tous les certificats concordent. Supprimer une ligne nécessaire fait perdre le rang attendu dans chacun des 14 cas.

Il vérifie aussi 256 préimages des témoins triangulaires, les 32 rejets MD5/SHA-256, 256 messages MD5 par une référence scalaire, 141 textes Unicode et frontières de blocs, et 2 040 évaluations exhaustives de petits contrôles de transformée. Les checkpoints du profil MD5 sont contrôlés par 24 calculs scalaires chacun; la sortie finale entière concorde avec hashlib.

Une copie ne contenant initialement que les sources a régénéré les essais et certificats principaux. REPRODUCTION.json précise les fichiers comparés, les seuls champs de chronométrage ignorés et les contrôles non relancés. Les messages privés de l'exécution initiale ne sont pas copiés; les mêmes graines publiques produisent les données de reproduction. C'est une reproduction locale dans le même environnement, pas une équipe extérieure.

Deux appels de gestion d'exécution ont atteint un plafond ou échoué; ils ne sont pas comptés comme des résultats. Les essais ont été repris par commandes directes. Les incidents sont conservés dans provenance/INCIDENTS.json. Aucun processus de recherche n'est conservé après livraison.

## Décision

**La campagne confirme un mécanisme inverse sous une hypothèse forte et démontre que les changements affines visés ne réalisent pas cette hypothèse pour les hashes examinés. Elle ne fournit aucune nouvelle préimage de MD5/SHA-256 et ne démontre aucun bénéfice d'inversion générale.**

Le progrès est un diagnostic qui évite de poursuivre indéfiniment une classe déjà exclue, non une avancée mesurée vers la cassure du hash. Une suite devrait changer de classe structurale — par exemple des coordonnées non linéaires à coût calculable — et en tester explicitement les conditions. Cette suite n'est pas présentée comme exécutée ici. La fonction numérique de départ demeure bien définie; sa sélection inverse exploitable n'est pas obtenue.
