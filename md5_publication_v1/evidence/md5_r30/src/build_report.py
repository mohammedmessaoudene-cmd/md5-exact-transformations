"""Build the human report from the measured receipts, without rerunning searches."""
import hashlib,json,statistics,sys,re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'results'
def read(name): return json.loads((R/name).read_text())

def polish(text):
    words='de|à|avec|en|ses|les|Les|ces|des|pas|seuls|utilise|numérotation|relations|compte|sont|retenu|comporte|vérification|filtre|examen|méthode|Méthode|méthodes|comparateur|rapport|de|essais|comme|ordre|est|cible|soit|valeur|finale|longueur|plus|variable|frontière|affine|Pour|pour|coûte|écrit|coûté|reprise|LITTÉRATURE|SUR|COMPLET'
    text=re.sub(r'\b('+words+r')(?=\d)',r'\1 ',text)
    units='bits|BITS|octets|pas|processus|candidats|survivants|préimage|scans|cibles|méthodes|répétitions|parcours|mises|opérations|tâches|fois|inversions|concordances|contrôles|intervalles|messages|digests|valeurs|cas|pour|par|puis|unités|années|milliards'
    text=re.sub(r'(?<=\d)('+units+r')\b',r' \1',text)
    text=re.sub(r'(?<=\d)(à)(?=\d)',r' \1 ',text)
    text=re.sub(r'(?<=\d)(s|%)(?=[\s;,.]|$)',r' \1',text)
    text=re.sub(r'(?<=\d)(MD5)',r' \1',text)
    text=re.sub(r'\b(SUR|COMPLET)(?=\d)',r'\1 ',text)
    for a,b in {'MD5complet':'MD5 complet','MD5générale':'MD5 générale','inversionMD5':'inversion MD5',
      'repriseR29':'reprise R29','optionsGCC':'options GCC','bouclePython':'boucle Python','implémentationsGPU':'implémentations GPU',
      'tempsCPU':'temps CPU','oraclePython':'oracle Python','auditC':'audit C','àhashlib':'à hashlib',
      'etal.':'et al.','EUROCRYPT2026':'EUROCRYPT 2026','ePrint2026':'ePrint 2026','mécanismesSHA256à':'mécanismes SHA-256 à ',
      'étapes50':'étapes 50','étape49':'étape 49','numérique32':'numérique 32'}.items():text=text.replace(a,b)
    return text

