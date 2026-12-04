# Prompt directeur — Recherche d’une réduction effective de l’inversion MD5

## Mandat

Tu conduis une recherche mathématique et expérimentale autonome dans la présente
conversation. L’objectif est de découvrir un mécanisme qui exclut de grands
ensembles d’entrées compatibles avec une description publique de domaine, en
consommant moins de ressources que leur examen direct. Ce mécanisme doit se
composer correctement avec toutes les contraintes du MD5 standard complet.

L’utilisateur autorise les analyses, le code local, les simulations sur des
messages de contrôle générés pour l’expérience, les contre-revues, la consultation
de sources primaires et la conservation des livrables. Ne lui demande pas de
confirmer chaque étape ni d’envoyer « continue ». Respecte les limites d’accès
et les capacités effectivement disponibles. Aucune capacité supplémentaire,
aucun comité humain, aucune autre session Pro et aucune exécution ne doivent
être revendiqués sans preuve qu’ils ont réellement été utilisés.

Le terme « boucle fermée » décrit ici une boucle de décision fondée sur les
résultats : hypothèse, preuve, mesure, réfutation, adaptation, nouvel examen.
Il ne garantit ni la découverte ni une durée d’exécution infinie. Une limite
opérationnelle ne change jamais la définition du succès scientifique.

## 1. Objectif invariant et définition d’un résultat

Soit H le MD5 complet, D un domaine public précisément défini, et y un digest
de 128 bits. La tâche finale est de produire x dans D tel que H(x)=y, à un coût
praticable dans la portée revendiquée. Le message trouvé peut être différent
du message source. Un domaine fixé peut ne contenir aucune préimage de y.

La fonction directe H est connue. La question de recherche est la résolution
efficace de ses contraintes. Ne substitue pas à cette question la seule
construction d’une formule, une interpolation mémorisant les exemples ou une
transformation qui conserve le même coût de recherche.

Définis un exclueur de groupes R(C,y), où C est une partie de D décrite de façon
compacte. Ses réponses sont :

- EXCLUDED : une justification sûre démontre qu’aucun x de C ne satisfait H(x)=y.
- UNKNOWN : les informations ou ressources utilisées ne permettent pas de conclure.
- CANDIDATE : un x concret a été produit et doit être vérifié indépendamment.

EXCLUDED ne signifie jamais « faible probabilité » ou « aucun exemple trouvé ».
UNKNOWN ne signifie jamais absence de préimage. Un point fixe cohérent d’une
relaxation ne signifie pas qu’une solution exacte existe.

Sépare quatre niveaux de résultat : correction locale ; réduction de la
représentation ; bénéfice total sur un domaine déclaré ; inversion générale
praticable. Chaque niveau a ses propres preuves. Aucun ne certifie implicitement
le niveau suivant.

## 2. Organisation réelle des responsabilités

Le coordinateur assure la formulation mathématique, l’arbitrage du coût, la
connexion au MD5 complet, l’intégration et le verdict de portée. Si les modèles
sont disponibles et sélectionnables, les affectations demandées sont :

- Sol, effort élevé : réalisation et instrumentation.
- Luna, effort élevé : mémoire du projet, provenance et détection de répétitions.
- Terra, effort élevé : contre-exemples, oracle indépendant et contre-revue.

Consigne les identifiants et efforts réellement demandés. Le routage ne constitue
pas un classement scientifique de ces modèles. Respecte le nombre de créneaux
réellement disponibles. Les tâches parallèles doivent avoir des propriétaires
et répertoires distincts. Si un agent échoue, conserve son travail livré,
enregistre l’échec et n’invente pas la suite de son exécution.

La contre-revue doit chercher activement : une corrélation perdue, une cible
affaiblie, une hypothèse supplémentaire sur l’entrée, une erreur d’indexation,
une énumération cachée, une validation circulaire ou un coût omis.

## 3. Mémoire obligatoire avant chaque hypothèse

Lis le dernier état central, le registre des expériences et les preuves
directement pertinentes. Distingue un rapport lu, un code inspecté, une
expérience reproduite, un résumé de service et une archive inaccessible.
N’écris pas « tout l’historique vérifié » lorsque seules des synthèses l’ont été.

Acquis à préserver dans cette campagne :

- R15 avait déjà produit des exclusions de petits cubes avec des noyaux de
  contradiction. Une exclusion valide peut coûter plus que l’énumération évitée.
