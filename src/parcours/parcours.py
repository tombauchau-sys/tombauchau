"""Parcours du visiteur : questions d’entrée, preuve, portes et pages Méthode, À propos, Penseurs (26/12/2026).
Tous les chiffres viennent des dossiers : rien n’est saisi ici à la main, sauf l’exemple repris mot pour mot de la page Méthode."""
import re

# tracé irrégulier du crayon rouge
ROND = '<svg class="rond" viewBox="0 0 200 80" preserveAspectRatio="none" aria-hidden="true"><path d="M118 6C62 1 12 14 7 39c-4 24 44 36 98 35 52-1 91-14 89-38C192 14 148 5 84 9"/></svg>'
ORDRE = ['emploi', 'finances', 'pensions', 'immigration', 'justice', 'sante', 'education', 'inegalites', 'climat', 'logement', 'fiscalite']
COUL = dict(zip(ORDRE, ['job', 'fin', 'eco', 'pop', 'ineq', 'cli', 'job', 'ineq', 'cli', 'pop', 'fin']))


def premier_chiffre(facts):
    """Le premier chiffre de chaque dossier, sans choix : même règle pour tous."""
    d = re.search(r'<div>\s*<b[^>]*>(.*?)</b>(.*?)</div>', facts, re.S)
    if not d:
        raise SystemExit('Premier chiffre du dossier introuvable')
    sp = re.findall(r'<span(?: class="src")?>(.*?)</span>', d.group(2), re.S)
    if len(sp) != 2:
        raise SystemExit('Libellé ou source du premier chiffre introuvable')
    lab, src = sp
    net = lambda t: re.sub(r'\s+', ' ', re.sub(r'<(?!/?sup)[^>]+>', ' ', t)).strip()
    return net(d.group(1)), net(lab), net(src)



def questions(meta):
    li = ''
    for n in ORDRE:
        m, N = meta(n), n.upper()
        v, lab, src = premier_chiffre(m['facts'])
        li += (f'<li id="d-{"pauvrete" if n == "inegalites" else n}" style="--cc:var(--c-{COUL[n]})"><a class="qc" href="__THEME_{N}__"><span class="qt">{m["title"]}</span>'
               f'<h3>{m["q"]}</h3><span class="qv"><b>{v}{ROND}</b><span>{lab}<small>{src}</small></span></span></a>'
               f'<p class="ql"><a href="__{N}__">Graphiques</a><a href="__IDEES_{N}__">Penseurs</a></p></li>')
    li += ('<li class="qautre"><button type="button" class="qc" data-search><span class="qt">Une autre question</span><h3>Cherchez un mot, une mesure, un auteur.</h3>'
           '<span class="qgo">Ouvrir la recherche</span></button></li>')
    return ('<section class="quest" id="dossiers" aria-labelledby="quH"><div class="in"><h2 id="quH">Quelle question vous posez-vous ?</h2>'
            '<p class="qi">Onze dossiers. Chacun s’ouvre sur l’essentiel en deux minutes, puis va jusqu’aux études et aux sources.</p>'
            f'{cherche()}<ul class="ql11">{li}</ul></div></section>\n')


# Pages les plus affichées par Google (Search Console, 14/10 → 28/12/2026) : accès direct depuis l’accueil. À revoir à chaque export.
CHERCHE = [('allocations-chomage.html#calcul', 'Calculer son allocation de chômage'), ('__GOUV__#liste', 'Liste des gouvernements belges depuis 1999'),
           ('__FICHE__#fiche', 'Taux de chômage en Belgique'), ('__THEME_IMMIGRATION__', 'Immigration en Belgique')]


def cherche():
    return ('<nav class="souvent" aria-labelledby="soH"><h3 id="soH">Souvent cherché</h3><ul>'
            + ''.join(f'<li><a href="{u}">{t}<span aria-hidden="true"> →</span></a></li>' for u, t in CHERCHE) + '</ul></nav>')


PREUVE = f'''<section class="preuve" aria-labelledby="prH"><div class="in">
  <div class="pg"><h2 id="prH">Un chiffre, et tout ce qu’il faut pour le vérifier.</h2>
    <p class="pv"><b>11,4 %{ROND}</b></p></div>
  <dl>
    <div><dt>Ce qu’il compte</dt><dd>Le taux de risque de pauvreté en Belgique, en 2024.</dd></div>
    <div><dt>Sa marge d’erreur</dt><dd>C’est une enquête : la valeur se situe, avec 95 % de confiance, entre 10,4 et 12,4 %.</dd></div>
    <div><dt>Ce qu’il ne permet pas de dire</dt><dd>Un écart de quelques dixièmes de point d’une année à l’autre n’est pas forcément réel.</dd></div>
    <div><dt>Sa source</dt><dd>Bureau fédéral du Plan, <a href="https://www.indicators.be/fr/i/G10_POV/Risque_de_pauvret%C3%A9_(i52)" target="_blank" rel="noopener">indicators.be</a>, d’après Statbel.</dd></div>
  </dl>
  <p class="pl"><a href="__REGISTRE__"><b>__NREG__</b> lignes au registre de vérification</a><a href="__NOUVEAUTES__">Les corrections, datées et publiques</a><a href="methode.html">La méthode complète</a></p>
</div></section>
'''


