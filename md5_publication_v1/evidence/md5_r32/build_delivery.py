"""Build the honest campaign report and durable scientific mission state."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text())


def main():
    coordinates = read('coordinates/SUMMARY.json')
    zeros = read('zeros/SUMMARY.json')
    gate = read('audit/EVIDENCE_GATE_TESTS.json')
    cross = read('audit/CROSS_REVIEW.json')
    eq = read('coordinates/EQUATION_AUDIT.json')
    checkpoint = read('controller/run/CHECKPOINT.json')
    registered_jobs = len(read('controller/PLAN.json')['jobs'])
    assert zeros['status'] == gate['status'] == cross['status'] == eq['status'] == 'PASS'
    assert checkpoint['scientific_status'] == 'OPEN'
    assert checkpoint['general_inverse_found'] is False
    automation_path = ROOT / 'AUTOMATION_RECEIPT.json'
    automation = json.loads(automation_path.read_text()) if automation_path.exists() else None
    extra = read('results/DELIVERY_CONTEXT.json')
    state = {
        'schema': 1,
        'mission_id': 'MD5_PREIMAGE_AUTONOMOUS',
        'campaign': 'R32',
        'revision': 1,
        'scientific_status': 'OPEN',
        'execution_status': 'CHECKPOINT',
        'general_inverse_found': False,
        'new_md5_inversion_speedup_found': False,
        'objective': 'A practical, correctly scoped method producing a preimage of a full standard MD5 digest, with all costs and independent verification.',
        'not_success': ['forward formula', 'collision', 'free-IV pseudopreimage',
                        'reduced rounds', 'partial digest', 'small-domain enumeration',
                        'synthetic control', 'UNKNOWN', 'symbolic size reduction alone'],
        'current_campaign': {
            'new_md5_preimages': 0,
            'coordinate_maps_examined': coordinates['coordinate_cases'] // coordinates['fresh_targets'],
            'fresh_coordinate_targets': coordinates['fresh_targets'],
            'odd_unit_md5_witnesses': zeros['md5_witnesses_replayed'],
            'claim_scope': 'Precise classes of residual transformations, not impossibility of general inversion.',
            'Q2_noninjectivity_already_present_in_R4': True,
            'controller_current_registered_jobs': registered_jobs,
            'controller_validation_receipts': len(checkpoint['completed']),
            'controller_automatically_certifies_general_success': False,
        },
        'history': extra['history'],
        'critical_next_action': extra['critical_next_action'],
        'no_repeat_without_new_reason': [
            'same SMT timeout portfolio', 'same rank certificates under renamed coordinates',
            'odd-unit normalization to repair the certified naive lifting failures',
            'local inverse without compatibility with the complete digest',
            'dense bucket orders already exceeding the recorded resource budget',
        ],
        'science_and_execution_are_separate': True,
        'artifacts': {
            'prompts': 'PROMPTS_ADAPTES_MD5.txt', 'history_audit': extra['history_audit_file'],
            'next_critical_experiment': 'NEXT_CRITICAL_EXPERIMENT.txt',
            'cross_review': 'audit/CROSS_REVIEW.json', 'checkpoint': 'controller/run/CHECKPOINT.json',
            'report': 'RAPPORT_R32.txt',
        },
        'automation': automation,
        'future_run_rules': [
            'Read this latest durable state and the reviewed prompt before choosing a hypothesis.',
            'Record an explicit structural difference from prior experiments.',
            'Use real tools and measured evidence; do not infer activity from a schedule alone.',
            'Use a fresh finite per-run budget and checkpoint without calling it scientific success.',
            'Persist new evidence and replace this state with a version guard, retaining lineage.',
            'Notify only a verified inversion cost improvement, general success, or a new actionable access blocker.',
            'Do not ask the user to send continue.',
        ],
    }
    (ROOT / 'MISSION_STATE_R32.json').write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n')
    decision = {'general_inverse_found': False, 'new_inversion_cost_benefit': False,
                'scientific_status': 'OPEN', 'execution_status': 'CHECKPOINT',
                'three_user_prompts_adapted_and_applied': True,
                'general_impossibility_claim': False,
                'history_read_not_all_code_reproduced': True,
                'autonomous_driver_not_a_discovery_algorithm': True,
                'automation_confirmed': bool(automation and automation.get('confirmed_enabled'))}
    (ROOT / 'results/DECISION.json').write_text(json.dumps(decision, ensure_ascii=False, indent=2) + '\n')
    scheduling = ('Une reprise horaire est enregistrée et activée. La confirmation et son identifiant '\
                  'figurent dans AUTOMATION_RECEIPT.json. Cela confirme la programmation, pas une '\
                  'exécution continue ni une découverte future.') if decision['automation_confirmed'] else \
                 'À la génération de ce document, aucune reprise future n’est encore confirmée dans le reçu local.'
    report = f'''R32 — TROIS PROMPTS ADAPTÉS, EXÉCUTÉS ET AUDITÉS
4 décembre 2026

RÉSULTAT SCIENTIFIQUE

La méthode générale et praticable « digest MD5 complet → préimage » n'est pas
trouvée. Le présent dossier ne change pas ce critère en une réussite locale.
Deux familles de transformations ont été examinées, des preuves ont été
revérifiées et les trois prompts de l'utilisateur ont été adaptés puis appliqués.

1. EXÉCUTION DES TROIS PROMPTS

Cadre : objectif de préimage valide, conventions MD5 standard, protocole de coût,
sources et preuves explicitement distinguées. Le fichier PROMPTS_ADAPTES_MD5.txt
contient les trois modules complets, leur enchaînement et leurs critères.

Moteur : étude de quatre coordonnées numériques, recherche de témoins internes,
équation exacte de raccordement au digest complet, étude des transformations de
zéros par unités impaires, contrôles positifs et contre-revue indépendante.
L'adaptation suivante est décrite dans NEXT_CRITICAL_EXPERIMENT.txt et dans le
reçu de son test de faisabilité lorsqu'il a été exécuté.

Audit historique : {extra['history']['coverage_sentence']}
Lire ces rapports ne signifie pas avoir réexécuté tous les anciens programmes.
Les résultats R30/R31 locaux et les résultats R32 disposent de leurs reçus.
La revue a retrouvé des antécédents de coordonnées non linéaires, retenues,
propagation, jonctions et élimination. La non-injectivité de Q2 était déjà
signalée dans R4 : les témoins R32 la confirment, sans en faire une nouveauté.

2. RÉSULTAT ALGÉBRIQUE : LES FACTEURS IMPAIRS

Soit un résidu R_Y(x) modulo 2^32. Pour toute fonction U_Y(x) partout impaire :

    U_Y(x) R_Y(x) = 0 (mod 2^k)  si et seulement si  R_Y(x) = 0 (mod 2^k).

Ceci vaut pour chaque k de 1 à 32, car une valeur impaire possède un inverse
modulo 2^k. Le facteur peut être non linéaire et dépendre du digest. Cette preuve
couvre tous ces facteurs ; elle n'est pas extrapolée d'un échantillon d'essais.

Conséquence utile pour ce dossier : les préfixes de vraies solutions rejetés par
le relèvement naïf R31 restent rejetés après toute transformation de cette famille.
Les témoins excluent aussi la transformation de ces résidus précis en polynômes
ordinaires à coefficients entiers modulo 2^32 par un tel facteur impair.

Exemple exact : pour le digest 6fa71124fde06d193545d236c6588ca2 et la coupe 43,
la vraie entrée de contrôle x*=3753444709 vérifie R(x*)=0. Pourtant x* vaut 1
modulo 4 et R(1) vaut 2 modulo 4. Tout polynôme à coefficients entiers conserve
ces congruences, tandis que tout multiple impair de 2 reste 2 modulo 4.

Cette exclusion ne concerne pas les autres fonctions à mêmes zéros, les
coordonnées différentes, les polynômes booléens, les polynômes rationnels à
valeurs entières ou le corps GF(2^32). Elle ne prouve aucune impossibilité
générale d'inverser MD5.

Vérifications : {zeros['md5_witnesses_replayed']} témoins MD5 revérifiés ;
{zeros['exhaustive_small_width_pairs']} couples résidu/unité exhaustifs de largeur 1 à 8 bits ;
{zeros['exhaustive_small_width_divisibility_tests']} tests élémentaires de divisibilité.
Les 128 racines directes du contrôle positif appartiennent à une famille
synthétique factorisée. Ce ne sont pas 128 inversions MD5.

3. CHANGEMENTS DE COORDONNÉES ET FONCTION EXACTE

Pour x encodé sur quatre octets little-endian, la première étape donne :

    z = Q1(x) = B0 + ROL7(x + 0xd76aa477) modulo 2^32,
    x = ROR7(z - B0) - 0xd76aa477 modulo 2^32.

C'est une bijection prouvée sur les 2^32 mots. Elle conserve donc 32 bits
inconnus. Le message x reste nécessaire lors de ses autres utilisations dans
le calendrier MD5. Une étape de calcul évitée ne suffit pas à prouver un gain net.

Quatre coordonnées explicites ont été testées sur deux nouvelles cibles. Les
certificats de séparation portent sur les identités déclarées de leurs résidus,
pas sur tous les changements de variables possibles. Les 7 936 lignes sont
réparties en 248 matrices de 32 vecteurs indépendants chacune ; elles ne sont
pas toutes indépendantes entre elles dans un espace de dimension 32.

Une équation scalaire qui rassemble les quatre écarts d'état aux étapes 43–46
est exactement équivalente au digest complet, dans ce domaine de quatre octets.
Elle a passé {eq['full_MD5_equivalence_checks']} contrôles, dont {eq['planted_positive_checks']} positifs.
Cette construction ne fournit pas une résolution rapide de l'équation.

Deux paires prouvent que Q2 et Q3 seuls sont non injectifs. Le MD5 complet des
deux messages de chaque paire diffère. Q4 reste UNKNOWN après trois secondes ;
ce statut ne prouve ni son injectivité ni sa non-injectivité.

4. CE QUI PEUT RÉELLEMENT RÉDUIRE LA RECHERCHE

Une branche de préfixe doit être conservée lorsqu'elle admet au moins une
complétion compatible avec le digest complet. Pour n bits d'entrée, définir :

    P(Y,k,p) = [il existe s, 0 <= s < 2^(n-k),
                tel que MD5(encode(p + 2^k s)) = Y].

Ce prédicat est exact. Tester seulement R(p)=0 modulo 2^k n'est généralement
pas équivalent. Si P est calculé à faible coût, il permet de choisir les bits
sans jeter de vraie solution. Mais son calcul peut lui-même contenir toute la
difficulté d'inversion. L'existence de cette définition n'est pas un algorithme
rapide.

La suite proposée matérialise ce prédicat par élimination existentielle exacte
de facteurs booléens : jointure par AND, projection par OR, conservation des
choix pour reconstruire une préimage. Son coût dépend des facteurs intermédiaires.
La priorité est donc de mesurer leur taille et le travail des jointures avant
de construire des tables énormes. {extra['critical_next_action']['report_sentence']}

5. EXÉCUTION, REPRISE ET LIMITES

Le contrôleur a terminé les {registered_jobs} travaux du plan courant de validation.
Le journal conserve {len(checkpoint['completed'])} reçus achevés, versions successives comprises.
Il conserve les reçus, vérifie les empreintes et écrit un checkpoint. Les tests
adverses du garde-fou de preuves ont passé {gate['checks']} cas synthétiques ; ils
n'évaluent pas une performance d'inversion. La revue du contrôleur et ses tests
de reprise sont conservés séparément dans audit.

Le script de contrôle n'invente pas de nouvelles méthodes. Les agents de
recherche effectuent les dérivations, le choix des pistes et la contre-revue.
Une reprise ne doit pas renommer une ancienne tentative pour la rejouer, ni
transformer un timeout ou une file vide en succès scientifique.

{scheduling}

À chaque reprise, la mission repart du journal persistant ; les pistes déjà
réfutées restent enregistrées avec leur périmètre. Les communications ne
demandent pas à l'utilisateur de relancer chaque étape. Une limite de calcul
reste un CHECKPOINT. Aucun programme ne peut garantir la découverte demandée
simplement en fixant « succès » comme condition de sortie.

6. SOURCES ET REPRODUCTION

Les preuves et témoins de cette campagne se trouvent dans coordinates, zeros,
audit et le registre historique. Le manifeste SHA-256 identifie les fichiers
distribués. README.txt indique les commandes de reproduction.

Source primaire consultée pour le contexte extérieur : Guo, Li, Liu, Wang,
Zhang, « Dual-Syncopation Meet-in-the-Middle Attacks: New Results on SHA-2 and
MD5 », EUROCRYPT 2026 / IACR ePrint 2026/353,
https://eprint.iacr.org/2026/353 . Ses attaques théoriques et son outillage ne
sont pas revendiqués ici comme une reproduction ni comme une inversion pratique.

ÉTAT FINAL DE CETTE EXÉCUTION : CHECKPOINT.
ÉTAT SCIENTIFIQUE DE LA MISSION : OPEN ; succès général non démontré.
'''
    (ROOT / 'RAPPORT_R32.txt').write_text(report)
    print(json.dumps({'state': 'OPEN', 'general_inverse_found': False,
                      'report': str(ROOT / 'RAPPORT_R32.txt'),
                      'state_file': str(ROOT / 'MISSION_STATE_R32.json')}))


if __name__ == '__main__':
    main()