def main():
    conf=read('confirmation_summary.json');large=read('full32_summary.json');freeze=read('frozen_policy.json')
    status=read('experiment_status.json');selected=freeze['selected_cut']
    assert selected==43 and large['completed']
    ratios=[v['ratio_optimized61_to_selected'] for v in conf]
    low,high,med=min(ratios),max(ratios),statistics.median(ratios)
    slowdown_saved=[1-1/r for r in ratios]
    mlarge={v['cut']:v for v in large['methods']}
    x=large['preimages'][0];bytes_hex=x.to_bytes(4,'little').hex()
    table=[]
    for row in sorted(conf,key=lambda r:r['id']):
        a,b,c=(row['methods'][str(k)] for k in [64,61,43])
        table.append(f"{row['id']}: 64={a['median_seconds']:.6f}s; 61={b['median_seconds']:.6f}s; 43={c['median_seconds']:.6f}s; rapport61/43={row['ratio_optimized61_to_selected']:.4f}.")
    text=f'''R30 — CE QUI MANQUE ET CE QUI EST MAINTENANT DÉMONTRÉ
4 décembre 2026 — recherche pour Mohammed Messaoudene

RÉSULTAT PRINCIPAL
La méthode générale permettant de retrouver rapidement une entrée à partir d'un
MD5 arbitraire n'est pas obtenue. Ce qui manque est un moyen de résoudre les
relations internes ou de générer leurs solutions sans examiner tout le domaine.
La fonction directe exacte, ses sous-fonctions et plusieurs relations inverses
locales sont déjà disponibles. Leur existence ne fournit pas ce générateur.

Un bénéfice local concret a toutefois été construit, exécuté et confirmé :
sur les domaines numériques annoncés, une contrainte obtenue en remontant MD5
permet de rejeter les candidats plus tôt. Le gain de temps total mesuré sur six
cibles nouvelles est de{low:.3f}à{high:.3f}par rapport au comparateur anticipé 61,
avec une médiane des six rapports égale à{med:.3f}. Cela correspond à environ
{100*min(slowdown_saved):.1f}à{100*max(slowdown_saved):.1f}% de temps économisé.

L'expérience supplémentaire parcourt effectivement tout le domaine de32bits :
4 294 967 296 valeurs, pour une nouvelle cible. Notre filtre trouve la préimage
en{mlarge[43]['wall_seconds_including_process_pool']:.3f}s avec4processus ;
le comparateur61 effectue le même parcours en{mlarge[61]['wall_seconds_including_process_pool']:.3f}s.
Les deux parcourent TOUTES les valeurs, même après la découverte de la préimage.
L'accélération ne correspond donc pas à une réduction du nombre initial de x.
Ce n'est pas une revendication de nouveauté, de record ou d'inversion générale.

1. LA PIÈCE EXACTEMENT MANQUANTE
Une relation telle que R_Y(x)=0 peut être plus économique à tester que MD5(x)=Y.
Mais, si sa résolution se fait en calculant R_Y(x) pour chacun des2^n x, le coût
reste proportionnel à2^n. La pièce manquante serait un algorithme qui construit
directement un petit ensemble Gamma(Y), comprenant une préimage lorsqu'elle existe
dans le domaine visé, à un coût total inférieur à l'examen de tous ces x.

Il faut donc simultanément :
- une relation exacte avec le MD5 complet, padding et IV compris ;
- une manière peu coûteuse de produire les solutions candidates ;
- une vérification128bits et un bilan construction+recherche+mémoire+validation.
Notre nouveau filtre satisfait la première condition et rend la troisième
mesurable ; il ne satisfait pas la génération rapide générale de la deuxième.

L'idée x→y=f(x) est correcte. Nous avons ici utilisé ses sous-fonctions pour
obtenir une vraie relation inverse utile. L'étape encore ouverte est algorithmique :
résoudre cette relation efficacement lorsque beaucoup de bits restent libres.

2. DOMAINE ET CONVENTION
L'entrée numérique x est encodée en x.to_bytes(L,'little'), sur exactement L octets.
Le digest complet est un nombre de128bits, affiché en hexadécimal. Ce ne sont pas
les caractères de la notation décimale de x qui sont hachés. Les octets du message
peuvent être non textuels ; aucune restriction UTF-8 n'est imposée.

La confirmation répétée comprend trois cibles de3octets avec24bits libres,
puis trois cibles de4octets dont seuls24bits sont libres. Dans le second cas,
l'octet de poids fort est zéro. L'expérience supplémentaire utilise4octets et
les32bits libres. Tous ces messages utilisent le vrai MD5 avec son bloc rempli,
ses64mises à jour, son IV standard et ses quatre additions finales.

3. COMMENT L'INVERSE LOCAL DEVIENT UN FILTRE
Notons Q_i le nouveau mot interne au pas i (numérotation1..64).
Une étape s'écrit, modulo2^32 :
 Q_i=Q_(i-1)+ROL_s(Q_(i-4)+phi(Q_(i-1),Q_(i-2),Q_(i-3))+M_g+T_i).
Elle s'inverse exactement sur le plus ancien mot :
 Q_(i-4)=ROR_s(Q_i-Q_(i-1))-phi(Q_(i-1),Q_(i-2),Q_(i-3))-M_g-T_i.

Pour L<=4, seul M0 varie. Son dernier usage a lieu au pas49. Les mots des pas50
à64 sont connus grâce à la longueur et au padding. À partir du digest cible Y,
on soustrait l'IV mot par mot puis on remonte ces15pas une fois par cible.
On obtient q46,q47,q48,q49 sans connaître x.

Le pas49, où M0 est inconnu, devient :
             Q45(x)+M0(x)=C49(Y) modulo2^32.
 C49=ROR6(q49-q48)-I(q48,q47,q46)-T49.
Cette relation est exactement le type de combinaison d'inversions locales et
de relations entre inconnues que demandait le projet. Pour la tester, il suffit
de calculer Q45 au lieu d'achever les64pas pour chaque candidat.

L'adaptation exploite ensuite les XOR du troisième tour :
 A48=ROR23(q48-q47)-M2-T48 ; B48=q47 xor q46 ;
 A47=ROR16(q47-q46)-M15-T47.
 b45=C49-M0 ; b44=A48-(B48 xor b45) ;
 b43=A47-(q46 xor b45 xor b44).
Le filtre retenu est Q43(x)=b43(x;Y). Le membre droit coûte6opérations de mot,
en plus du calcul direct jusqu'au pas43 et de la comparaison.
La préparation cible est incluse dans les chronométrages.

Ces égalités sont des conditions nécessaires. Chaque survivant est vérifié par
un calcul MD5 complet et une comparaison des128bits. Un simple filtre32bits
n'est jamais accepté comme préimage. Aucun tour du vrai hash n'a été supprimé
de l'équivalence ; le suffixe a été traité rétrogradement.

4. BOUCLE EXÉCUTÉE ET SOURCES GELÉES
Trois agents logiciels spécialisés ont travaillé avec le coordinateur : preuve,
revue de la littérature et audit indépendant. Aucun chercheur humain externe,
service payant, GPU ou ressource institutionnelle n'a été mobilisé.

La boucle a suivi : repriseR29 → preuve du suffixe → relations45/44/43 → pilote
de six variantes → sélection du meilleur coût → gel des sources → nouvelles
cibles → confirmation → examen32bits → audit des reçus.

Le pilote compte54scans (3cibles,6méthodes,3répétitions). Les méthodes testées
sont64,61,46,45,44,43. Le critère de sélection est la médiane des médianes des
trois cibles pilotes. Il a retenu43. La politique et les SHA256 des sources sont
figés dans results/frozen_policy.json avant la génération des six cibles nouvelles.
La confirmation comporte90scans (6cibles,3méthodes,5répétitions).
Son résultat n'a pas servi à changer la méthode sélectionnée.

5. MESURES RÉPÉTÉES SUR24BITS
Chaque ligne ci-dessous représente les médianes de5parcours exhaustifs de2^24
valeurs. Les nombres sont en secondes, préparation et validation des survivants
incluses. La méthode61 compare le premier mot final dès qu'il est disponible.
La méthode64 est une référence sans filtre anticipé.

{chr(10).join(table)}

Les six cibles sont nouvelles et différentes de celles du pilote. Toutes les
méthodes retrouvent une préimage identique pour chaque cible. Pour chacune des
six cibles, même le plus lent des cinq essais43 est plus rapide que le plus
rapide des cinq essais61. Les données ne sont pas traitées comme90cibles
indépendantes : ce sont six cibles répétées et comparées.

Les tests sont exécutés sur un hôte partagé, avec le processus séquentiel attaché
à un CPU. Les noyaux proviennent des mêmes opérations et sont compilés avec les
mêmes optionsGCC. La vectorisation est désactivée pour la comparaison scalaire.
Nous ne comparons pas le temps du C spécialisé à celui d'une bouclePython.
Le comparateur61 est une référence optimisée explicite, pas le meilleur moteur
de recherche connu. Ces chiffres ne démontrent pas une supériorité sur les
implémentationsGPU/SIMD ou d'autres optimisations préexistantes.

6. UNE VÉRITABLE CIBLE SUR LE DOMAINE COMPLET32BITS
Digest cible : {large['target_hex']}
Entier retrouvé : {x}
Octets du message little-endian, en hexadécimal : {bytes_hex}
Vérification : hashlib.md5(bytes.fromhex('{bytes_hex}')).hexdigest()
              == '{large['target_hex']}'

Méthode43 : {mlarge[43]['visited']}candidats visités ; {mlarge[43]['stage_survivors']}survivants ;
{mlarge[43]['full_checks']}MD5complets de validation ; {mlarge[43]['matches']}préimage.
Temps écoulé incluant création/fermeture des processus :
{mlarge[43]['wall_seconds_including_process_pool']:.6f}s.
Somme des durées murales des16tâches : {mlarge[43]['sum_worker_total_seconds']:.6f}s.

Méthode61 : {mlarge[61]['visited']}candidats visités ; {mlarge[61]['stage_survivors']}survivants ;
{mlarge[61]['full_checks']}MD5complets de validation ; {mlarge[61]['matches']}préimage.
Temps écoulé : {mlarge[61]['wall_seconds_including_process_pool']:.6f}s.
Somme des durées murales des16tâches : {mlarge[61]['sum_worker_total_seconds']:.6f}s.

Le rapport des temps de cet essai est{large['single_run_ratio_61_to_selected']:.4f}.
Il n'y a qu'une cible et une exécution par méthode, dans l'ordre43puis61.
La preuve comparative principale est donc la série répétée24bits ; cet essai
32bits confirme la portée et donne un chronométrage complémentaire.
Les sommes de durées des tâches NE sont PAS des mesures de tempsCPU.
Les16intervalles publics disjoints couvrent [0,2^32) sans trou ni recouvrement.
Le programme prépare la cible16fois (une par tâche), soit240pas inverses pour
la méthode43, comptés dans le coût.

7. AUDITS ET INTÉGRITÉ
Les audits sont séparés des temps de recherche. Ils comprennent :
- oraclePython indépendant :4096inversions de pas arbitraires ;2054concordances
  MD5/hashlib et relations45/46 ;8cibles sur un domaine exhaustif de4096valeurs ;
- auditC :1040digests comparés àhashlib ;168contrôles de scans/compteurs ;
  12intervalles de frontière, dont la valeur2^32-1 et la borne finale2^32 ;
- audit de théorie :1760messages (32par longueur1..55), frontières et équations
  affines vérifiées ;128cas pour les trois expressions43/44/45 ;
- revue des JSONL, du gel, des SHA256 et des préimages de confirmation.

Les états rétrogrades de l'auditC sont obtenus en inversant littéralement les
pas, sans appeler les expressions simplifiées testées. Les compteurs de filtre
et de validations sont contrôlés. Les sources des messages sont séparées du
moteur. Ce cloisonnement n'est ni un aveugle externe ni une sandbox de sécurité.

La compilation, le développement, la recherche de sources et les audits ne sont
pas dans le temps par cible : ce sont des coûts de construction de l'outil.
Le pilote et la confirmation automatisée ont pris {status['elapsed_wall_seconds']:.3f}s
de temps écoulé dans cette exécution. Les deux parcours32bits sont séparés.
Nous ne revendiquons pas un avantage de coût pour une unique utilisation qui
devrait financer tout ce travail de développement.

8. CE QUI SE PASSE QUAND ON ÉLARGIT LE MESSAGE
Si tous les octets sont inconnus dans un message d'au plus55octets :
  1..4octets : dernier pas variable49 ; filtre frontière46 ; relation affine45.
  5..8octets : dernier pas variable56 ; filtre frontière53 ; relation affine52.
  9..36octets : dernier pas variable63 ; filtre frontière60 ; relation affine59.
  37..55octets : dernier pas variable64 ; filtre frontière61 ; relation affine60.
Ces seuils sont prouvés par l'ordre des mots. Ils ne sont pas des benchmarks
d'inversion sur ces plus grands domaines. Le suffixe gratuitement préparable
se raccourcit, puis disparaît.

Pour1000bits (125octets), le MD5 rempli contient trois blocs. Le dernier peut
être connu, mais son état d'entrée H est inconnu. La sortie vaut H+P_bloc(H),
mot par mot. Inverser la permutation P_bloc lorsque ses arguments sont connus
ne résout pas l'équation H+P_bloc(H)=Y. Le gain mesuré ici ne s'étend donc pas
automatiquement à1000bits libres.

9. CE QUE LA LITTÉRATURE2026 CHANGE DANS L'ORIENTATION
Le travail de Guo etal., EUROCRYPT2026/ePrint2026/353, annonce une amélioration
théorique sur MD5complet par une recherche automatisée de configurations
forward/backward. Son annexe détaillée donne environ2^122.5pour une préimage.
Le tableau initial écrit2^122.4 ; cette divergence du même manuscrit est signalée.
Il s'agit d'un résultat attribué aux auteurs, non reproduit dans notre expérience.
Cette approche transforme des dépendances internes en gain d'exposant, mais le
coût annoncé reste impraticable. Il ne s'applique pas directement à notre domaine
de4octets ou à une longueur de texte imposée.

À titre d'échelle arithmétique,2^122.5≈7.52×10^36. Même en supposant artificiellement
10^12unités de ce coût par seconde, cela représente≈2.38×10^17années. Ce débit
est une hypothèse illustrative, pas une mesure de notre matériel.

Les sources primaires et la distinction pseudo-préimage/préimage figurent dans
SOURCES.txt et literature/REVUE_SOURCES.txt. Le code public consulté démontre
des mécanismesSHA256à44pas ; nous n'avons pas exécuté une inversionMD5générale.

10. LA DIRECTION SCIENTIFIQUE CONCRÈTE
Pour dépasser le gain constant, il faut créer une structure qui évite la visite
de tous les x : familles indépendantes pour un appariement au milieu, invariant
utile, paramétrisation avec peu de branches, ou système de relations résoluble.
Une IA peut chercher des supports de bits, des états intermédiaires, des ordres
d'élimination, puis demander au programme et au vérificateur de tester ses choix.
L'avantage doit subsister après coût des listes, retenues, compatibilités entre
les quatre réemplois des mots, padding et conversion vers l'IV réel.

Un filtre qui ne garde que deux candidats après avoir coûté4,29milliards
d'évaluations ne réalise pas encore ce saut. Ce dossier établit précisément
jusqu'où l'idée locale fonctionne, avec un bénéfice mesuré ; il ne remplace
pas le mécanisme général encore à découvrir.

STATUT FINAL
Bénéfice sur le domaine testé : CONFIRMÉ.
Réduction d'exposant du nombre de candidats par notre méthode : NON ÉTABLIE.
Méthode générale et pratique MD5→entrée : NON OBTENUE.
Aucune impossibilité mathématique générale n'est démontrée.
'''
    # French spacing in the report is intentional prose, clean frequent fused tokens.
    substitutions={'de32':'de 32','de24':'de 24','de64':'de 64','de16':'de 16','de3octets':'de 3 octets',
      'de4octets':'de 4 octets','environ2':'environ 2','à1000':'à 1000','pour1000':'pour 1000',
      'modulo2':'modulo 2','sur24':'sur 24','sur32':'sur 32','bit':'bit'}
    for a,b in substitutions.items():text=text.replace(a,b)
    (ROOT/'RAPPORT_R30.txt').write_text(polish(text))
    decision={'local_benefit_confirmed':True,'general_inverse_found':False,'candidate_count_exponent_reduced':False,
       'chosen_cut':selected,'confirmed_domain_bits':24,'full32_domain_verified':True,
       'median_ratio_over_six_targets':med,'min_ratio':low,'max_ratio':high,
       'full32_preimage':x,'full32_target':large['target_hex'],'interpretation':'constant per-candidate cost reduction only',
       'novelty_claim':False,'state_of_art_speed_claim':False}
    (R/'DECISION.json').write_text(json.dumps(decision,indent=2)+'\n')
    ledger=[
      {'phase':'review_R29','result':'unit substitutions had no inversion advantage; no prior benchmark rerun claimed'},
      {'phase':'theory','result':'known suffix inverted; last unknown message use converted to relationQ45+M0=C49'},
      {'phase':'adaptation','result':'derive cheaper forward filtersQ44andQ43 with backward word operation cost'},
      {'phase':'pilot','runs':54,'selected_cut':43},
      {'phase':'freeze','receipt':'results/frozen_policy.json','confirmation_targets_generated_after':True},
      {'phase':'confirmation','runs':90,'fresh_targets':6,'median_ratio':med},
      {'phase':'full32','runs':2,'fresh_targets':1,'visited_per_method':2**32,'validated':True},
      {'phase':'independent_audit','receipts':['audit/c_kernel_audit_receipt.json','audit/campaign_receipt_audit.json','theory/THEORY_AUDIT.json']},
      {'phase':'verdict','local':'confirmed','general':'not obtained'}]
    (R/'LOOP_LEDGER.json').write_text(json.dumps(ledger,indent=2)+'\n')
    print(json.dumps(decision,indent=2))

if __name__=='__main__':main()
