# R21 — Coupler les inverses locaux sans fournir les états cachés

Mohammed Messaoudene — 5 novembre 2026 — dossier privé.

## Verdict

Le protocole est écrit et la boucle expérimentale a été exécutée. Elle construit
une véritable condition de compatibilité avec le MD5 complet, puis tente de la
résoudre. **La méthode générale recherchée n'est pas obtenue.** Les deux nouvelles
méthodes numériques ne donnent aucune préimage sur huit grandes cibles. La
résolution simultanée par contraintes retrouve deux autres cibles restreintes à
256 choix chacune; elle ne résout pas les grands cas testés.

## 1. Différence avec R20

R20 conserve compactement les solutions d'une sous-équation dont les frontières
sont données. Ici, une frontière est reconstruite en remontant le hash cible avec
les mots d'un message provisoire. L'inverse local propose ensuite des corrections.
La frontière doit être recalculée après chaque correction : elle dépend du
message inconnu. Cette dépendance n'est ni supprimée ni donnée par un oracle.
La famille structurée est héritée; sa construction et les inverses connus ne
sont pas présentés comme une innovation nouvelle.

## 2. Protocole réellement exécuté

Les sources candidates sont gelées avant la génération de huit cibles (quatre
exploratoires et quatre réservées). Deux méthodes sont comparées : projection
exacte de frontière, puis modèle du résidu par différences binaires suivi de la
projection. Les quatre cibles réservées ne servent à aucun réglage supplémentaire.
Après les échecs numériques, le couplage est également imposé simultanément dans
un solveur, en orientations directe et inverse. Deux petites cibles nouvelles
servent de contrôles de recherche, distincts des tests à paramètres fixés.
Six fonctions de revue sont prévues dans le prompt; elles sont exercées ici,
pas par six experts ou sous-agents externes.

## 3. Résultats principaux

| Type d'essai | Exécutions | Cibles distinctes | Préimages complètes |
|---|---:|---:|---:|
| Projection locale réitérée | 8 | 8 grandes | 0 |
| Correction du résidu + projection | 8 | mêmes 8 grandes | 0 |
| Référence aléatoire | 8 | mêmes 8 grandes | 0 |
| Contraintes simultanées directes/inverses | 9 | 4 (2 grandes réutilisées, 2 petites nouvelles) | 2 petites |

Les méthodes numériques évaluent 32,768 résidus, soit 2048
par exécution. Elles ne sont pas une énumération du domaine, mais cette absence
d'énumération ne prouve pas leur efficacité. Le second modèle produit 79 corrections
linéaires proposées, dont aucune n'annule le vrai résidu du MD5 dans ces essais.
La référence tire 2048 messages par cible, soit 16,384 appels de
hash standard. Les coûts des calculs arrière et des matrices s'ajoutent côté candidat;
aucune équivalence de temps CPU ou gain cryptanalytique n'est revendiqué.

Les 9 appels de solveur achevés donnent 2 SAT et 7 UNKNOWN. Les quatre appels
sur les deux grandes cibles sont UNKNOWN. Une tentative interrompue avant reçu
est comptée séparément, puis rejouée individuellement. Les 4 contrôles de modèle
à paramètres fixés ne sont pas inclus dans les recherches.

## 4. Les deux préimages complètes

- Cible `bf66179e8b21885d3d9824d19333b783` : entier X = `1482060403850474795995300538524020026018341473281185917778740395077555439090266381656264924088658`.
- Cible `1773ab7236ef15d9ec2f3b24bdb6dde5` : entier X = `1475810777475094821218628777870492709819741880061581990187982974847737419525662121644102734989650`.

X est converti en ses octets minimaux little-endian, jamais en chiffres de texte.
Chaque sortie est recalculée par hashlib. Les deux requêtes positives sont
rejouées avec succès. Cependant trois des quatre paramètres de la famille sont
fixés publiquement et le quatrième appartient à 0..255 : chaque cible possède
seulement 256 possibilités dans le domaine déclaré. La longueur des entiers ne
transforme pas ces petits domaines en une inversion générale.

## 5. Les corrections locales ne sont pas toujours rapprochantes

Un contre-exemple détaillé est conservé. Un paramètre candidat diffère d'un
paramètre de contrôle véritable par un seul bit. Sa seule correction locale
le place à **73 bits** de ce contrôle. Elle satisfait exactement l'ancienne
frontière mais pas le hash. Cela réfute une contraction systématique dans cette
distance, pas une convergence ultérieure ni toute autre méthode d'inversion.
Le diagnostic porte sur les paramètres du prototype, pas directement sur la
distance entre les messages bruts. La source connue n'est utilisée que dans cet
audit, jamais pour piloter les recherches principales.

## 6. Contrôles positifs, séparés du MD5 général

- 135 comparaisons scalaires avec hashlib, dont les sept vecteurs de référence,
  des messages multiblocs et des frontières de remplissage.
- 256 résidus vrais nuls, 256 digests modifiés rejetés et 4096 inversions d'étape.
- 1024 frontières locales, 1009 racines contrôlées; 434 frontières sans racine.
- 128 préimages H24, variante à 24 étapes : 128 correctes, **0 correspondant au
  même digest de MD5 complet**. Leur génération et leur vérification H24 suivent
  deux organisations de registres distinctes. Ce n'est pas un résultat nouveau H24.
- 64 fonctions affines de contrôle (32 sur 128 bits, 32 sur 256 bits) : toutes
  inversées par le modèle de différences. Ce ne sont pas des hashes MD5.
- 64 erreurs intentionnelles de réutilisation du message détectées.

Ces nombres ne sont pas des expériences statistiques indépendantes; les catégories
partagent parfois des calculs. Les contrôles n'entrent pas dans le compte des
préimages nouvelles des recherches.

## 7. Reproduction

Une copie séparée sans private_control régénère 28 fichiers de résultats : les
quatre fichiers d'audit, les 16 recherches numériques et les huit références
aléatoires. Tous leurs champs déterministes concordent; seuls les temps sont
ignorés. Les deux recherches SMT positives sont également rejouées et rehashées.
Les longs UNKNOWN ne sont pas tous rejoués. Le même assistant et le même hôte
réalisent ces vérifications; aucune revue externe n'est simulée.

## 8. Budgets et portée

2048 évaluations de résidu par essai numérique. Paramètres de solveur : 5 secondes
pour les petites recherches, 10 secondes pour les grandes, puis une prolongation
à 15 secondes sur le deuxième petit cas. Les temps observés dépassent parfois les
paramètres. Un appel groupé a atteint 40 secondes avant son dernier reçu; il est
conservé comme interruption, pas comme contradiction ou absence de solution.
Les temps sont descriptifs sur un seul environnement; aucun benchmark isolé.

La famille comporte 255*2^120 entrées numériques canoniques de 40 octets. Les
huit grands hashes proviennent réellement de cette famille; leurs sources sont
séparées et interdites aux résolveurs par un contrôle applicatif. Ce n'est pas
une sandbox ni une évaluation aveugle externe. Aucun SHA-256 ou autre hash n'est
expérimenté dans R21. Aucun gain inter-hash ni aucune priorité scientifique n'est
revendiqué.

## Décision

La nouvelle formulation teste le vrai couplage complet; elle n'a pas montré de
résolution générale. Les deux petites préimages ne remplacent pas cette condition.
Les sources, le protocole, les contre-exemples et les limites sont livrés; aucun
calcul ne continue après la livraison. Les résultats ne constituent aucune preuve
d'impossibilité générale.
