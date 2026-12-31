"""Rubrique « Ce que donnent les mesures » : index et une page par mesure évaluée."""
import json, sys, zlib, html as H
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'seo'))
import seo as SEO
E = H.escape
PREUVE = {'forte': 'Preuve forte', 'moyenne': 'Preuve moyenne', 'faible': 'Preuve faible', '': 'Non évalué'}
GROUPES = [('positif', 'Conséquences positives mesurées'), ('négatif', 'Conséquences négatives mesurées'),
           ('neutre', 'Ni gain ni perte mesurable'), ('incertain', 'Résultats divergents ou non établis')]

APPUIS = json.loads((HERE / 'appuis.json').read_text(encoding='utf-8'))
APPUI = {'M': 'Plusieurs sources', 'S': 'Synthèse d’études', 'O': 'Constat officiel', 'U': 'Une seule étude'}


def appui(slug, c):
    """Sur quoi repose un résultat (31/12/2026) : plusieurs sources, une synthèse, un constat officiel ou une seule étude."""
    if len(c[4]) != 1:
        return 'M' if c[4] else ''
    k = c[4][0]
    if k in APPUIS['O'].get(slug, []) or c[0] in APPUIS['O_lignes'].get(slug, []):
        return 'O'
    return 'S' if k in APPUIS['S'].get(slug, []) else 'U'


def load():
    d = json.loads((HERE / 'mesures.json').read_text(encoding='utf-8'))
    for p in sorted((HERE / 'fiches').glob('*.json')):
        f = json.loads(p.read_text(encoding='utf-8'))
        d['fiches'][f['slug']] = f
    return d

UNDER = '<svg class="da-under" viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M4 12 C 60 6, 120 16, 180 9 S 270 7, 296 12"/></svg>'

CSS = '''
.ms-open{min-height:auto;padding-bottom:clamp(40px,7vh,72px)}
.ms-open h1{max-width:23ch;font-size:clamp(44px,6.4vw,104px)}
.ms-open .da-mk{padding:0;margin:0}
.ms-lede{font-size:18px;line-height:1.6;max-width:68ch;margin:26px 0 0}
.ms-sec{background:var(--paper);color:var(--ink);padding:clamp(48px,8vh,88px) var(--gut)}
.ms-sec.alt{background:#F6EBD6}
.ms-sec h2{font:400 clamp(30px,3.4vw,46px)/1.08 var(--serif);margin:0 0 20px;max-width:24ch}
.ms-sec h3{font:600 18px/1.3 var(--sans);margin:30px 0 10px}
.ms-sec p,.ms-sec li{font-size:17px;line-height:1.6;max-width:72ch}
.ms-in{max-width:1120px;margin:0 auto}
.ms-tab{width:100%;border-collapse:collapse;margin:8px 0 0;font-size:15.5px;line-height:1.5}
.ms-tab th,.ms-tab td{text-align:left;vertical-align:top;padding:12px 14px 12px 0;border-top:1px solid rgba(30,25,20,.22)}
.ms-tab thead th{font:600 14px var(--sans);border-top:0}
.ms-tab td a{color:inherit}
.ms-b{display:inline-block;font:600 13px/1.2 var(--sans);padding:4px 9px;border-radius:999px;border:1.5px solid var(--ink);white-space:nowrap}
.ms-b.positif{background:#DCE9C9}.ms-b.négatif{background:#F4C9BE}.ms-b.neutre{background:#E7E2D8}.ms-b.incertain{background:#fff}
.ms-pv{font-size:13.5px;color:#5C544B;white-space:nowrap}
.ms-two{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.ms-two>div{border-top:2px solid var(--ink);padding-top:14px}
.ms-sec .ms-bilan{font:400 clamp(22px,2.2vw,30px)/1.35 var(--serif);max-width:44ch}
.ms-list{list-style:none;padding:0;margin:0;display:grid;gap:0}
.ms-list li{border-top:1px solid rgba(30,25,20,.22);padding:14px 0;display:flex;justify-content:space-between;gap:20px;align-items:baseline;max-width:none}
.ms-list a{color:inherit;font-weight:600}
.ms-st{font-size:14px;color:#5C544B;white-space:nowrap}
.ms-crit{counter-reset:c;list-style:none;padding:0}
.ms-crit li{counter-increment:c;padding-left:2.2em;position:relative;margin:0 0 10px}
.ms-crit li::before{content:counter(c);position:absolute;left:0;top:0;font:400 24px/1 var(--serif)}
.ms-sec p+p{margin-top:16px}
.ms-src{font-size:14px;color:#5C544B}.ms-src a{color:inherit}
.ms-two p{font-size:16px}
.ms-seul{margin-top:36px;border-top:2px solid var(--ink);border-bottom:2px solid var(--ink)}.ms-seul summary{cursor:pointer;padding:18px 0;font:400 clamp(24px,2.4vw,32px)/1.2 var(--serif)}.ms-seul summary span{font:600 16px var(--sans);margin-left:10px;white-space:nowrap}.ms-seul[open]{padding-bottom:24px}.ms-seul summary:focus-visible{outline:3px solid var(--pencil);outline-offset:3px}
.ms-back{font-size:16px}.ms-back a{color:inherit}
@media (max-width:760px){.ms-two{grid-template-columns:1fr}.ms-tab thead{display:none}.ms-tab tr{display:block;border-top:1px solid rgba(30,25,20,.22);padding:10px 0}.ms-tab td,.ms-tab tbody th{display:block;border:0;padding:4px 0}.ms-tab td[data-l]::before{content:attr(data-l) " : ";font-weight:600}}
'''