def portes(ngouv, nmes):
    return f'''<section class="portes" aria-labelledby="poH"><div class="in"><h2 id="poH">Du chiffre à la politique</h2><ul>
  <li style="--cc:var(--c-pop)"><a href="__GOUV__"><h3>Qui a gouverné, et pour quoi faire ?</h3><p>{ngouv} gouvernements fédéraux depuis 1999 : leurs partis, leurs promesses lues à la Chambre et ce qui a été adopté.</p><span>Voir les gouvernements</span></a></li>
  <li style="--cc:var(--c-eco)"><a href="__MESURES__"><h3>Qu’ont donné les mesures prises en Europe ?</h3><p>{nmes} mesures, défendues à gauche comme à droite, à l’épreuve des études.</p><span>Voir les mesures</span></a></li>
  <li style="--cc:var(--land)"><a href="penseurs.html"><h3>Qu’en disent les grands auteurs ?</h3><p>D’Aristote à Claudia Goldin : leurs idées, confrontées aux données et à leurs critiques.</p><span>Voir les penseurs</span></a></li>
</ul></div></section>
'''


APROPOS = '''<section class="signe" id="apropos" aria-labelledby="siH"><div class="in"><h2 id="siH">Un chiffre n’est pas une explication.</h2>
<p>Au plus Juste est un projet citoyen, personnel et bénévole, sans financement, sans publicité et sans parti.</p>
<p class="pl"><a href="a-propos.html">Qui fait ce site, et pourquoi</a><a href="methode.html" id="methode">D’où viennent les chiffres</a></p></div></section>
'''


def sommaire(sec):
    """Ajoute à une page longue la liste de ses parties."""
    out = []
    def f(m):
        i = len(out) + 1
        out.append(m.group(2))
        return f'<div class="mtb" id="p{i}">{m.group(1)}<h3>{m.group(2)}</h3>'
    sec = re.sub(r'<div class="mtb"[^>]*>(<span class="n">\d+</span>)<h3>(.*?)</h3>', f, sec)
    nav = '<nav class="dans" aria-label="Dans cette page"><ul>' + ''.join(f'<li><a href="#p{i}">{t}</a></li>' for i, t in enumerate(out, 1)) + '</ul></nav>'
    return sec.replace('<div class="mtg">', nav + '<div class="mtg">', 1)


def page(sec):
    sec = re.sub(r' data-r(?=[ >])', '', sec)
    sec = re.sub(r'<h2 (id="[^"]+")(.*?)</h2>', r'<h1 class="h1p" \1\2</h1>', sec, count=1, flags=re.S)
    for a, b in (('#methode', 'methode.html'), ('#apropos', 'a-propos.html'), ('#idees', 'penseurs.html'), ('#dossiers', '__HOME__#dossiers'), ('#atlas', '__HOME__#atlas')):
        sec = sec.replace(f'href="{a}"', f'href="{b}"')
    return ('<main id="top">\n' + sec + '\n</main>\n<footer><div class="meta"><span>Au plus Juste · <a href="a-propos.html">À propos</a> · <a href="methode.html">Méthode</a> · <a href="__LEXIQUE__">Lexique</a> · '
            '<a href="mailto:contact@auplusjuste.be?subject=Au%20plus%20Juste">contact@auplusjuste.be</a></span><span><a href="__HOME__">Retour à l’accueil</a></span></div></footer>\n')


def suite(kind, n, titre, q):
    """Bas de page : toujours une étape suivante."""
    s = ORDRE[(ORDRE.index(n) + 1) % len(ORDRE)]
    N = n.upper()
    ici = {'theme': ('Aller plus loin', 'Tous les graphiques et les données', f'__{N}__'),
           'dossier': ('Sur le même sujet', 'Ce qu’en disent les penseurs', f'__IDEES_{N}__'),
           'idees': ('Sur le même sujet', 'Les graphiques et les données', f'__{N}__')}[kind]
    return (f'<nav class="suite" aria-label="Continuer la lecture"><a href="{ici[2]}"><small>{ici[0]}</small>{ici[1]}</a>'
            f'<a href="__THEME_{s.upper()}__"><small>Question suivante · {titre(s)}</small>{q(s)}</a></nav>\n')
