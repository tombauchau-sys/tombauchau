"""Direction artistique v1 : réorganise un dossier en cinq chapitres ouverts par des « plateaux ».
Les sections d’origine sont reprises telles quelles ; seuls l’en-tête et le sommaire sont remplacés."""
import re
from pathlib import Path
HERE = Path(__file__).parent
import plis as PL

# Ordre des chapitres : clé = aria-labelledby (ou aria-label) des sections d’origine
PLANS = {
    'emploi': {
        'avant': ['q0', 't2min', 'Deux rubriques'],
        'ch1': ['tE', 'tEc', 'tEu'],
        'ch2': ['tH', 'tDw', 'tQl'],
        'ch3': ['tI', 'tD', 'tRv'],
        'ch4': ['tC', 'tM', 'tSee'],
        'ch5': ['tR', 'tDc', 'tId', 'tQ', 'tCk', 'tK', 'tB'],
        'retires': ['t1', 'tS'],
        'liens5': {'Ce que disent les études': 'idees-emploi.html', 'Qui décide quoi': '#decision'},
    },
}

def css():
    return (HERE / 'da.css').read_text(encoding='utf-8')

def js():
    return (HERE / 'da.js').read_text(encoding='utf-8')

def _sections(main):
    out, depth, start = [], 0, None
    for t in re.finditer(r'<(/?)section\b[^>]*>', main):
        if not t.group(1):
            if depth == 0:
                start = t.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                out.append((start, t.end()))
    return out

def _key(s):
    m = re.search(r'aria-labelledby="([^"]+)"', s[:300]) or re.search(r'aria-label="([^"]+)"', s[:300])
    return m.group(1)

def apply(body, name):
    if name not in PLANS:
        return apply_generic(body, name)
    plan = PLANS[name]
    blocks = (HERE / f'{name}.html').read_text(encoding='utf-8')
    m0 = body.index('<main id="top">'); m1 = body.index('</main>')
    main = body[m0:m1]
    spans = _sections(main)
    S = {_key(main[a:b]): main[a:b] for a, b in spans}
    pre, post = main[:spans[0][0]], main[spans[-1][1]:]
    keys = [k for part in ('avant', 'ch1', 'ch2', 'ch3', 'ch4', 'ch5') for k in plan[part]]
    oubli = [k for k in S if k not in keys and k not in plan['retires']]
    assert not oubli, f'sections non placées dans {name} : {oubli}'
    def cut(start_tag):
        i = blocks.index(start_tag); j = blocks.index('</section>', i) + 10
        return blocks[i:j]
    def chap(k):
        b = cut(f'<section class="da-ch" id="{k}"')
        b = re.sub(r'\s*<div class="da-read">.*?</div>\s*(?=</section>)', '\n', b, flags=re.S)
        return b.replace('<h2 id=', '<h2 class="da-h" id=')
    c5 = chap('ch5')
    for label, href in plan['liens5'].items():
        c5 = c5.replace(f'href="#"><b>{label}', f'href="{href}"><b>{label}')
    ouv = cut('<section class="da-open"')
    i = blocks.index('<nav class="da-rail"'); rail = blocks[i:blocks.index('</nav>', i) + 6]
    # le badge de vérification de l’en-tête d’origine (date, registre, corrections) est gardé dans l’ouverture
    vb = re.search(r'<p class="maj verif-badge">.*?</p>', S.get('t1', ''), re.S)
    if vb:
        ouv = ouv[:ouv.rindex('</section>')] + '  ' + vb.group(0).replace('class="maj verif-badge"', 'class="maj verif-badge da-vb"') + '\n</section>'
    parts = [_anchors(ouv)] + [S[k] for k in plan['avant']]
    pl = PL.reglages(name, main)
    for k in ('ch1', 'ch2', 'ch3', 'ch4', 'ch5'):
        parts.append(c5 if k == 'ch5' else chap(k))
        parts += _fold([S[k2] for k2 in plan[k]], pl)
    out = '\n'.join(parts)
    if pl:
        out = PL.finir(out)
        rail = rail.replace('class="da-rail"', 'class="da-rail da-plis"', 1)
    return body[:m0] + pre + rail + '\n' + out + post + body[m1:]


# ---------- plan générique pour les autres dossiers ----------
import html as _h