def opening(kicker, h1, claim_a, claim_mk, lede):
    return (f'<section class="da-open ms-open" aria-labelledby="t1"><p class="da-dossier">{kicker}</p><h1 id="t1">{h1}</h1>'
            f'<p class="da-claim">{claim_a} <span class="da-mk">{claim_mk}{UNDER}</span>.</p>'
            f'<p class="ms-lede">{lede}</p></section>\n')

def sec(title, inner, alt=False, sid=None):
    i = f' id="{sid}"' if sid else ''
    hid = 'h-' + (sid or str(zlib.crc32(title.encode('utf-8')) % 99999))
    return f'<section class="ms-sec{" alt" if alt else ""}"{i} aria-labelledby="{hid}"><div class="ms-in"><h2 id="{hid}">{title}</h2>{inner}</div></section>\n'

def index(d):
    fam = {}
    for fa, t, slug in d['panier']:
        fam.setdefault(fa, []).append((t, slug))
    lst = ''
    for fa in d['familles']:
        if fa not in fam: continue
        li = ''.join((f'<li><a href="mesure-{s}.html">{E(t)}</a><span class="ms-st">Sources relues</span></li>' if s in d['fiches']
                      else f'<li><span>{E(t)}</span><span class="ms-st">En préparation</span></li>') for t, s in fam[fa])
        lst += f'<h3>{E(fa)}</h3><ul class="ms-list">{li}</ul>'
    n = len(d['fiches'])
    body = opening('Ce que donnent les mesures', 'Qu’ont réellement donné les politiques prises en Europe ?',
                   'Des mesures défendues à gauche comme à droite,', 'à l’épreuve des études',
                   f'Augmenter le salaire minimum, réduire les allocations de chômage, baisser un impôt, geler les loyers : pour chaque mesure prise en Europe depuis 2000, cette rubrique rassemble ce que les études et les évaluations officielles ont mesuré ensuite, ses conséquences positives comme négatives, et la solidité des preuves. {n} fiche{"s" if n > 1 else ""} publiée{"s" if n > 1 else ""} sur {len(d["panier"])} mesures retenues.')
    crit = ('<ol class="ms-crit"><li>La mesure a été prise depuis 2000 dans plusieurs pays européens, si possible en Belgique.</li>'
            '<li>Elle a été au centre du débat public.</li><li>Elle a été évaluée par des études qui permettent de comparer les pays.</li></ol>'
            '<p>Le panier compte autant de mesures défendues plutôt à gauche que plutôt à droite. Pour chaque mesure, nous rassemblons le plus grand nombre possible d’épisodes évalués, dans plusieurs pays et à plusieurs dates : une conclusion tirée de nombreux cas est plus fiable qu’une conclusion tirée d’un seul.</p>')
    preuve = ('<ul><li><b>Preuve forte</b> : plusieurs études publiées dans des revues à comité de lecture, ou une synthèse, avec une méthode qui isole l’effet de la mesure en comparant avec un groupe qu’elle ne touche pas.</li>'
              '<li><b>Preuve moyenne</b> : une étude solide isolée, l’évaluation d’une institution publique, ou des résultats qui divergent.</li>'
              '<li><b>Preuve faible</b> : simulations, corrélations ou étude unique non relue.</li></ul>'
              '<p><b>Le consensus d’abord.</b> Les résultats confirmés par plusieurs sources, par une synthèse de nombreuses études ou par un constat officiel sont présentés en premier. Un résultat qui vient d’une seule étude est placé à part, sous le titre « Une seule étude, à confirmer ». Plusieurs sources ne veulent pas toujours dire accord : quand elles se contredisent, le résultat est classé « divergent ».</p><p>Sources admises : études relues par les pairs et évaluations d’institutions publiques (bureaux du Plan, banques centrales, instituts statistiques, autorités budgétaires, OCDE, Commission européenne). La presse et les organisations engagées ne servent jamais de preuve. Une mesure récente porte la mention « évaluation provisoire » tant que le recul manque.</p><p>Les fiches ne sont pas encore inscrites au registre de vérification : la mention « Sources relues », suivie d’une date, indique le jour où les études et les textes officiels cités ont été relus.</p>')
    return (body + sec('Les mesures évaluées', lst, sid='liste') + sec('Comment les mesures sont choisies', crit, True, 'methode-mesures')
            + sec('Comment la preuve est jugée', preuve, sid='preuve')
            + sec('Ce que cette rubrique ne fait pas', '<p>Elle ne dit pas quelle mesure il faut prendre : une même conséquence peut être jugée acceptable par les uns et inacceptable par les autres. Elle montre ce qui a été mesuré, ce qui reste discuté et ce que l’on ne sait pas.</p>', True))