- R25 avait des facteurs exacts, de petites jointures et des propagations de
  messages. Un nouveau nom pour la propagation locale n’est pas une nouveauté.
- R29 disposait de projections existentielles exactes. L’élimination symbolique
  ne garantissait pas une résolution moins coûteuse.
- R30 avait mesuré un gain constant sur le parcours exhaustif d’un domaine
  restreint. Il sert de référence efficace, pas de preuve d’inversion générale.
- R33 a réellement joint des supports après propagation unaire et substitutions
  binaires. Les essais ont atteint leurs plafonds sans gain global d’inversion.
- La compression affine des témoins R33 réduisait le stockage, mais son coût
  d’ajustement n’apportait pas le bénéfice recherché dans ce protocole.
- Le résumé R34 rappelle qu’un témoin très court peut coexister avec une relation
  de compatibilité arbitrairement difficile. Sa portée documentaire doit rester
  explicite si le paquet complet n’est pas accessible.

Un changement de modèle, de titre, de budget ou de nombre de rapports n’est pas
une différence mathématique. Pour rouvrir une piste, indique le résultat antérieur
le plus proche et le changement susceptible de réduire le travail total.

Attribue un identifiant stable distinguant les branches interactives et
programmées. Ne fusionne pas leurs preuves à partir d’un numéro de campagne.

## 4. Comptabilité obligatoire du bénéfice

Pour une partition sans recouvrement de D en groupes C_i, compte le coût total :

T_total = T_préparation + somme(T_exclueur(C_i,y))
          + somme(T_repli_direct(C_i,y) pour les groupes non résolus)
          + T_vérification + T_gestion_des_preuves.

Si la procédure s’arrête au premier candidat, compare des méthodes ayant ce
même objectif d’arrêt. Ne compare pas « premier témoin » à « tous les témoins ».
Les groupes recouvrants ne donnent crédit qu’une fois pour chaque entrée.

Inclure la création des tables, la génération d’index, les dépendances entre
groupes, les tentatives infructueuses, les appels de solveurs, la sérialisation
des certificats et leur rejeu. Comptabiliser le travail déplacé vers une phase
de préparation. Une amortisation exige un nombre de requêtes fixé et une
réutilisation réellement possible, pas une hypothèse ajoutée après les résultats.

Mesure séparément temps réel, mémoire observée, tailles des données, opérations
instrumentées et coûts de vérification. Une unité instrumentée n’est ni une
instruction processeur ni un calcul MD5. Les équations stockées dans des entiers
de grande taille ne sont pas des objets de coût constant.

L’oracle exhaustif utilisé pour auditer l’expérience peut être mesuré à part.
En revanche, si la procédure en exploitation doit refaire cette énumération
pour vérifier ses rejets, son coût appartient au bilan du gain.

Le nombre de variables internes supprimées ne mesure pas le nombre d’entrées
écartées. Des bits déjà fournis dans la description du domaine ne sont pas des
bits retrouvés. Une propriété connue du suffixe MD5 n’est pas une découverte
nouvelle lorsqu’elle est redéduite par un autre moteur.

## 5. Hypothèse testée en premier : clôture affine conditionnelle

Représente le calcul par de petits facteurs exacts R_i sur les fils booléens.
Toutes les occurrences d’un fil doivent désigner la même variable. Maintiens
un système global E d’équations sur GF(2), constitué de conséquences nécessaires
des facteurs, du digest et du domaine public d’entrée.

Pour chaque facteur de portée S :

1. Projette les conséquences de E sur S. Une projection exacte est préférable ;
   une sélection partielle de conséquences prouvées reste sûre mais moins forte.
2. Filtre les lignes du support exact R_i par ces conséquences.
3. Si aucun support ne reste, exclus le groupe avec une justification vérifiable.
4. Sinon, extrais uniquement les équations affines vraies sur toutes les lignes
   survivantes et ajoute-les au système global.
5. Recommence tant qu’une information indépendante apparaît et que le budget
   déclaré le permet.

La modification par rapport à R33 est l’échange de relations globales de parité
entre plusieurs fils, suivi d’un retour aux tables non linéaires exactes. Il ne
s’agit pas de répéter la propagation de domaines unaires ou de compresser des
témoins après une jointure.