# ---------- lecture en deux couches : une rubrique ouverte par chapitre, le reste repliable ----------
def _stitle(s):
    k = _key(s)
    m = re.search(r'id="' + re.escape(k) + r'"[^>]*>(.*?)</h[1-6]>', s, re.S)
    t = _txt(m.group(1)) if m else k
    t = re.sub(r'^Histoire\s*·\s*', 'Histoire : ', t)
    return t[0].upper() + t[1:] if t else t

TOUJOURS = ('tK', 'tB')  # citer le dossier, d’où viennent les chiffres : jamais repliés

def _fold(secs, plis=False, keep=1):
    secs = [x for x in secs if x]
    fin = [x for x in secs if _key(x) in TOUJOURS]
    secs = [x for x in secs if _key(x) not in TOUJOURS]
    if fin:
        return _fold(secs, plis, keep) + fin
    if len(secs) <= keep:
        return secs
    rest = secs[keep:]
    if plis:
        return secs[:keep] + [PL.pli(s, *plis) for s in rest]
    titres = [_stitle(x) for x in rest]
    n = len(rest)
    lab = f'Approfondir : {n} rubrique{"s" if n > 1 else ""} de plus'
    li = ''.join(f'<li>{_h.escape(t)}</li>' for t in titres)
    return secs[:keep] + [f'<details class="da-more"><summary><span class="wrap"><b>{lab}</b><ul>{li}</ul></span></summary>\n' + '\n'.join(rest) + '\n</details>']

def _anchors(ouv):
    """Garde les ancres d’origine (#dossier, #tS, #approfondir), utilisées par de nombreux liens internes."""
    ouv = ouv.replace('<section class="da-open"', '<section class="da-open" id="dossier"', 1)
    ouv = re.sub(r'<ol class="da-toc"( aria-label="[^"]*")?>', lambda m: '<ol class="da-toc" id="tS" tabindex="-1"' + (m.group(1) or ' aria-label="Chapitres du dossier"') + '>', ouv, count=1)
    ouv = ouv.replace('aria-labelledby="da-h1"', 'aria-labelledby="t1"').replace('<h1 id="da-h1">', '<h1 id="t1">')
    return ouv.replace('</ol>', '</ol><div id="approfondir" aria-hidden="true"></div>', 1)

DEBATS = ['tDb', 'tR', 'tDc', 'tId', 'tQ', 'tCk', 'tVo', 'tK', 'tB']
TITRES = {1: 'Le constat', 2: 'Dans le détail', 3: 'Dans le temps et en Europe', 4: 'Bien lire les chiffres', 5: 'Les débats'}
TEINTES = {1: 'orange', 2: 'paper', 3: 'ink', 4: 'lilac', 5: 'paper'}

def _txt(x):
    return _h.unescape(re.sub(r'<[^>]+>', '', x)).strip()

def _plateau(n, fact, extra=''):
    t = TEINTES[n]
    h = f'<section class="da-ch" id="ch{n}" aria-labelledby="dt{n}"><div class="da-plateau da-{t}"><p class="da-chn">0{n}</p><h2 class="da-h" id="dt{n}">{TITRES[n]}</h2>'
    if fact:
        num, cap, src = fact
        long_ = len(_txt(num)) > 7
        h += (f'<p class="da-fig{" da-figl" if long_ else ""}"><span class="sr">{_txt(num)}</span><span aria-hidden="true">{num}</span></p>'
              f'<p class="da-fig-cap">{cap}.</p><p class="da-note da-n-src">✓ {src}</p>')
    return h + extra + '</div></section>'

def _titre(hero):
    m = re.search(r'id="t1"[^>]*aria-label="([^"]+)"', hero)
    return m.group(1) if m else _txt(re.search(r'id="t1"[^>]*>(.*?)</h[12]>', hero, re.S).group(1))

