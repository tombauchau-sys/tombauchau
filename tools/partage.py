#!/usr/bin/env python3
"""Images affichées quand un lien du site est partagé (1200 × 630) : python3 tools/partage.py
Une question en grand, le premier chiffre du dossier cerclé de rouge, un aplat de couleur. Textes et chiffres lus dans le site."""
import re, sys, json, html, functools, threading, http.server
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(R), str(R / 'src' / 'parcours')]
import build as B, parcours as PV
from playwright.sync_api import sync_playwright

C = {'pop': '#9C98F0', 'eco': '#F2A07B', 'fin': '#7FB6A3', 'job': '#F09A3E', 'ineq': '#EFA3CB', 'cli': '#7E9CC4', 'land': '#FFF4E2'}
FAM = {}
LOGO = '<p class="lg">Au plus J<i>?</i>ste</p>'
CSS = '''*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;color:#1A1A1A;font-family:"Source Sans 3";padding:52px 64px 46px;display:flex;flex-direction:column}
h1{font:400 104px/.96 "EB Garamond";letter-spacing:-.015em;text-wrap:balance;max-width:1060px}h1.l{font-size:90px}h1.xl{font-size:74px}h1 u{text-decoration:none;white-space:nowrap}.t{font-size:32px;font-weight:600;margin-bottom:12px}
.n{margin-top:auto;display:flex;align-items:center;gap:44px}.n b{position:relative;font-size:104px;line-height:1;letter-spacing:-.03em;white-space:nowrap;padding:14px 26px;margin-left:8px}
.n b.s{font-size:78px}.n span{font-size:34px;line-height:1.18;max-width:600px}.n .m{font-size:38px;font-weight:600;max-width:none}
.rond{position:absolute;inset:-8px -14px;width:calc(100% + 28px);height:calc(100% + 16px);overflow:visible}.rond path{fill:none;stroke:#C22A18;stroke-width:6;stroke-linecap:round;vector-effect:non-scaling-stroke}
.f{margin-top:30px;display:flex;justify-content:space-between;align-items:baseline;font-size:28px}.lg{font-weight:700;font-size:46px;letter-spacing:-.04em}.lg i{font-style:normal;color:#C22A18}'''


def page(q, bas, fond, sujet=''):
    q = re.sub(r'\S+-\S+', lambda m: f'<u>{m.group(0)}</u>', q)   # « paient-ils » ne se coupe pas
    q = re.sub(r' (?=[:;?!])', '\u00a0', q)
    sujet = f'<p class="t">{sujet}</p>' if sujet else ''
    n = len(re.sub(r'<[^>]+>', '', q))
    k = '' if n < 48 else 'l' if n < 66 else 'xl'
    return (f'<!doctype html><html lang="fr"><meta charset="utf-8"><link rel="stylesheet" href="/fonts/fonts.css"><style>{CSS}body{{background:{fond}}}</style><body>'
            f'{sujet}<h1 class="{k}">{q}</h1><div class="n">{bas}</div><div class="f">{LOGO}<span>auplusjuste.be</span></div></body></html>')


items = []
for n in PV.ORDRE:
    m = B.dossier_meta(n)
    v, lab, _ = PV.premier_chiffre(m['facts'])
    items.append((n, page(m['q'], f'<b{" class=s" if len(v) > 8 else ""}>{v}{PV.ROND}</b><span>{lab}</span>', C[PV.COUL[n]], m['title'])))
teintes = ['land', 'pop', 'eco', 'fin', 'ineq', 'cli', 'job']
fam = {}
for f in sorted((R / 'src/mesures/fiches').glob('*.json')):
    x = json.loads(f.read_text(encoding='utf-8'))
    c = fam.setdefault(x['famille'], teintes[len(fam) % len(teintes)])
    items.append(('mesure-' + x['slug'], page(html.escape(x['question']), '<span class="m">Ce que les études ont mesuré en Europe</span>', C[c])))
items += [
    ('entendu', page('J’ai entendu que…', '<span class="m">Vrai, faux ou trop simple&nbsp;? Les phrases du débat belge, face aux chiffres</span>', C['land'])),
    ('mesures', page('Qu’ont donné les politiques prises en Europe ?', '<span class="m">Des mesures défendues à gauche comme à droite, à l’épreuve des études</span>', C['eco'])),
    ('gouvernements', page('Qui a gouverné la Belgique, et pour quoi faire ?', f'<b>13{PV.ROND}</b><span>gouvernements fédéraux depuis 1999 : promesses et mesures adoptées</span>', C['pop'])),
    ('allocations-chomage', page('Allocations de chômage : combien, et pendant combien de temps ?', '<span class="m">Montants et conditions de l’ONEM en 2026</span>', C['job'])),
    ('chomage', page('Que compte vraiment le taux de chômage ?', f'<b>{B.chiffres_cles()["unemp"]}{PV.ROND}</b><span>de chômage en Belgique en {B.chiffres_cles()["unemp_y"]}</span>', C['job'])),
]
if len(sys.argv) > 1:  # python3 tools/partage.py entendu : une seule image
    items = [i for i in items if i[0] in sys.argv[1:]]
if __name__ == '__main__':
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
    sv = http.server.ThreadingHTTPServer(('127.0.0.1', 8131), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(R)))
    threading.Thread(target=sv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome' if Path('/usr/bin/google-chrome').exists() else None, args=['--no-sandbox'])
        q = b.new_page(viewport={'width': 1200, 'height': 630})
        q.goto('http://127.0.0.1:8131/robots.txt')
        for s, h in items:
            q.set_content(h); q.evaluate('document.fonts.ready'); q.wait_for_timeout(120)
            trop = q.evaluate('document.documentElement.scrollHeight>631||document.documentElement.scrollWidth>1201||document.querySelector(".n").getBoundingClientRect().top<document.querySelector("h1").getBoundingClientRect().bottom+8')
            if trop: print('DÉBORDE', s)
            q.screenshot(path=str(R / 'og' / f'{s}.png'))
        if len(sys.argv) > 1:
            b.close(); sys.exit()
        # accueil : la vraie porte d’entrée du site
        q.goto('http://127.0.0.1:8131/index.html'); q.wait_for_timeout(2600)
        q.add_style_tag(content='nav.top,.a11y,.gate .go{display:none!important}p.gt{font-size:34px!important}.gate{height:630px!important;--gh:630px!important}')
        q.wait_for_timeout(500); q.screenshot(path=str(R / 'og' / 'accueil.png')); b.close()