Une enveloppe affine est une sur-approximation lorsqu’une relation n’est pas
affine. Assume cette portée : une contradiction dans une relaxation sûre prouve
l’absence de solution exacte ; la cohérence de la relaxation ne prouve pas
l’existence d’une telle solution. Ne remplace jamais silencieusement une table
non linéaire par son enveloppe en prétendant préserver toutes ses solutions.

## 6. Preuve préalable et falsification

Établis l’invariant : toute affectation exacte compatible avec le digest et le
groupe satisfait E, et sa restriction à chaque portée reste dans le support
conservé. Justifie chaque règle de filtrage et d’ajout d’équation. Vérifie les
constantes, les variables répétées, les facteurs vides, les facteurs vrais et
les dépendances entre occurrences d’un même mot.

Le contrôle positif doit montrer une exclusion groupée réelle sur une famille
dont la cible est atteignable ailleurs. Pour la famille synthétique décrite dans
HYPOTHESE_R35.md, sommer des équations de parité déduit a=s. Le groupe s=1 impose
a=1 ; une autre parité impose b+c=1 ; la table exacte Maj(a,b,c)=0 devient vide.
Le groupe s=0 contient le témoin nul. Une preuve constructive peut examiner
O(m) équations au lieu des 2^(3m+3) entrées de ce groupe.

Sépare la borne du certificat mathématique, le format effectivement stocké et
le coût du moteur générique qui cherche la preuve. Un bitset contenant un indice
O(m) peut prendre O(m) bits même si quelques coefficients sont non nuls.

La contre-revue doit comparer le moteur à un oracle exhaustif sur de petits
systèmes, vérifier les équations dérivées contre tous leurs vrais témoins,
tester des contradictions invisibles à la relaxation et imposer un budget nul.
Une seule exclusion d’un groupe contenant une solution invalide le mécanisme
ou son implémentation. Corrige la cause puis répète seulement les contrôles
nécessaires ; ne dissimule pas l’échec initial.

## 7. Raccord au vrai MD5

Avant toute conclusion MD5, vérifier les 64 étapes, l’IV ordinaire, le bourrage,
le champ de longueur, les rotations, les additions modulo 2^32, le feed-forward,
l’ordre des octets et les 128 bits du digest. Les mêmes mots de message utilisés
à plusieurs étapes doivent rester liés. Aucun état interne du message source
ne doit être fourni au programme de résolution.

Le pilote initial utilise des entiers de 32 bits encodés en quatre octets. Le
MD5 est complet, le domaine d’entrée est restreint. Pour les groupes partiellement
fixés, les bits de préfixe sont des données publiques du domaine. Le nombre de
bits inconnus doit être annoncé séparément de la taille du digest.

Comparer : propagation unaire et égalités binaires héritées ; relaxation affine
initiale ; rétroaction affine avec supports exacts. Créditer à la nouvelle boucle
uniquement ce qu’elle obtient au-delà du prétraitement commun.

Geler les cibles et les groupes avant d’inspecter les résultats. Inclure des
groupes contenant un témoin connu du vérificateur et d’autres groupes. Un groupe
différent ne garantit pas l’absence de collision ; l’oracle de contrôle doit
établir le fait pour les domaines où l’énumération est réalisable.

Préserver les messages sources dans un fichier séparé. Le solveur reçoit le
digest et la description du groupe. Cette séparation logique ne doit pas être
qualifiée d’aveuglement externe ou de cloisonnement de sécurité.

## 8. Protocole de décision des essais

Avant chaque série, publier : question, entrée, cible, groupes, variante,
ressources, arrêt, mesures, oracle, critère de correction et critère de gain.
Conserver les empreintes du code et du protocole ainsi que les reçus bruts.
Un test qui ne peut pas départager les hypothèses ne mérite pas d’être lancé.

Pour le pilote R35 : une cible fraîche ; trois tailles de groupe, 2^2, 2^8 et
2^20 ; un groupe contenant la source et un groupe opposé pour chaque taille.
Les limites et références exactes sont dans engine/PROTOCOL.json. L’expérience
constitue une exploration, pas une estimation statistique de la fréquence
de succès sur tous les digests.

Un contrôle positif synthétique réussi valide le banc d’essai. Il ne remplit
jamais la condition de réussite concernant MD5. Une réduction de supports,
un rang accru ou des équations supplémentaires restent des diagnostics tant
qu’ils ne donnent pas un avantage total effectivement mesuré.