def _refs(f, keys):
    R = {e[0]: e for e in f['etudes']}
    out = []
    for k in keys:
        if k.startswith('t:'):
            t, u = f['textes'][int(k[2:])]
            lab = t if " : " in t else t.split(", ")[0]
            if len(lab) > 120:
                lab = lab[:120].rsplit(" ", 1)[0] + "…"
            out.append(f'<a href="{u}" rel="noopener">{E(lab)}</a>')
        else:
            out.append(f'<a href="#e-{k}">{E(f["court"][k])}</a>')
    return f' <span class="ms-src">({"&#8239;; ".join(out)})</span>' if out else ''

def paras(f, key):
    v = f[key]
    if isinstance(v, str):
        return f'<p>{E(v)}</p>'
    def lead(t):
        if key == 'nuances' and '. ' in t:
            a, b = t.split('. ', 1)
            return f'<b>{E(a)}.</b> {E(b)}'
        return E(t)
    return ''.join(f'<p>{lead(t)}{_refs(f, r)}</p>' for t, r in v)

def fiche(d, f):
    R = {e[0]: e for e in f['etudes']}
    ep = ''.join(f'<tr><td data-l="Pays"><b>{E(x[0])}</b></td><td data-l="Quand">{E(x[1])}</td><td data-l="Mesure">{E(x[2])}</td><td data-l="Sources">{_refs(f, x[3] if len(x) > 3 else []).replace(" <span class=\"ms-src\">(", "<span class=\"ms-src\">").replace(")</span>", "</span>") or "—"}</td></tr>' for x in f['episodes'])
    ep = f'<table class="ms-tab"><thead><tr><th scope="col">Pays</th><th scope="col">Quand</th><th scope="col">Mesure</th><th scope="col">Sources</th></tr></thead><tbody>{ep}</tbody></table>'
    A = lambda c: appui(f['slug'], c)
    seules = [c for c in f['consequences'] if A(c) == 'U']
    if any(c[3] == 'forte' for c in seules):
        raise SystemExit(f'{f["slug"]} : « Preuve forte » sur une seule étude')
    def tables(v, lab, rows):
        if not rows: return ''
        tr = ''.join(f'<tr><th scope="row">{E(c[0])}</th><td data-l="Effet"><span class="ms-b {v}">{E(c[1])}</span></td><td data-l="Ce que montrent les études">{E(c[2])}</td>'
                     f'<td data-l="Solidité"><span class="ms-pv">{PREUVE[c[3].strip()]}{"<br>" + APPUI[A(c)] if A(c) else ""}</span></td>'
                     f'<td data-l="Sources">{" ; ".join((f"<a href=\"{f['textes'][int(r[2:])][1]}\" rel=\"noopener\">{E(f['textes'][int(r[2:])][0].split(', ')[0])}</a>" if r.startswith('t:') else f"<a href=\"#e-{r}\">{E(f.get('court', {}).get(r, R[r][1]))}</a>") for r in c[4]) or "—"}</td></tr>' for c in rows)
        return (f'<h3>{lab}</h3><table class="ms-tab"><thead><tr><th scope="col">Domaine</th><th scope="col">Effet</th><th scope="col">Ce que montrent les études</th>'
                 f'<th scope="col">Solidité</th><th scope="col">Sources</th></tr></thead><tbody>{tr}</tbody></table>')
    ok = [c for c in f['consequences'] if A(c) != 'U']
    cons = ''.join(tables(v, lab, [c for c in ok if c[5] == v]) for v, lab in GROUPES)
    if not any(A(c) for c in ok):
        cons = '<p><b>Aucun résultat n’est encore confirmé par plusieurs études.</b></p>' + cons
    if seules:
        cons += (f'<details class="ms-seul"><summary>Une seule étude, à confirmer <span>{len(seules)} résultat{"s" if len(seules) > 1 else ""}</span></summary>'
                 '<p>Chacun de ces résultats vient d’une seule étude. Elle peut être sérieuse, mais personne ne l’a encore confirmée parmi les sources lues ici : n’en tirez pas de conclusion générale.</p>'
                 + ''.join(tables(v, lab, [c for c in seules if c[5] == v]) for v, lab in GROUPES) + '</details>')
    nb = {k: sum(A(c) == k for c in f['consequences']) for k in APPUI}
    forts, off, un = nb['M'] + nb['S'], nb['O'], nb['U']
    pl = lambda n, a, b: f'{n} {a if n < 2 else b}'
    base = ('<p class="ms-src">Sur quoi repose cette fiche : ' + pl(forts, 'résultat appuyé', 'résultats appuyés') + ' par plusieurs sources ou une synthèse, '
            + pl(off, 'constat officiel', 'constats officiels') + ', ' + pl(un, 'résultat', 'résultats') + ' d’une seule étude.'
            + (' Si le bilan cite l’un de ces derniers, il vaut seulement pour le pays et la période étudiés.' if un else '') + '</p>')
    et = ''.join(f'<tr id="e-{e[0]}"><td data-l="Étude"><a href="{e[6]}" rel="noopener">{E(e[2])}</a></td><td data-l="Pays">{E(e[1])}</td><td data-l="Méthode">{E(e[3])}</td>'
                 f'<td data-l="Résultat">{E(e[4])}</td><td data-l="Solidité"><span class="ms-pv">{PREUVE[e[5]]}</span></td></tr>' for e in f['etudes'])
    et = f'<table class="ms-tab"><thead><tr><th scope="col">Étude</th><th scope="col">Pays</th><th scope="col">Méthode</th><th scope="col">Résultat</th><th scope="col">Solidité</th></tr></thead><tbody>{et}</tbody></table>'
    liens = ' · '.join(f'<a href="{u}">{E(t)}</a>' for t, u in f.get('liens', []))
    body = opening(f'Ce que donnent les mesures · {E(f["famille"])}', E(f['question']), E(f['titre']) + ' :', 'ce que les études ont mesuré',
                   E(f['mesure']) + f' <br><small>{E(f["statut"])} le {E(f["verifie"])} · {len(f["etudes"])} sources, {len(f["episodes"])} pays.</small>')
    body += sec('Le bilan', f'<p class="ms-bilan">{E(f["bilan"])}</p>' + base, sid='bilan')
    body += sec('Les conséquences, positives et négatives', '<p>Chaque ligne indique un domaine, le sens de l’effet mesuré, la solidité de la preuve et les sources qui le montrent.</p>' + cons, True, 'consequences')
    tx = ''.join(f'<li><a href="{u}" rel="noopener">{E(t)}</a></li>' for t, u in f.get('textes', []))
    if tx:
        ep += f'<h3>Textes officiels</h3><ul>{tx}</ul>'
    body += sec('Où et quand', ep, sid='episodes')
    body += sec('Contexte', paras(f, 'contexte'), True)
    body += sec('Ce qu’on en attendait', '<p>Les arguments du débat, tels que la recherche les formule, avant de les confronter aux résultats.</p>' + f'<div class="ms-two"><div><h3>Arguments en faveur</h3>{paras(f, "pour")}</div><div><h3>Arguments contre</h3>{paras(f, "contre")}</div></div>')
    if 'nuances' in f:
        body += sec('Ce qui fait varier l’effet', paras(f, 'nuances'), True, 'nuances')
    body += sec('Qui y gagne, qui y perd', f'<div class="ms-two"><div><h3>Gagnants mesurés</h3>{paras(f, "gagnants")}</div><div><h3>Perdants mesurés</h3>{paras(f, "perdants")}</div></div>', 'nuances' not in f)
    body += sec('Ce que l’on ne sait pas', '<p class="ms-src">Ces constats portent sur les sources officielles et académiques lues pour cette fiche, à la date de vérification.</p>' + paras(f, 'inconnu'), 'nuances' in f)
    body += sec('Les études', et, True, 'etudes')
    body += sec('Pour aller plus loin', f'<p class="ms-back">{liens}</p><p class="ms-back"><a href="mesures.html">← Toutes les mesures évaluées</a> · <a href="mesures.html#preuve">Comment la preuve est jugée</a></p>')
    return body

def build(read, nav, a11y):
    d = load()
    da = HERE.parent / 'dossiers' / 'da'
    css = (da / 'da.css').read_text(encoding='utf-8') + CSS
    js = a11y + '\n' + (da / 'da.js').read_text(encoding='utf-8')
    pages = {'mesures.html': ('<main id="top">' + index(d) + '</main>', 'Ce que donnent les mesures · Au plus Juste',
                              'Salaire minimum, allocations de chômage, impôts, loyers : ce que les études ont mesuré après les grandes mesures prises en Europe depuis 2000, effets positifs et négatifs.')}
    for s, f in d['fiches'].items():
        pages[f'mesure-{s}.html'] = ('<main id="top">' + fiche(d, f) + '</main>', f'{f["titre"]} : ce que disent les études · Au plus Juste',
                                     SEO.desc_mesure(f['question']))
    return pages, css, js
