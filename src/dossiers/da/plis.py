"""Dossier replié (essai du 26/12/2026) : chaque rubrique se replie sous son propre titre, avec sa première phrase.
Rien n’est retiré : tout le texte reste dans la page, et les liens internes ouvrent la bonne partie."""
import re

ACTIFS = {'finances', 'pensions', 'immigration', 'justice', 'sante', 'education', 'inegalites', 'climat', 'logement', 'fiscalite', 'emploi'}


def _net(t):
    t = re.sub(r'[ \t\r\n]+', ' ', re.sub(r'<[^>]+>', '', t)).strip()
    # espaces insécables : « 48 % », « 39 065 », « guerres : » ne se coupent pas en fin de ligne
    t = re.sub(r'(?<=\d) (?=\d{3}(?!\d))|(?<=\d) (?=[%€])|(?<=[^ ]) (?=[;:!?»])|(?<=«) ', '\u00a0', t)
    return t


# Phrases visibles quand la première, seule, prêterait à confusion : numéros des phrases de l’introduction (relues une à une)
COMMUN = {'tDw': (0, 1), 'tDc': (0, -1)}   # leviers : toujours rappeler que le site ne recommande rien
CHOIX = {
    'finances': {'tD': (0, 1), 'tN': (2, 3)},
    'emploi': {'tEc': (0, 1), 'tD': (0, 1), 'tRv': (0, 1)},
    'pensions': {'tN': (1, 2)},
    'immigration': {'tN': (0, 1), 'tSt': (1,)},
    'justice': {'tN': (0, 1), 'tJe': (0, 1)},
    'sante': {'tN': (0, 1), 'tMo': (1, 2)},
    'education': {'tN': (0, 1), 'tRg': (0, 1)},
    'inegalites': {'tN': (0, 1)},
    'climat': {'tN': (0, 1), 'tFp': (0, 1, 2)},
    'logement': {'tN': (0, 1), 'tSo': (0, 1)},
    'fiscalite': {'tN': (0, 1), 'tAs': (1, 2)},
}


def _phrase(sec, nom):
    k = re.search(r'aria-labelledby="([^"]+)"', sec).group(1)
    if 'class="lim"' in sec:   # liste de pièges : on en annonce deux
        h = [_net(x) for x in re.findall(r'<h3[^>]*>(.*?)</h3>', sec, re.S)][:2]
        return 'Par exemple : ' + ' ; '.join(x[0].lower() + x[1:] for x in h) + '.'
    if k == 'tId':
        return 'Ce que les chiffres ne tranchent pas, les auteurs l’interprètent.'
    m = re.search(r'<p class="(?:lede|dw-i)[^"]*"[^>]*>(.*?)</p>', sec, re.S) or re.search(r'<p(?: [^>]*)?>(.*?)</p>', sec, re.S)
    ph = re.split(r'(?<=[.!?])\s+(?=[A-ZÀÉÈÊÎÔ«])', _net(m.group(1)) if m else '')
    if ph[0].startswith('Un film n’est pas'):
        return ' '.join(ph[:2])
    return ' '.join(ph[n] for n in CHOIX.get(nom, {}).get(k, COMMUN.get(k, (0,))))


def reglages(nom, main):
    """Nom du dossier et sujet de chaque fiche (titres des cartes d’origine), ou False si le dossier n’est pas replié."""
    return (nom, dict(re.findall(r'<a href="#(f-[^"]+)"><span class="n">\d+</span><h3>(.*?)</h3>', main))) if nom in ACTIFS else False


def pli(sec, nom, sujets={}):
    h = re.search(r'<h2\b[^>]*>(.*?)</h2>', sec, re.S)
    titre = _net(h.group(1))
    i = re.search(r'<section[^>]*\sid="([^"]+)"', sec[:400])
    s = sujets.get(i.group(1)) if i else None   # « Le déficit », « Où va l’argent »… : un chiffre seul ne dit pas de quoi il parle
    s = f'<span class="ps">{s}</span>' if s else ''
    return (f'<details class="da-more pli"><summary><span class="wrap">{s}<b>{titre}</b><span class="pp">{_phrase(sec, nom)}</span></span></summary>\n{sec}\n</details>')


def _fin_wrap(sec):
    return sec.rindex('</div>', 0, sec.rindex('</section>'))


def sous_partie(body, sid):
    """Replie la fin d’une fiche visible, à partir de son intertitre."""
    i = body.index(f'id="{sid}"'); i = body.rindex('<section', 0, i); j = body.index('</section>', i) + 10
    sec = body[i:j]
    h = re.search(r'<h3 class="sub"[^>]*>(.*?)</h3>', sec, re.S)
    if not h:
        return body
    k = _fin_wrap(sec)
    sec = (sec[:h.start()] + f'<details class="pli-in"><summary>{h.group(1)}</summary>' + sec[h.end():k] + '</details>' + sec[k:])
    return body[:i] + sec + body[j:]


def sources(body):
    i = body.index('id="sources"'); j = body.index('</section>', i)
    sec = body[i:j]
    b0 = sec.index('<div class="biblio">')
    d, e = 0, None
    for t in re.finditer(r'<(/?)div\b[^>]*>', sec[b0:]):
        d += -1 if t.group(1) else 1
        if d == 0:
            e = b0 + t.end(); break
    n = len(re.findall(r'<li\b', sec[b0:e]))
    sec = sec[:b0] + f'<details class="pli-in"><summary>Les {n} références citées dans ce dossier</summary>' + sec[b0:e] + '</details>' + sec[e:]
    sec = re.sub(r'<p class="maj">\s*Journal des corrections · (.*?)</p>', r'<details class="pli-in"><summary>Journal des corrections</summary><p class="maj">\1</p></details>', sec, count=1, flags=re.S)
    assert 'Journal des corrections</summary>' in sec
    return body[:i] + sec + body[j:]


def finir(body):
    for sid in ('f-dette', 'histoire'):
        if f'id="{sid}"' in body:
            body = sous_partie(body, sid)
    body = sources(body)
    i = body.index('id="tS"'); i = body.index('</ol>', i) + 5
    return body[:i] + '<button type="button" class="tout" id="tout" aria-pressed="false">Tout déplier</button>' + body[i:]