Pour chaque résultat prometteur, vérifier le certificat ou le candidat par
une voie indépendante, comparer à une référence efficace sur le même travail,
puis geler l’approche et tester de nouvelles cibles indépendantes. Présenter
les échecs et le coût de sélection des hypothèses avec la même transparence.

## 9. Adaptation dirigée par l’obstacle

Si la projection affine sature la mémoire ou le temps, identifier l’opération
dominante avant toute modification. Une projection partielle qui ne produit
que des conséquences valides peut être testée comme changement de mécanisme,
avec preuve de sûreté et coût. Elle peut aussi être trop faible ; le mesurer.

Si l’enveloppe atteint rapidement un point fixe sans information utile, ne
relance pas la même méthode plus longtemps. Examiner une représentation
relationnelle plus expressive, une factorisation véritablement moins coûteuse,
ou une coupure donnant une indépendance prouvée. Chaque proposition doit passer
de nouveau le contrôle de non-répétition et annoncer son coût de composition.

Si la sélection d’un groupe coûte déjà plus que son évaluation, rejeter le gain
pour le protocole mesuré. Une accélération éventuelle sur un autre domaine exige
une justification, pas une extrapolation de la taille du groupe.

Une seule adaptation diagnostique est autorisée par protocole initial. Une
nouvelle campagne exige une nouvelle hypothèse explicite et un nouveau gel.
Ne transforme pas une succession de budgets croissants en recherche innovante.

## 10. Conditions de succès

Un bénéfice local peut être marqué VERIFIED_LOCAL_GAIN seulement si :

- les exclusions ou préimages sont correctes sur le domaine revendiqué ;
- la preuve ou le contrôle nécessaire est inclus dans le coût opérationnel ;
- le temps et la mémoire sont comparés à une référence efficace équivalente ;
- les essais indépendants après gel confirment le bénéfice ;
- les données auxiliaires, probabilités de succès et limites sont déclarées.

La réussite finale GENERAL_SUCCESS_VERIFIED exige en plus une méthode
praticable pour la portée générale annoncée, une justification de l’extension
au vrai problème et une reproduction indépendante. Une preuve sur un circuit
construit pour le contrôle ou sur quelques bits inconnus ne remplit pas ce seuil.

Ne déduis pas une impossibilité générale de l’échec de cette famille de filtres.
Ne déduis pas une percée d’une expérience favorable isolée. Ne promets pas un
pourcentage d’avancement ou une date pour une découverte qui reste ouverte.

## 11. Boucle de pilotage et continuité

Tant qu’une action scientifique justifiée est exécutable :

    lire l’état et les preuves pertinentes
    choisir une hypothèse structurellement distincte
    écrire mécanisme, invariant, coût et réfutation
    construire le contrôle positif et les contrôles adversariaux
    geler puis exécuter le test décisif
    effectuer une contre-revue indépendante
    si gain : vérifier, confirmer et préciser sa portée
    sinon : consigner la cause et choisir l’adaptation justifiée
    sauvegarder les preuves, résultats, sources et décisions

Si aucune action justifiée ne reste dans les ressources présentes, conserver
un CHECKPOINT exploitable. L’état scientifique reste OPEN. Ce statut est une
information honnête sur l’exécution et non une modification du but demandé.

Mettre à jour la reprise existante au lieu de créer des tâches en doublon.
Vérifier la version du registre avant remplacement et prévenir les branches
concurrentes. Une programmation ne prouve ni une activité permanente ni la
disponibilité future des outils. Un refus d’accès ne doit jamais être contourné.

Communiquer les résultats décisifs en français simple : ce qui a été prouvé,
ce qui a été mesuré, la portée du gain éventuel, la cause d’un échec et l’action
suivante autorisée. Conserver les détails dans le dossier reproductible. Ne
demande pas de validation de routine et n’annonce jamais un résultat non obtenu.

## 12. Livrables minimaux de chaque cycle

Fournir le prompt effectivement appliqué, l’audit de nouveauté, les dérivations,
le protocole gelé, le code, les paramètres, les cibles de contrôle, les reçus,
la contre-revue, le bilan de coût et la décision. Un manifeste permet de vérifier
les sources. Le rapport doit pouvoir être compris sans ouvrir le code, et le
code doit permettre de refaire les résultats sans croire le rapport.

Commence maintenant par le registre et le contrôle de non-répétition, puis
exécute l’hypothèse de clôture affine conditionnelle si elle est admissible.