def apply_generic(body, name):
    m0 = body.index('<main id="top">'); m1 = body.index('</main>')
    main = body[m0:m1]
    spans = _sections(main)
    secs = [main[a:b] for a, b in spans]
    pre, post = main[:spans[0][0]], main[spans[-1][1]:]
    def sid(s):
        m = re.search(r'<section[^>]*\sid="([^"]+)"', s[:400]); return m.group(1) if m else ''
    hero = next(s for s in secs if _key(s) == 't1')
    facts = re.findall(r'<div><b>(.*?)</b><span>(.*?)</span><span class="src">(.*?)</span></div>', hero, re.S)
    facts = [(a, re.sub(r'\.$', '', b.strip()), c) for a, b, c in facts]
    vb = re.search(r'<p class="maj verif-badge">.*?</p>', hero, re.S)
    q = re.search(r'<h2 id="t2min">(.*?)</h2>', main, re.S)
    question = _txt(q.group(1)) if q else ''
    dated = re.search(r'Dossier vérifié le ([^<]+?)</b>', hero)
    avant, fiches, temps, lire, debats = [], [], [], [], {}
    for s in secs:
        k, i = _key(s), sid(s)
        if k in ('t1', 'tS'):
            continue
        if k in ('tIm', 'q0', 't2min', 'Deux rubriques', 'tP'):
            avant.append(s)
        elif i.startswith('f-') and i != 'f-europe':
            fiches.append(s)
        elif k in ('tH', 'tDw') or i in ('f-europe', 'europe'):
            temps.append(s)
        elif k in DEBATS:
            debats[k] = debats.get(k, '') + s
        else:
            lire.append(s)
    pl = PL.reglages(name, main)
    half = (len(fiches) + 1) // 2
    f = lambda j: facts[j] if len(facts) > j else None
    num1 = _txt(facts[0][0]) if facts else ''
    claim = (f'<p class="da-claim"><span class="da-mk">{facts[0][0]}<svg class="da-circle" viewBox="0 0 220 90" preserveAspectRatio="none" aria-hidden="true">'
             '<path pathLength="1" d="M30 18 C 80 2, 170 4, 205 30 C 226 52, 190 82, 110 84 C 40 86, 6 66, 12 42 C 16 26, 46 12, 96 9"/></svg></span> '
             f'{facts[0][1]}.</p>') if facts else ''
    toc = ''.join(f'<li><a href="#ch{n}"><span>0{n}</span>{TITRES[n]}</a></li>' for n in range(1, 6))
    ouv = ('<section class="da-open" aria-labelledby="da-h1"><p class="da-dossier">Dossier ' + _titre(hero) + '</p>'
           f'<h1 id="da-h1">{question}</h1>' + claim +
           (f'<p class="da-note da-n-open" aria-hidden="true">vérifié le {dated.group(1)}</p>' if dated else '') +
           f'<ol class="da-toc">{toc}</ol>' +
           (vb.group(0).replace('class="maj verif-badge"', 'class="maj verif-badge da-vb"') if vb else '') + '</section>')
    rail = '<nav class="da-rail" aria-label="Chapitres du dossier"><ol>' + ''.join(
        f'<li><a href="#ch{n}" data-c="ch{n}"><span>0{n}</span><em>{TITRES[n]}</em></a></li>' for n in range(1, 6)) + '</ol></nav>'
    say4 = '<p class="da-say">Comment ces chiffres sont calculés, et les pièges à éviter avant de les citer.</p>'
    doors = (f'<p class="da-say">Ce que la recherche établit, ce qui reste discuté, et qui décide. Chaque position est présentée avec ses sources.</p>'
             f'<div class="da-doors"><a href="idees-{name}.html"><b>Ce que disent les études</b><span>Idées, théories et résultats de recherche, avec leurs limites</span></a>'
             '<a href="#decision"><b>Qui décide quoi</b><span>Les leviers discutés, et les pouvoirs qui en ont la charge</span></a></div>')
    parts = [_anchors(ouv)] + avant
    parts += [_plateau(1, f(0))] + _fold(fiches[:half], pl)
    parts += [_plateau(2, f(1))] + _fold(fiches[half:], pl)
    parts += [_plateau(3, f(2))] + _fold(temps, pl)
    parts += [_plateau(4, f(3), say4)] + _fold(lire, pl)
    parts += [_plateau(5, None, doors)] + _fold([debats[k] for k in DEBATS if k in debats], pl)
    used = sum(map(len, parts[1:]))
    out = '\n'.join(parts)
    if pl:
        out = PL.finir(out)
        rail = rail.replace('class="da-rail"', 'class="da-rail da-plis"', 1)
    return body[:m0] + pre + rail + '\n' + out + post + body[m1:]
