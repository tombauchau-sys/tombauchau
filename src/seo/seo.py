"""Référencement : titres courts, liens entre dossiers et mesures, fil d’Ariane, dates de modification réelles (22/12/2026)."""
import hashlib, html as H, json
from pathlib import Path
HERE = Path(__file__).resolve().parent

TITLES = {
    'gouvernements.html': 'Liste des gouvernements belges depuis 1999 : partis et mesures',
    'fiche-chomage.html': 'Taux de chômage en Belgique : 6,2 % en 2025, 339 000 chômeurs',
    'allocations-chomage.html': 'Allocations de chômage en Belgique : montants 2026 et durée',
    'dossier-immigration.html': 'Immigration en Belgique : chiffres, asile et emploi',
    'dossier-finances.html': 'Dette publique belge, déficit et dépenses : les chiffres',
    'dossier-emploi.html': 'Taux d’emploi en Belgique, chômage et invalidité : les chiffres',
    'dossier-pensions.html': 'Pensions en Belgique : montants, âge de départ et coût',
    'mesures.html': 'Salaire minimum, impôts, loyers : 32 politiques évaluées',
    'theme-emploi.html': 'Emploi en Belgique : l’essentiel en deux minutes',
    'theme-finances.html': 'Finances publiques belges : l’essentiel en deux minutes',
    'theme-pensions.html': 'Pensions en Belgique : l’essentiel en deux minutes',
    'theme-immigration.html': 'Immigration en Belgique : l’essentiel en deux minutes',
    'theme-justice.html': 'Justice et sécurité en Belgique : l’essentiel en deux minutes',
    'theme-sante.html': 'Santé en Belgique : l’essentiel en deux minutes',
    'theme-education.html': 'Éducation en Belgique : l’essentiel en deux minutes',
    'theme-inegalites.html': 'Pauvreté et inégalités en Belgique : l’essentiel en deux minutes',
    'theme-climat.html': 'Climat et énergie en Belgique : l’essentiel en deux minutes',
    'theme-logement.html': 'Logement en Belgique : l’essentiel en deux minutes',
    'theme-fiscalite.html': 'Impôts en Belgique : l’essentiel en deux minutes',
}
# Titres des fiches Mesures : le nom courant de la mesure d’abord, 65 caractères au plus
MESURES = {
    'age-pension': 'Reculer l’âge de la pension : quels effets ?',
    'aides-embauche': 'Aides à l’embauche : créent-elles de vrais emplois ?',
    'allocations-chomage': 'Limiter les allocations de chômage : quels effets sur l’emploi ?',
    'allocations-familiales': 'Augmenter les allocations familiales : quels effets ?',
    'amnistie-fiscale': 'Amnistie fiscale : ce qu’elle rapporte vraiment',
    'austerite-2010': 'Austérité 2010-2014 : quels effets sur la dette et l’emploi ?',
    'complement-bas-salaires': 'Bonus à l’emploi et prime d’activité : quels effets ?',
    'cotisations-patronales': 'Baisse des cotisations patronales : crée-t-elle des emplois ?',
    'impot-fortune': 'Impôt sur la fortune : fait-il fuir les riches ?',
    'impot-revenu': 'Baisser l’impôt sur le revenu : quels effets ?',
    'impot-societes': 'Baisser l’impôt des sociétés : quels effets ?',
    'integration-obligatoire': 'Parcours d’intégration obligatoire : quels effets ?',
    'interdiction-fumer': 'Interdiction de fumer dans les lieux publics : quels effets ?',
    'licenciements': 'Faciliter les licenciements : quels effets sur l’emploi ?',
    'loyers': 'Encadrement et gel des loyers : quels effets ?',
    'mini-jobs': 'Mini-jobs : un tremplin vers l’emploi ?',
    'peines-prison': 'Peines de prison plus longues : moins de délinquance ?',
    'plafond-prix-energie': 'Plafonner les prix de l’énergie : quel bilan depuis 2022 ?',
    'regularisations': 'Régularisation des sans-papiers : quels effets mesurés ?',
    'revenu-de-base': 'Revenu de base : ce que montrent les expériences en Europe',
    'revenu-minimum': 'Revenu minimum (RIS, RSA) : effets sur la pauvreté et l’emploi',
    'salaire-minimum': 'Salaire minimum : détruit-il des emplois ?',
    'taux-unique': 'Flat tax, taux unique d’impôt : quels effets ?',
    'taxe-carbone': 'Taxe carbone : effets sur les émissions et l’emploi',
    'taxe-sodas': 'Taxe sur les sodas : quels effets sur la santé ?',
    'taxe-transactions': 'Taxe sur les transactions financières : quels effets ?',
    'temps-de-travail': 'Réduction du temps de travail, 35 heures : quels effets ?',
    'titres-services': 'Titres-services : quels effets sur l’emploi ?',
    'transports-gratuits': 'Transports publics gratuits : moins de voitures ?',
    'tva-hausse': 'Hausse de la TVA : qui paie vraiment ?',
    'tva-restauration': 'Baisse de la TVA dans la restauration : quels effets ?',
    'zfe': 'Zones à faibles émissions (LEZ, ZFE) : quels effets ?',
}
for _s, _t in MESURES.items():
    TITLES[f'mesure-{_s}.html'] = _t

DESC = {
    'gouvernements.html': 'Les 13 gouvernements fédéraux belges depuis 1999 : dates, Premier ministre, partis, sièges, promesses et mesures adoptées. Sources officielles.',
    'fiche-chomage.html': 'Taux de chômage en Belgique en 2025 : 6,2 %, soit 339 000 personnes. Par Région, évolution depuis 2009, comparaison européenne et limites.',
    'mesures.html': 'Salaire minimum, chômage, impôts, loyers : ce que les études ont mesuré après 32 grandes mesures prises en Europe, effets positifs et négatifs.',
    'bibliographie.html': 'Toutes les sources d’Au plus Juste (statistiques officielles, textes, études, ouvrages) en APA 7 et en Chicago, avec les dossiers où elles sont citées.',
}

def desc_mesure(question):
    """Question de la fiche, puis une fin entière : jamais de phrase coupée."""
    for fin in (' Ce que les études européennes ont mesuré, effets positifs et négatifs.', ' Ce que les études européennes ont mesuré.', ' Les études européennes.', ''):
        if len(question + fin) <= 155:
            return question + fin
    return question

# Mesures liées à un thème sans lien direct dans la fiche
PLUS = {'emploi': ['revenu-de-base', 'complement-bas-salaires'], 'inegalites': ['revenu-de-base']}

def mesures_du_theme(name, fiches):
    ph = '__' + name.upper() + '__'
    return [s for s, f in fiches.items() if any(u.startswith(ph) for _, u in f.get('liens', [])) or s in PLUS.get(name, [])]

def bloc_mesures(name, fiches, theme):
    lst = mesures_du_theme(name, fiches)
    if not lst:
        return ''
    li = ''
    if name == 'emploi':
        li += ('<li><a href="allocations-chomage.html"><h4>Allocations de chômage : montants, conditions et durée</h4><p>Les règles et les montants de l’ONEM en 2026.</p></a></li>'
               '<li><a href="__FICHE__"><h4>Taux de chômage en Belgique</h4><p>Ce que le chiffre compte, et ce qu’il ne compte pas.</p></a></li>')
    li += ''.join(f'<li><a href="mesure-{s}.html"><h4>{H.escape(fiches[s]["titre"])}</h4><p>{H.escape(fiches[s]["question"])}</p></a></li>' for s in lst)
    return (f'<section class="sec papier hubq" id="mesures-liees" aria-labelledby="tMl"><div class="wrap"><span class="kick">Politiques évaluées</span>'
            f'<h2 class="giant" id="tMl">Ce que donnent <span>les mesures.</span></h2>'
            f'<p class="lede">{theme} : ce que les études ont mesuré après les mesures prises en Europe.</p>'
            f'<ul class="qlist">{li}</ul><p class="bbl"><a href="__MESURES__">Toutes les mesures évaluées →</a></p></div></section>\n')

def ariane(fname, title, themes, base):
    """Fil d’Ariane lu par les moteurs de recherche (données structurées)."""
    c = [('Au plus Juste', base)]
    p, _, n = fname[:-5].partition('-')
    court = title.split(' · ')[0]
    if p in ('dossier', 'idees') and n in themes:
        c += [(themes[n], f'{base}theme-{n}.html'), ('Graphiques et données' if p == 'dossier' else 'Penseurs et théories', base + fname)]
    elif p == 'theme' and n in themes:
        c += [(themes[n], base + fname)]
    elif p == 'mesure':
        c += [('Ce que donnent les mesures', base + 'mesures.html'), (court, base + fname)]
    elif fname in ('fiche-chomage.html', 'allocations-chomage.html'):
        c += [(themes['emploi'], base + 'theme-emploi.html'), (court, base + fname)]
    else:
        c += [(court, base + fname)]
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': a, 'item': u} for i, (a, u) in enumerate(c)]}

# ---------- date de modification : change seulement quand le contenu de la page change ----------
LM = HERE / 'lastmod.json'
_lm = json.loads(LM.read_text(encoding='utf-8')) if LM.exists() else {}

def lastmod(fname, html, today):
    h = hashlib.sha1(html.encode('utf-8')).hexdigest()[:16]
    if _lm.get(fname, [None])[0] != h:
        _lm[fname] = [h, today]
    return _lm[fname][1]

def save(fnames):
    LM.write_text(json.dumps({f: _lm[f] for f in sorted(fnames)}, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
