#!/usr/bin/env python3
"""Construit toutes les pages d’Au plus Juste à partir du dossier src/.

Usage :  python3 build.py            -> pages du site à la racine du dépôt
         python3 build.py --artifact -> en plus, versions « Claude » dans .artifacts/

Chaque page est un fichier HTML autonome (styles, scripts et données intégrés),
compatible avec GitHub Pages sans serveur ni étape de compilation côté navigateur.
"""
import sys, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'

# Liens entre pages : nom de fichier sur le site / adresse de la version Claude
PAGES = {
    '__HOME__': ('index.html', 'https://claude.ai/artifact/XD7ZMXB6givx7yH22LywYt'),
    '__FICHE__': ('fiche-chomage.html', 'https://claude.ai/artifact/4PRPo6faVQSWYZNDLjxKdQ'),
    '__EMPLOI__': ('dossier-emploi.html', 'https://claude.ai/artifact/KVLD3kPfqnRJtKUtfcErgf'),
    '__FINANCES__': ('dossier-finances.html', 'https://claude.ai/artifact/WPBbNAM2GqtYxFxyxtMktY'),
    '__PENSIONS__': ('dossier-pensions.html', 'https://claude.ai/artifact/26mrVdApdUWPhEHz9zX6Le'),
    '__IMMIGRATION__': ('dossier-immigration.html', 'https://claude.ai/artifact/Rj99NrRs1NEzhhCE5StkW5'),
    '__JUSTICE__': ('dossier-justice.html', 'https://claude.ai/artifact/U2C7bMKnkAZnTHoGy5gFi6'),
    '__SANTE__': ('dossier-sante.html', 'https://claude.ai/artifact/RXGCYzDcLLLoNu9e1ZCFFg'),
    '__EDUCATION__': ('dossier-education.html', 'https://claude.ai/artifact/UqvRTHWAxQ3fmxoujdHYU3'),
    '__INEGALITES__': ('dossier-inegalites.html', 'https://claude.ai/artifact/1YHWYRbbFUwdpQybjQe92u'),
    '__CLIMAT__': ('dossier-climat.html', 'https://claude.ai/artifact/XeD7pKwARAY12Gqj6xhVqH'),
    '__LOGEMENT__': ('dossier-logement.html', 'https://claude.ai/artifact/KnCCYmNraookxjwkZf9twj'),
    '__FISCALITE__': ('dossier-fiscalite.html', 'https://claude.ai/artifact/T7v9dVfbcm6AYfiy8GYtqu'),
    '__REGISTRE__': ('registre-verification.html', 'https://claude.ai/artifact/Dg6d1Tr6wmDe1SFiUjHjYC'),
    '__COMPARER__': ('comparer.html', 'https://claude.ai/artifact/P1ppwNCEvjgmHgZ9VkbXmD'),
    '__LEXIQUE__': ('lexique.html', 'https://claude.ai/artifact/LQDyy5p1qNjdLvMPncXWce'),
    '__NOUVEAUTES__': ('nouveautes.html', 'https://claude.ai/artifact/MKkMEQ9idW3eqNF3dmgM98'),
    '__BIBLIO__': ('bibliographie.html', 'https://claude.ai/artifact/QTMzZD1FWW3XYzuJknJnrQ'),
    '__GOUV__': ('gouvernements.html', 'gouvernements.html'),
    '__MESURES__': ('mesures.html', 'mesures.html'),
}
FONTS = '''<link rel="stylesheet" href="fonts/fonts.css">
'''
DOSSIERS = {
    'emploi': ('Emploi et inactivité · Au plus Juste', 'Emploi et inactivité en Belgique : taux d’emploi, chômage, invalidité, état de la recherche et lectures plurielles. Chiffres vérifiés et sourcés.'),
    'finances': ('Finances publiques · Au plus Juste', 'Dette, déficit, dépenses par fonction, intérêts et notes des agences : les finances publiques belges en chiffres vérifiés, avec l’état de la recherche et des lectures plurielles.'),
    'immigration': ('Immigration et asile · Au plus Juste', 'Immigration et asile en Belgique : personnes nées à l’étranger, étrangers, demandes d’asile, emploi des immigrés, histoire depuis 1930, état de la recherche et lectures plurielles. Chiffres vérifiés et sourcés.'),
    'justice': ('Justice et sécurité · Au plus Juste', 'Justice et sécurité en Belgique : criminalité enregistrée et chiffre noir, prisons surpeuplées, récidive, histoire pénale, état de la recherche et lectures plurielles. Chiffres vérifiés et sourcés.'),
    'sante': ('Santé · Au plus Juste', 'Santé en Belgique : espérance de vie et années en bonne santé, dépenses et accès aux soins, mortalité évitable, inégalités sociales, histoire de l’assurance maladie, état de la recherche et lectures plurielles. Chiffres vérifiés et sourcés.'),
    'education': ('Éducation · Au plus Juste', 'Éducation en Belgique : compétences des élèves (PISA), redoublement, décrochage, diplômes et emploi, histoire de l’école, état de la recherche et lectures plurielles. Chiffres vérifiés et sourcés.'),
    'inegalites': ('Inégalités et pauvreté · Au plus Juste', 'Inégalités et pauvreté en Belgique : risque de pauvreté, privations, redistribution, Gini, patrimoine, écarts entre Régions, histoire de l’aide sociale, état de la recherche et lectures plurielles. Chiffres vérifiés et sourcés.'),
    'climat': ('Climat et énergie · Au plus Juste', 'Climat et énergie en Belgique : émissions de gaz à effet de serre par secteur, renouvelables, nucléaire, dépendance énergétique, prix de l’électricité, précarité énergétique, histoire, état de la recherche et lectures plurielles. Chiffres vérifiés et sourcés.'),
    'logement': ('Logement · Au plus Juste', 'Le logement en Belgique : prix, rapport prix/revenu, propriétaires et locataires, surcharge des coûts, logement social, sans-abrisme, jeunes chez leurs parents, histoire, état de la recherche et lectures plurielles. Chiffres vérifiés et sourcés.'),
    'fiscalite': ('Fiscalité · Au plus Juste', 'La fiscalité en Belgique : niveau des prélèvements depuis 1965, composition (travail, consommation, patrimoine), qui paie selon le salaire, transferts entre Régions, état de la recherche et lectures plurielles. Chiffres vérifiés et sourcés.'),
    'pensions': ('Pensions et vieillissement · Au plus Juste', 'Pensions et vieillissement en Belgique : dépenses, niveau des pensions, pauvreté des aînés, âge de départ, histoire du système, état de la recherche et lectures plurielles. Chiffres vérifiés et sourcés.'),
}
IDEES_URLS = {n: 'https://claude.ai/artifact/' + a for n, a in {'climat': 'VSQ7zvw7aDJyKWqUKu5Aug', 'education': 'AMRJ2U7NegW5AzD95PKWiG', 'emploi': 'HwuyQSzV39s2PnFFe6bo1H', 'finances': '2jGiyiRwSYaouZwqYZd8Az', 'fiscalite': '597c859R7dZdzmAi3kqrX9', 'immigration': 'AZCpUCwhVPJytempQ4v3nR', 'inegalites': 'CGsfW5CV74JCsmDKD7h8ev', 'justice': 'WQKUUiNfLdN1Vti2fsUC15', 'logement': '3wKEV9mCrpNMCQxuJT56mh', 'pensions': '8hQCW6HC958PPTZ1zAhJkR', 'sante': 'GaSKgMSbkEetwMV6ywD1qh'}.items()}
for _n in DOSSIERS:
    PAGES['__IDEES_' + _n.upper() + '__'] = ('idees-' + _n + '.html', IDEES_URLS[_n])
# Descriptions courtes pour les moteurs de recherche (155 caractères au plus) ; DOSSIERS garde la version longue pour la recherche interne
SEO_SHORT = {
    'emploi': 'Emploi en Belgique : taux d’emploi, chômage, invalidité, écarts entre Régions et état de la recherche. Chiffres vérifiés et sourcés.',
    'finances': 'Dette, déficit, dépenses, intérêts et notes des agences : les finances publiques belges en chiffres vérifiés, avec l’état de la recherche.',
    'immigration': 'Immigration et asile en Belgique : population née à l’étranger, demandes d’asile, emploi des immigrés, recherche. Chiffres vérifiés.',
    'justice': 'Justice en Belgique : criminalité enregistrée et chiffre noir, prisons surpeuplées, récidive et état de la recherche. Chiffres vérifiés.',
    'sante': 'Santé en Belgique : espérance de vie, dépenses et accès aux soins, inégalités sociales de santé et état de la recherche. Chiffres vérifiés.',
    'education': 'Éducation en Belgique : PISA, redoublement, décrochage, diplômes et emploi, et état de la recherche. Chiffres vérifiés et sourcés.',
    'inegalites': 'Inégalités en Belgique : risque de pauvreté, privations, redistribution, Gini, patrimoine et état de la recherche. Chiffres vérifiés.',
    'climat': 'Climat et énergie en Belgique : émissions par secteur, renouvelables, nucléaire, prix de l’électricité et recherche. Chiffres vérifiés.',
    'logement': 'Logement en Belgique : prix et revenus, propriétaires et locataires, logement social, sans-abrisme et recherche. Chiffres vérifiés.',
    'fiscalite': 'Fiscalité en Belgique : niveau et composition des prélèvements, qui paie quoi, transferts entre Régions et recherche. Chiffres vérifiés.',
    'pensions': 'Pensions en Belgique : dépenses, niveau des pensions, pauvreté des aînés, âge de départ et état de la recherche. Chiffres vérifiés.',
}
THEME_TITLES = {n: DOSSIERS[n][0].split(' · ')[0] for n in DOSSIERS}
HUB_URLS = {n: 'https://claude.ai/artifact/' + a for n, a in {'emploi': 'VNQhb16z3PJKkhastiLkTL', 'finances': 'WERrP8K8zcPHJA9HHa1HS7', 'pensions': 'Tt4xvDmtwL6mWB4qwunokh', 'immigration': 'P5xZnCyebMc1v7rcjwZfWQ', 'justice': '3Y7zmKZS3kReFBsDh7dybZ', 'sante': '7zSJ8NbvpSLqGCUuuja9vb', 'education': 'AZQPZphPQEyFQ45cgyYuJB', 'inegalites': 'XyWruzJapNzkrPjcAU2zwo', 'climat': 'B9BSjMhjFQ9NvrrXHrvn14', 'logement': '4AGbVZybkP9p17c3CgbiqL', 'fiscalite': 'XFsQ6wygidDLy8hGMbtULj'}.items()}
ACTU_URLS = {n: 'https://claude.ai/artifact/' + a for n, a in {'emploi': 'T9VuaJEQpyzLMAY1dZ3aEM', 'finances': 'NLoHLoCZnqLna79VF8eYCf', 'pensions': 'ESXL8WueRipFRE2vaA82Vn', 'immigration': 'Den3ZZzqqdqgvu2dQLNCFe', 'justice': 'LUM1kAR6RMoLMjSFkiDtyS', 'sante': 'SbpGAzZ6um6m4EVFGibhQZ', 'education': 'SNT9rnxT7dyTvu6rHknVSt', 'inegalites': 'Ahu7viuwRNoYFjZM6Nf18N', 'climat': 'QP9dQU5Y5XP91uiax21xvJ', 'logement': '6iuxVhDZkieSLLtUrf3anq', 'fiscalite': 'GePjiuSEXNWyX2xTnoeRPi'}.items()}
for _n in DOSSIERS:
    PAGES['__THEME_' + _n.upper() + '__'] = ('theme-' + _n + '.html', HUB_URLS[_n])
NAV_TPL = '''<a class="skip" href="#top">Aller au contenu</a>
<button type="button" class="a11y" id="a11y" aria-pressed="false"><b aria-hidden="true">Désactivé</b>Mode accessibilité</button>
<nav class="top" aria-label="Navigation principale">
  <a href="__HOME__#atlas"><span class="lbl" data-t="Carte">Carte</span></a>
  <a href="__HOME__#classements"><span class="lbl" data-t="Classements">Classements</span></a>
  <a href="__HOME__" class="mark" aria-label="Au plus Juste, accueil"><span class="lg" aria-hidden="true"><span class="w1">Au plus </span>J<span class="q"><i class="qq">?</i><i class="uu">u</i></span><span class="w2">ste</span></span></a>
  <a href="__HOME__#questions"{Q}><span class="lbl" data-t="Questions">Questions</span></a>
  <a href="__HOME__#idees"{I}><span class="lbl" data-t="Idées">Idées</span></a>
  <a href="__HOME__#methode"><span class="lbl" data-t="Méthode">Méthode</span></a>
  <a href="__HOME__#apropos" class="lang"><span class="lbl" data-t="À propos">À propos</span></a>
</nav>
'''


def nav_html(active='', home=False):
    """Menu principal : quatre rubriques déroulantes autour du logo."""
    import html as H
    h = '' if home else '__HOME__'
    T = [(n, THEME_TITLES[n]) for n in DOSSIERS]
    groups = [
        ('donnees', 'Données', h + '#atlas', 'Explorer les chiffres des 27 pays', [('Carte des 27 pays', h + '#atlas', 'Un pays ou deux pays comparés'), ('Classements', h + '#classements', '46 indicateurs, critères expliqués'), ('Comparer les pays', '__COMPARER__', 'Plusieurs pays, plusieurs indicateurs'), ('Taux de chômage', '__FICHE__', 'Belgique, Régions et Union'), ('Allocations de chômage', 'allocations-chomage.html', 'Calcul, montants, conditions et durée')], False),
        ('dossiers', 'Dossiers', h + '#dossiers', 'Chaque dossier : données et penseurs', [('J’ai entendu que…', 'entendu.html', 'Vrai, faux ou trop simple ?')] + [(t, '__THEME_' + n.upper() + '__', '') for n, t in T] + [('Tous les penseurs', 'penseurs.html', '')], True),
        ('gouv', 'Politiques', '__GOUV__', 'Qui a gouverné, et ce que les mesures ont donné', [('Gouvernements depuis 1999', '__GOUV__', 'Composition, accord, grandes mesures'), ('Gouvernement démissionnaire', '__GOUV__#g-de-wever', 'De Wever, en affaires courantes depuis le 12 décembre 2026'), ('Gouvernement précédent', '__GOUV__#g-de-croo', 'De Croo, 2020-2025'), ('Ce que donnent les mesures', '__MESURES__', 'Effets mesurés des politiques prises en Europe'), ('Intelligence artificielle et État', 'ia-souverainete-etat.html', 'Qui reste maître des décisions ?')], False),
        ('methode', 'Méthode', 'methode.html', 'Sources, vérification, vocabulaire', [('D’où viennent ces chiffres', 'methode.html', ''), ('Bibliographie (APA 7 et Chicago)', '__BIBLIO__', ''), ('Lexique', '__LEXIQUE__', ''), ('Registre de vérification', '__REGISTRE__', ''), ('Nouveautés et corrections', '__NOUVEAUTES__', ''), ('À propos', 'a-propos.html', '')], False),
    ]
    def grp(g):
        k, lab, href, sub, items, cols = g
        on = ' class="on"' if active == k else ''
        a = f'  <a href="{href}"{on} data-dd="dd-{k}" aria-haspopup="true" aria-expanded="false" aria-controls="dd-{k}"><span class="lbl" data-t="{lab}">{lab}</span><span class="car" aria-hidden="true">▾</span></a>\n'
        li = ''.join(f'<li><a href="{u}">{H.escape(t)}' + (f'<small>{H.escape(d)}</small>' if d else '') + '</a></li>' for t, u, d in items)
        p = f'  <div class="mdd{" cols" if cols else ""}" id="dd-{k}" hidden><p class="mdd-h">{lab}<span>{sub}</span></p><ul>{li}</ul></div>\n'
        return a + p
    mark = f'  <a href="{h or "#gate"}" class="mark" aria-label="Au plus Juste, accueil"><span class="lg" aria-hidden="true"><span class="w1">Au plus </span>J<span class="q"><i class="qq">?</i><i class="uu">u</i></span><span class="w2">ste</span></span></a>\n'
    return ('<nav class="top" aria-label="Navigation principale">\n' + grp(groups[0]) + grp(groups[1]) + mark + grp(groups[2]) + grp(groups[3]) + '</nav>')


def page_section(fname):
    if fname.split('-')[0] in ('dossier', 'idees', 'theme', 'actu') or fname in ('penseurs.html', 'entendu.html'):
        return 'dossiers'
    if fname in ('comparer.html', 'fiche-chomage.html', 'allocations-chomage.html'):
        return 'donnees'
    if fname == 'gouvernements.html' or fname.startswith(('mesure', 'ia-')):
        return 'gouv'
    if fname in ('lexique.html', 'bibliographie.html', 'registre-verification.html', 'nouveautes.html', 'methode.html', 'a-propos.html'):
        return 'methode'
    return ''


def nav_for(active=''):
    return NAV_TPL.replace('{Q}', ' class="on"' if active == 'q' else '').replace('{I}', ' class="on"' if active == 'i' else '')


def cut_section(body, sid):
    """Retire la section id=sid (et son commentaire d’en-tête) ; renvoie (corps sans la section, section)."""
    if f'id="{sid}"' not in body:
        return body, ''
    i = body.index(f'id="{sid}"')
    s0 = body.rindex('<section', 0, i)
    c0 = body.rfind('<!--', 0, s0)
    if c0 >= 0 and body[c0:s0].strip().endswith('-->') and '\n' not in body[c0:s0].strip() and '<' not in body[c0 + 4:s0].strip()[:-3]:
        s0 = c0
    e = body.index('</section>', i) + len('</section>')
    return body[:s0] + body[e:], body[s0:e]


def fold(s):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def author_slug(n):
    return 'a-' + re.sub(r'[^a-z0-9]+', '-', fold(n)).strip('-')


def tag_authors(pens):
    """Ajoute un id stable à chaque carte d’auteur (pour l’index des auteurs)."""
    out, pos = [], 0
    for m in re.finditer(r'<details class="pen" data-r>(.*?class="pn-n">([^<]+))', pens, re.S):
        out.append(pens[pos:m.start()] + f'<details class="pen" data-r id="{author_slug(m.group(2))}">' + m.group(1))
        pos = m.end()
    return ''.join(out) + pens[pos:]


def split_js(name):
    """Sépare le bloc « Lectures » (rendu des lectures plurielles) du reste du script du dossier."""
    js = sigles_q(read(f'dossiers/{name}.js')).replace('__DATA__', read(f'dossiers/{name}-data.json'))
    a = js.index('var Lx')
    s0 = js.rindex('(function(){', 0, a)
    e = js.index("join('');", js.index("getElementById('reads').innerHTML=", a))
    e1 = js.index('})();', e) + len('})();')
    return js[:s0] + js[e1:], '(function(){var D=document;\n' + js[s0:e1] + '\n})();\n'


def theory_parts(name):
    body = read(f'dossiers/{name}-body.html')
    body, pens = cut_section(body, 'penseurs')
    body, lect = cut_section(body, 'lectures')
    fl = '__' + name.upper() + '__'
    def relink(h):
        ids = set(re.findall(r'id="([^"]+)"', h))
        return re.sub(r'href="#([^"]+)"', lambda m: m.group(0) if m.group(1) in ids else f'href="{fl}#{m.group(1)}"', h)
    return body, relink(tag_authors(pens)) if pens else '', relink(lect)


def authors_of(name):
    _, pens, _ = theory_parts(name)
    return re.findall(r'<details class="pen" data-r id="([^"]+)">.*?class="pn-n">([^<]+)', pens, re.S)


HOME_DESC = 'Au plus Juste, outil citoyen : des chiffres vérifiés sur la Belgique et les 27 pays de l’Union. Notes des agences, budget public par fonction, dette, pauvreté, commerce entre pays, classements, avec sources et limites.'
FICHE_DESC = 'Chômage en Belgique, 2025 : 6,2 % selon Statbel et Eurostat. Définition, sources croisées, ruptures de série, limites et sept lectures d’intellectuels.'


def read(p):
    return (SRC / p).read_text(encoding='utf-8')


def links(html, mode):
    # Méthode, À propos et Penseurs ont leur propre page depuis le 26/12/2026
    for a, b in (('__HOME__#methode', 'methode.html'), ('__HOME__#apropos', 'a-propos.html'), ('__HOME__#idees', 'penseurs.html')):
        html = html.replace(a, b)
    html = re.sub(r'__([A-Z]+)__#(penseurs|lectures|a-[a-z-]+)', r'__IDEES_\1__#\2', html)
    for ph, (site, art) in PAGES.items():
        html = html.replace(ph, site if mode == 'site' else art)
    if '__NREG__' in html:
        import csv
        html = html.replace('__NREG__', str(sum(1 for _ in csv.DictReader(open(ROOT / 'verif' / 'registre.csv', encoding='utf-8')))))
    return html


BASE = 'https://auplusjuste.be/'
BUILD_DATE = __import__('datetime').date.today().isoformat()
# Titres pour les moteurs de recherche (60 caractères environ), par fichier
SEO_TITLES = {
    'index.html': 'Au plus Juste · chiffres vérifiés sur la Belgique et l’Europe',
    'fiche-chomage.html': 'Chômage en Belgique : définitions et chiffres · Au plus Juste',
    'dossier-emploi.html': 'Emploi et inactivité en Belgique · Au plus Juste',
    'dossier-finances.html': 'Dette et finances publiques belges · Au plus Juste',
    'dossier-pensions.html': 'Pensions et vieillissement en Belgique · Au plus Juste',
    'dossier-immigration.html': 'Immigration et asile en Belgique · Au plus Juste',
    'dossier-justice.html': 'Justice, criminalité et prisons en Belgique · Au plus Juste',
    'dossier-sante.html': 'Santé en Belgique : espérance de vie, soins · Au plus Juste',
    'dossier-education.html': 'Éducation en Belgique : PISA, diplômes · Au plus Juste',
    'dossier-inegalites.html': 'Inégalités et pauvreté en Belgique · Au plus Juste',
    'dossier-fiscalite.html': 'Impôts en Belgique : 45,1 % du PIB en 2024, composition, taux selon le salaire, impôts sur le patrimoine, transferts entre Régions. Chiffres vérifiés et sourcés.', 'dossier-climat.html': 'Climat et énergie en Belgique · Au plus Juste',
    'dossier-logement.html': 'Logement en Belgique : prix, loyers · Au plus Juste',
    'dossier-fiscalite.html': 'Impôts et fiscalité en Belgique : qui paie quoi · Au plus Juste',
    'comparer.html': 'Comparer les 27 pays de l’Union européenne · Au plus Juste',
    'nouveautes.html': 'Nouveautés et corrections · Au plus Juste',
    'lexique.html': 'Lexique politique, économique et européen · Au plus Juste',
    'registre-verification.html': 'Registre de vérification des chiffres · Au plus Juste',
    'bibliographie.html': 'Bibliographie complète, APA 7 et Chicago · Au plus Juste',
    'gouvernements.html': 'Gouvernements fédéraux belges depuis 1999 · Au plus Juste',
}
sys.path.insert(0, str(SRC / 'parcours'))
import parcours as PV
sys.path.insert(0, str(SRC / 'entendu'))
import build_entendu as EN
sys.path.insert(0, str(SRC / 'seo'))
import seo as SEO
SEO_TITLES.update(SEO.TITLES)
import accroches as ACC
SEO_TITLES.update(ACC.TITLES)
AUTHOR = {'@type': 'Organization', 'name': 'Au plus Juste'}
# Descriptions pour les moteurs de recherche (160 caractères au plus)
SEO_DESC = {'index.html': 'Outil citoyen : chiffres vérifiés sur la Belgique et l’Europe (dette, emploi, pauvreté, climat, logement), avec sources, définitions et limites.', 'comparer.html': 'Comparer les 27 pays de l’Union sur une trentaine d’indicateurs Eurostat : emploi, finances publiques, santé, éducation, pauvreté, climat, logement.', 'dossier-climat.html': 'Climat et énergie en Belgique : émissions par secteur, renouvelables, nucléaire, dépendance énergétique, prix de l’électricité. Chiffres vérifiés.', 'dossier-education.html': 'Éducation en Belgique : compétences des élèves (PISA), redoublement, décrochage, diplômes et emploi. Chiffres vérifiés, sources et limites.', 'dossier-finances.html': 'Dette, déficit, dépenses par fonction, intérêts et notes des agences : les finances publiques belges en chiffres vérifiés, avec leurs limites.', 'dossier-immigration.html': 'Immigration et asile en Belgique : personnes nées à l’étranger, titres de séjour, demandes d’asile, emploi. Chiffres vérifiés et sources.', 'dossier-inegalites.html': 'Inégalités et pauvreté en Belgique : risque de pauvreté, privations, redistribution, Gini, patrimoine. Chiffres vérifiés, sources et limites.', 'dossier-justice.html': 'Justice et sécurité en Belgique : criminalité enregistrée, chiffre noir, prisons surpeuplées, récidive. Chiffres vérifiés et sources.', 'dossier-logement.html': 'Logement en Belgique : prix, rapport prix/revenu, propriétaires et locataires, coût du logement, logement social. Chiffres vérifiés.', 'dossier-pensions.html': 'Pensions et vieillissement en Belgique : dépenses, niveau des pensions, pauvreté des aînés, âge de départ, réforme. Chiffres vérifiés.', 'dossier-sante.html': 'Santé en Belgique : espérance de vie, années en bonne santé, dépenses, accès aux soins, mortalité évitable. Chiffres vérifiés et sources.', 'lexique.html': 'Lexique de 166 termes politiques, économiques, sociaux et européens : institutions belges, traités (Maastricht, Lisbonne…), statistique.'}
for _n, _d in SEO_SHORT.items():  # pages de dossier et de thème sans description courte : version courte
    SEO_DESC.setdefault(f'dossier-{_n}.html', _d)
    SEO_DESC.setdefault(f'theme-{_n}.html', _d)
SEO_DESC.update(SEO.DESC)
SEO_DESC.update(ACC.DESC)



def jsonld(fname, title, desc):
    url = BASE + ('' if fname == 'index.html' else fname)
    site = {'@type': 'WebSite', '@id': BASE + '#site', 'name': 'Au plus Juste', 'url': BASE, 'inLanguage': 'fr', 'author': AUTHOR,
            'description': 'Outil citoyen de chiffres vérifiés sur la Belgique et l’Europe, avec sources, définitions et limites.'}
    if fname == 'index.html':
        data = site
    else:
        data = {'@type': 'WebPage', 'name': title, 'url': url, 'description': desc, 'inLanguage': 'fr',
                'dateModified': '__LASTMOD__', 'isPartOf': {'@id': BASE + '#site'}, 'author': AUTHOR}
        if fname == 'lexique.html':
            sys.path.insert(0, str(SRC / 'lexique'))
            import build_lexique as BL
            terms = BL.load()
            data = {'@type': 'DefinedTermSet', 'name': 'Lexique d’Au plus Juste', 'url': url, 'inLanguage': 'fr',
                    'description': desc, 'dateModified': '__LASTMOD__', 'isPartOf': {'@id': BASE + '#site'},
                    'hasDefinedTerm': [{'@type': 'DefinedTerm', 'name': e['t'], 'description': e['d'],
                                        'url': url + '#t-' + BL.slug(e['t'])} for e in terms]}
        data = [site, data, SEO.ariane(fname, title, THEME_TITLES, BASE)]
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': data if isinstance(data, list) else [data]}, ensure_ascii=False).replace('</', '<\\/') + '</script>\n'


OG = {'fiche-chomage.html': 'chomage'}


def wrap(html, title, desc, fname='index.html'):
    """Version site : document HTML complet avec métadonnées pour les moteurs de recherche."""
    seo = SEO_TITLES.get(fname, title)
    def og_image(fname, seo):
        m = re.match(r'(?:dossier|theme|actu|idees)-([a-z]+)\.html$', fname)
        slug = m.group(1) if m else OG.get(fname, fname[:-5])
        if not (ROOT / 'og' / (slug + '.png')).exists():
            slug = 'accueil'
        img = BASE + 'og/' + slug + '.png'
        alt = ('Au plus Juste : ' + seo.split(' · ')[0]) if slug != 'accueil' else 'Au plus Juste : chiffres vérifiés sur la Belgique et l’Europe'
        return (f'<meta property="og:image" content="{img}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
                f'<meta property="og:image:alt" content="{alt.replace(chr(34), "&quot;")}">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{img}">\n')
    desc = SEO_DESC.get(fname, desc)
    html = re.sub(r'<title>[^<]*</title>', '<title>' + seo.replace('\\', '') + '</title>', html, count=1)
    url = BASE + ('' if fname == 'index.html' else fname)
    i = html.index('</style>') + 8
    e = lambda t: t.replace('"', '&quot;')
    head = ('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f'<meta name="description" content="{e(desc)}">\n'
            '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">\n'
            '<meta name="google-site-verification" content="8CY4p_RIcIztYWd81ESIhaF0xvL9GLfE-ciBlfuM7q4">\n'
            f'<link rel="canonical" href="{url}">\n'
            '<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
            '<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">\n'
            '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
            '<link rel="manifest" href="/site.webmanifest">\n'
            f'<meta property="og:title" content="{e(seo)}">\n'
            f'<meta property="og:description" content="{e(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta property="og:type" content="{"website" if fname == "index.html" else "article"}">\n'
            '<meta property="og:site_name" content="Au plus Juste">\n<meta property="og:locale" content="fr_BE">\n'
            + og_image(fname, seo)
            + jsonld(fname, seo, desc))
    return head + html[:i] + '\n</head>\n<body>\n' + html[i:] + '</body>\n</html>\n'


LASTMOD = {}


def dater(fname, html):
    """Date de modification de la page : celle du dernier changement réel de contenu."""
    LASTMOD[fname] = SEO.lastmod(fname, html, BUILD_DATE)
    return html.replace('__LASTMOD__', LASTMOD[fname])


def write_seo_files(fnames):
    """Plan du site et robots.txt pour les moteurs de recherche."""
    order = ['index.html'] + sorted(f for f in fnames if f != 'index.html')
    urls = ''.join(f'  <url><loc>{BASE + ("" if f == "index.html" else f)}</loc><lastmod>{LASTMOD.get(f, BUILD_DATE)}</lastmod></url>\n' for f in order)
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n', encoding='utf-8')
    (ROOT / 'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: ' + BASE + 'sitemap.xml\n', encoding='utf-8')


# ---------- Comparaison entre pays ----------
DOSSIER_IND = {
    'emploi': ['emp', 'unemp', 'youth', 'ltu', 'paygap'],
    'finances': ['debt', 'deficit', 'spend', 'revenue', 'tax', 'interest'],
    'pensions': ['olddep', 'gf10', 'medage'],
    'immigration': ['netmig', 'emp'],
    'justice': ['prison', 'prisocc', 'gf03'],
    'sante': ['lifeexp', 'hly65', 'gf07'],
    'education': ['tertiary', 'earlyleave', 'adultlearn', 'gf09'],
    'inegalites': ['arope', 'gini', 'depriv'],
    'climat': ['ghg', 'renew', 'gf05'],
    'logement': ['hpi', 'overburden', 'overcrowd'],
    'fiscalite': ['tax', 'revenue', 'spend'],
}
MEMBERS = ['BE','BG','CZ','DK','DE','EE','IE','EL','ES','FR','HR','IT','CY','LV','LT','LU','HU','MT','NL','AT','PL','PT','RO','SI','SK','FI','SE','EU27_2020']


def _csv(name):
    import csv
    vals, flags = {}, {}
    for r in csv.DictReader(open(SRC / 'data' / 'extra' / f'{name}.csv', encoding='utf-8')):
        g = r.pop('geo')
        for y, cell in r.items():
            cell = cell.strip()
            if not cell:
                continue
            f = ''.join(ch for ch in cell if ch.isalpha())
            vals.setdefault(g, {})[y] = float(cell.rstrip('bepu'))
            if f:
                flags.setdefault(g, {})[y] = f
    return vals, flags


def cmp_data(ids):
    meta = json.loads(read('compare/indicators.json'))
    cj = json.loads(read('data/cj-data.json'))['c']
    extra = {n: _csv(n) for n in ('hpi', 'overburden', 'overcrowd', 'prison', 'prison_cap')}
    pv, pc = extra['prison'][0], extra['prison_cap'][0]
    occ = {g: {y: round(pv[g][y] / pc[g][y] * 100) for y in pv[g] if g in pc and y in pc[g] and pc[g][y]} for g in pv}
    extra['prisocc'] = (occ, {})
    out = {'n': {g: cj[g]['name'] for g in MEMBERS}, 'i': {}}
    for i in ids:
        m = dict(meta[i]); key = m.pop('key', i); v, f = {}, {}
        if key.startswith('x.'):
            v, f = extra[key[2:]]
        else:
            for g in MEMBERS:
                node = cj.get(g, {})
                for part in key.split('.'):
                    node = node.get(part, {}) if isinstance(node, dict) else {}
                if node:
                    v[g] = node
        m['v'] = {g: s for g, s in v.items() if g in MEMBERS}
        m['f'] = {g: s for g, s in f.items() if g in MEMBERS}
        out['i'][i] = m
    return out


def cmp_script(ids, init):
    return ('var CMP=' + json.dumps(cmp_data(ids), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n'
            + read('compare/compare.js') + '\n' + init + '\n')


def idees_section():
    import html as H
    cards, idx = [], {}
    for n in DOSSIERS:
        full = read(f'dossiers/{n}-body.html')
        q = re.sub(r'<[^>]+>', '', re.search(r'<h2 id="t2min">(.*?)</h2>', full, re.S).group(1))
        au = authors_of(n)
        who = ', '.join(a for _, a in au) if au else 'Lectures des grands courants de pensée'
        cards.append(f'<li data-r><a href="__IDEES_{n.upper()}__"><h3>{THEME_TITLES[n]}</h3><p>{H.escape(q)}</p><p><b>{H.escape(who)}</b></p></a></li>')
        for slug, a in au:
            idx.setdefault(a, []).append((n, slug))
    meth = {'Socrate': 'questionner avant de répondre', 'René Descartes': 'douter avec méthode', 'Max Weber': 'séparer les faits et les valeurs', 'Jean-Paul Sartre': 'laisser le choix à celui qui décide'}
    for a in meth:
        idx.setdefault(a, [])
    def key(a):
        first = a.split(' et ')[0]
        m = re.search(r'\b(Van|van|de|De|von|Le) [A-ZÉ]\S+$', first)
        last = m.group(0) if m and m.group(1) in ('Van', 'van') else first.split()[-1]
        return fold(last)
    items = []
    for a in sorted(idx, key=key):
        links = ' · '.join(f'<a href="__IDEES_{n.upper()}__#{slug}">{THEME_TITLES[n]}</a>' for n, slug in idx[a])
        if a in meth:
            links = (links + ' · ' if links else '') + f'<a href="methode.html">Comment nous répondons ({meth[a]})</a>'
        items.append(f'<li><b>{H.escape(a)}</b>{links}</li>')
    return ('<section class="dz papier idees" id="idees" aria-labelledby="idH"><div class="w">'
            '<p class="kicker" data-r>Rubrique théorique · les auteurs et les courants de pensée</p>'
            '<h2 id="idH" data-r>Idées <span class="s">et interprétations.</span></h2>'
            '<p class="lede" data-r>Ici, pas de chiffres nouveaux : les grands auteurs exposent leurs analyses et leurs interprétations, et les grands courants de pensée leurs lectures du débat. '
            'Chaque auteur est situé dans son époque ; son idée est confrontée aux données et à ses critiques, et chaque énoncé porte son statut (fait, résultat d’études, interprétation, jugement normatif). '
            'Les faits et les données des administrations sont dans les <a href="#dossiers">dossiers</a>.</p>'
            '<ul class="idg">' + ''.join(cards) + '</ul>'
            '<div class="ida" data-r><h3>Index des auteurs</h3><ul>' + ''.join(items) + '</ul></div>'
            '</div></section>')


def chiffres_cles():
    """Source unique des chiffres répétés sur l'accueil : valeurs calculées depuis les données du site."""
    cj = json.loads(read('data/cj-data.json'))['c']['BE']
    ck = json.loads(read('data/chiffres-cles.json'))
    fr = lambda v: (f'{v:.1f}').replace('.', ',').replace('-', '−')
    out = {'pop': ck['pop']['valeur']}
    for k in ck['eurostat_be']:
        y = max(cj[k], key=int)
        v = cj[k][y]
        out[k] = (('+' if k == 'growth' and v > 0 else '') + fr(v) + ' %')
        out[k + '_y'] = y
    g = json.loads(read('dossiers/climat-data.json'))['ghg']
    out['ghg'] = fr(g[-1] - 100) + ' %'
    out['ghg_y'] = str(1990 + len(g) - 1)
    return out


def apply_ck(txt):
    for k, v in chiffres_cles().items():
        txt = txt.replace(f'__CK_{k}__', v)
    if '__CK_' in txt:
        raise SystemExit('Marqueur de chiffre clé non résolu : ' + txt[txt.index('__CK_'):txt.index('__CK_') + 30])
    return txt


def check_anciennes(pages):
    """Signale la réapparition de valeurs ou formulations déjà corrigées."""
    rules = json.loads(read('data/chiffres-cles.json')).get('anciennes', [])
    hits = []
    for fn in pages:
        if fn in ('nouveautes.html', 'registre-verification.html'):
            continue
        p = ROOT / fn
        if not p.exists():
            continue
        t = p.read_text(encoding='utf-8')
        for r in rules:
            if re.search(r['motif'], t):
                hits.append(f'{fn} : {r["raison"]}')
    for h in hits:
        print('ATTENTION valeur déjà corrigée :', h)
    return hits


HOME_PARTS = {}


def build_part(sid, title, desc):
    """Pages Méthode, À propos et Penseurs : le texte reste dans src/accueil/body.html."""
    if not HOME_PARTS:
        build_home()
    head = read('accueil/head.html')
    head = head[:head.index('</style>')] + read('accueil/atlas.css') + '</style>\n'
    head = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', head, count=1)
    sec = HOME_PARTS[sid]
    return head + NAV_SIMPLE + PV.page(PV.sommaire(sec) if sid != 'idees' else sec) + '<script>' + A11Y_INIT + '</script>\n', title, desc


def build_home():
    src = apply_ck(read('accueil/head.html'))
    head = src[:src.index('</style>')]
    add = read('accueil/atlas.css') + "\n.grow{transform:scaleY(0);transition:transform .8s var(--ease)}.play .grow{transform:none}html.calm .grow{transform:none!important}\n"
    gate_html = src[src.index('<section class="gate grain"'):src.index('<nav class="top"')]
    sys.path.insert(0, str(SRC / 'actualite'))
    import render as ACT
    body = read('accueil/body.html').replace('<div class="frame"><svg id="map"', '<div class="mframe"><svg id="map"')
    import mesures as MES
    for _g in MES.load()['groupes']:
        body = body.replace(f'__MES_{_g}__', MES.group_block(_g))
    body = body.replace('__ACTU_LIST__', ACT.home_list()).replace('__ACTU_MAJ__', ACT.load()['maj_txt']).replace('__IDEES_SECTION__', idees_section())
    # 26/12/2026 : menu dès l’arrivée, questions en premier, Méthode / À propos / Penseurs sur leur page
    nav = re.search(r'<nav class="top".*?</nav>', body, re.S).group(0)
    body = body.replace(nav, '')
    body, _ = cut_section(body, 'dossiers')
    for sid in ('idees', 'methode', 'apropos'):
        body, HOME_PARTS[sid] = cut_section(body, sid)
    ng = len(json.loads(read('gouvernements/gouvernements.json'))['gouvernements'])
    nm = len(_mesures()) - 1
    body = body.replace('<main id="top">', '<main id="top">\n' + EN.accueil() + PV.questions(dossier_meta) + PV.PREUVE, 1)
    body = body.replace('<div class="marquee"', PV.portes(ng, nm) + '<div class="marquee"', 1).replace('<section class="intro"', PV.APROPOS + '<section class="intro"', 1)
    body = body.replace('cliquez sur la carte ←', '<span class="pc">cliquez sur la carte ←</span><span class="tel">touchez un pays ↓</span>')
    body = body.replace('<p class="rkfoot">', '<button type="button" class="rkplus" id="rkPlus" aria-expanded="false" aria-controls="rkL">Voir les 27 pays</button><p class="rkfoot">', 1).replace('class="rkl"', 'class="rkl court"', 1)
    body = body.replace('href="#apropos"', 'href="a-propos.html"').replace('href="#methode"', 'href="methode.html"')
    gate_html = '<script>(function(){var p={"#methode":"methode.html","#apropos":"a-propos.html","#idees":"penseurs.html"}[location.hash];if(p)location.replace(p)})()</script>\n' + nav + '\n' + gate_html
    js = src[src.index('<script>', src.index('<nav class="top"')):]  # script principal (le premier <script> est celui de la page d’entrée)
    pre = js[:js.index("  /* Lettres à faire monter */")].replace("var MAP=__MAP__;", "")
    letters = """  /* Lettres à faire monter */
  (function(){var n=D.getElementById('fw'),t=n.textContent;n.textContent='';t.split('').forEach(function(c,i){var s=D.createElement('span');s.className='ch';s.textContent=c===' '?' ':c;s.setAttribute('aria-hidden','true');s.style.transitionDelay=(i*0.045)+'s';n.appendChild(s)})})();
"""
    gate = js[js.index("  /* Seuil d'entrée"):js.index("  /* Héros : disques")]
    start = "  function startHero(){var a=D.getElementById('atlas');a.classList.add('go')}\n"
    mid = js[js.index("  /* Bandeau défilant"):js.index("  /* Carte */")].replace("io.observe(D.getElementById('frame'));", "").replace(
        "e.target.closest('a,button,[data-cursor],.c,.tile')", "e.target.closest('a,button,input,[data-cursor],.c,.tile')")
    # Données de la carte (contours, chiffres, textes par pays) : fichier séparé, chargé après l’affichage de la page
    atlas = '{"m":' + read('geo/map.json').strip() + ',"d":' + read('data/cj-data.json').strip() + ',"p":' + read('data/pays-textes.json').strip() + '}'
    json.loads(atlas)
    (ROOT / 'donnees').mkdir(exist_ok=True)
    (ROOT / 'donnees' / 'atlas.json').write_text(atlas, encoding='utf-8')
    import hashlib
    ver = hashlib.sha1(atlas.encode('utf-8')).hexdigest()[:10]
    app = read('shared/pie.js') + read('accueil/app.js').replace('  var PT=__PT__;\n', '')
    loader = ("  function atlasInit(MAP,DATA,PT){\n" + app + "  }\n"
              "  (function(){var box=D.getElementById('atlas');function fail(){if(box&&!D.getElementById('atlas-err'))box.insertAdjacentHTML('afterbegin','<p id=\"atlas-err\" role=\"alert\" style=\"padding:12px 0\">Les données de la carte n’ont pas pu être chargées. Rechargez la page pour réessayer.</p>')}\n"
              "  try{fetch('donnees/atlas.json?v=" + ver + "').then(function(r){if(!r.ok)throw r.status;return r.json()}).then(function(j){atlasInit(j.m,j.d,j.p)}).catch(fail)}catch(e){fail()}})();\n")
    out = head + add + read('shared/pie.css') + '</style>\n\n' + gate_html + body + '\n' + pre + letters + gate + start + mid + loader + '})();\n</script>\n'
    out = out.replace('__WORLD__', read('geo/world.json'))
    assert '__MAP__' not in out and '__DATA__' not in out and '__PT__' not in out
    titles = {'emploi': 'Emploi et inactivité', 'finances': 'Finances publiques', 'pensions': 'Pensions et vieillissement', 'immigration': 'Immigration et asile', 'justice': 'Justice et sécurité', 'sante': 'Santé', 'education': 'Éducation', 'inegalites': 'Inégalités et pauvreté', 'climat': 'Climat et énergie', 'logement': 'Logement', 'fiscalite': 'Fiscalité'}
    groups = [{'t': titles[n], 'href': '__' + n.upper() + '__', 'ind': DOSSIER_IND[n]} for n in titles]
    allids = sorted({i for n in titles for i in DOSSIER_IND[n]})
    out += '<script>' + cmp_script(allids, 'CJC.home(' + json.dumps(groups, ensure_ascii=False) + ');') + '</script>\n'
    return out, 'Atlas Au plus Juste', HOME_DESC


def build_fiche():
    s = read('fiche/fiche-chomage.html')
    css = read('dossiers/dossier.css')
    v2 = css[css.index('/* ===== V2'):]  # composants pédagogiques partagés avec les dossiers
    s = s.replace('</style>', v2 + '</style>', 1)
    i = s.rindex('</script>')
    s = s[:i] + '\n' + read('dossiers/common.js') + s[i:]
    j = s.index('<script>') + 8
    s = s[:j] + read('dossiers/cjd.js') + '\n' + s[j:]
    s = add_cite(s, 'Le chômage : définitions et chiffres', 'fiche-chomage.html', 'fiche')
    return s, 'Chômage · Au plus Juste', FICHE_DESC


SELECTION_NOTE = ('<details class="cj-sel" data-r><summary>Comment ces études ont été choisies</summary>'
    '<p>Ce n’est pas une revue systématique : la sélection est raisonnée, pas exhaustive. Les études sont cherchées dans les revues de littérature et méta-analyses récentes, dans les bases d’articles et de documents de travail en sciences sociales (Google Scholar, RePEc, NBER, IZA) et dans les publications des institutions et centres de recherche belges (Banque nationale, Bureau fédéral du Plan, Conseil supérieur de l’emploi, universités).</p>'
    '<p><b>Retenues</b> : les études publiées (revue à comité de lecture, document de travail d’une institution reconnue ou rapport public), dont la méthode est décrite, portant sur la Belgique ou sur un pays comparable ; les études belges sont privilégiées quand elles existent. <b>Écartées</b> : les textes d’opinion, les études sans méthode décrite et celles qui n’ont pas pu être lues à la source. Quand des études sérieuses aboutissent à des conclusions opposées, le badge « Débattu » l’indique et les deux côtés sont cités.</p>'
    '<p>Une étude importante manque ? Signalez-la (voir la <a href="__HOME__#methode">méthode</a>, point 07).</p></details>')


MOIS = ['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']


def add_cite(body, titre, fname, genre):
    """Encadré « Comment citer » : référence complète, version datée (date de vérification), date de consultation remplie par le navigateur."""
    m = re.search(r'(?:Dossier|Fiche[^<]*?|registre) vérifié(?:e|s)? le (\d{1,2}(?:er)? \w+ (\d{4}))', body)
    ver, an = (m.group(1), m.group(2)) if m else (None, BUILD_DATE[:4])
    url = BASE + fname
    ref = (f'Au plus Juste. ({an}). <i>{titre}</i> [{genre}]' + (f', version du {ver}' if ver else '') +
           f'. Consulté le <span class="cj-today">…</span>, à l’adresse {url}')
    box = ('<div class="cj-cite"><p class="cj-cite-t">Comment citer ' + ('cette ' if genre == 'fiche' else 'ce ') + genre + '</p>'
           '<p class="cj-ref">' + ref + '</p>'
           '<p class="cj-cite-n">Pour un chiffre précis, citez aussi sa source primaire (indiquée sous chaque graphique) : Au plus Juste rassemble et explique des données, il ne les produit pas. Les données de chaque graphique sont téléchargeables (« Voir les données du graphique »).</p>'
           '<button type="button" class="cj-copy">Copier la référence</button></div>')
    if genre == 'fiche':
        k = body.index('</div>\n</section>\n</main>')
        return body[:k] + box + body[k:]
    ms = list(re.finditer(r'<p class="maj">Journal des corrections.*?</p>', body, re.S)) or list(re.finditer(r'<p class="maj">.*?</p>', body, re.S))
    assert ms, fname
    e = ms[-1].end()
    return body[:e] + box + body[e:]


def verif_badge(body, name):
    """Badge de confiance en tête du dossier : date de vérification, nombre d’affirmations contrôlées, sources liées, registre."""
    import csv
    n_aff = sum(1 for r in csv.DictReader(open(ROOT / 'verif' / 'registre.csv', encoding='utf-8')) if name in [p.strip() for p in r['page'].split('/')])
    n_src = len({h for h in re.findall(r'href="(https?://[^"#]+)', body)})
    m = re.search(r'<p class="maj">Dossier vérifié le ([^·<]+?)\s*·\s*([^<]*)</p>', body)
    assert m, name
    date, nxt = m.group(1).strip(), m.group(2).strip()
    jr = re.search(r'<p class="maj">Journal des corrections(.*?)</p>', body, re.S)
    last = re.findall(r'(\d{1,2}(?:er)? (?:janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre) \d{4})\s*:', jr.group(1)) if jr else []
    corr = f' · dernière correction le {last[-1]}' if last and last[-1] != date else ''
    badge = ('<p class="maj verif-badge"><span class="vb-ok" aria-hidden="true">✓</span> <b>Chiffres du registre vérifiés le ' + date + '</b>' + corr +
             f' · {n_aff} affirmations contrôlées à la source · {n_src} sources liées · <a href="__REGISTRE__">voir le registre</a>'
             ' · <a href="__NOUVEAUTES__">corrections</a><br><span class="vb-next">' + nxt[0].upper() + nxt[1:] + '</span></p>')
    return body[:m.start()] + badge + body[m.end():]


def _txt(h):
    import html as H
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


def search_index():
    """Index de la recherche globale, construit avec le site : dossiers (parties, fiches, chiffres clés), lexique, indicateurs, pages."""
    out = []
    seen = set()
    def add(t, c, u, k, x=''):
        t, c, x = _txt(t), _txt(c), _txt(x)
        if t and (t, u) not in seen:
            seen.add((t, u))
            out.append([t, c[:240], u, k] + ([x[:1500]] if x else []))
    names = {'emploi': 'Emploi', 'finances': 'Finances publiques', 'pensions': 'Pensions', 'immigration': 'Immigration', 'justice': 'Justice', 'sante': 'Santé', 'education': 'Éducation', 'inegalites': 'Inégalités', 'climat': 'Climat', 'logement': 'Logement', 'fiscalite': 'Fiscalité'}
    if (SRC / 'dossiers' / 'fiscalite-body.html').exists():
        names['fiscalite'] = 'Fiscalité'
    for n in names:
        ph = '__' + n.upper() + '__'
        b = read(f'dossiers/{n}-body.html')
        add('Dossier ' + names[n], DOSSIERS[n][1], ph, 'Dossier')
        for sec in re.finditer(r'<section[^>]*aria-labelledby="([^"]+)"[^>]*>(.*?)</section>', b, re.S):
            hid, inner = sec.group(1), sec.group(2)
            h = re.search(r'<h[12][^>]*id="' + re.escape(hid) + r'"[^>]*>(.*?)</h[12]>', inner, re.S)
            if not h:
                continue
            p = re.search(r'<p class="(?:lede|ans|lead)[^"]*"[^>]*>(.*?)</p>', inner, re.S) or re.search(r'<p[^>]*>(.*?)</p>', inner, re.S)
            add(h.group(1), names[n] + ' · ' + (p.group(1) if p else ''), ph + '#' + hid, names[n])
            for card in re.finditer(r'<a href="#([^"]+)"><span class="n">\d+</span><h3>(.*?)</h3><p>(.*?)</p>', inner):
                add(card.group(2), names[n] + ' · ' + card.group(3), ph + '#' + card.group(1), names[n])
            for fact in re.finditer(r'<div><b>(.*?)</b><span>(.*?)</span>', inner):
                add(_txt(fact.group(1)) + ' ' + _txt(fact.group(2)), names[n] + ' · chiffre clé', ph + '#' + hid, 'Chiffre')
            for h3 in re.finditer(r'<h3[^>]*>(.*?)</h3>', inner):
                t = _txt(h3.group(1))
                if 12 < len(t) < 120 and not t.startswith(('Pourquoi la réponse', 'La confusion', 'Le mécanisme', 'Pour réutiliser')):
                    add(t, names[n], ph + '#' + hid, names[n])
    add('Fiche : le chômage', FICHE_DESC, '__FICHE__', 'Fiche')
    add('Allocations de chômage : montants, conditions et durée', 'Règles et montants de l’ONEM en 2026 : minimum et maximum par mois, 312 jours de travail, 12 à 24 mois, après 55 ans, calcul, allocation de garantie de revenus', 'allocations-chomage.html', 'Fiche', 'chômage montant isolé cohabitant charge de famille ONEM réforme')
    for p in EN.PH:
        add('« ' + p['s'] + ' » ' + EN.V[p['v']], 'J’ai entendu que… · ' + p['r'], 'entendu.html#' + p['id'], 'Vrai ou faux', p['k'])
    add('L’IA dans l’État : qui reste maître des décisions ?', 'Usages de l’intelligence artificielle dans les administrations, dépendance au cloud non européen, règles applicables', 'ia-souverainete-etat.html', 'Page', 'intelligence artificielle souveraineté cloud algorithme')
    home = read('accueil/body.html')
    for sec in re.finditer(r'<section[^>]*id="([^"]+)"[^>]*aria-labelledby="([^"]+)"[^>]*>(.*?)</section>', home, re.S):
        sid, inner = sec.group(1), sec.group(3)
        h = re.search(r'<h2[^>]*>(.*?)</h2>', inner, re.S)
        if h:
            add(h.group(1), 'Accueil', '__HOME__#' + sid, 'Page')
        if sid in ('methode', 'apropos'):
            for h3 in re.finditer(r'<h3[^>]*>(?:<span[^>]*>\d+</span>)?(.*?)</h3>\s*(?:<p[^>]*>(.*?)</p>)?', inner, re.S):
                add(h3.group(1), ('Méthode · ' if sid == 'methode' else 'À propos · ') + (h3.group(2) or ''), '__HOME__#' + sid, 'Méthode')
    ind = json.loads(read('compare/indicators.json'))
    for k, v in ind.items():
        add(v.get('lab', k), 'Comparer les 27 pays · ' + v.get('def', '') + ' Source : ' + v.get('src', ''), '__COMPARER__', 'Indicateur')
    sys.path.insert(0, str(SRC / 'lexique'))
    import build_lexique as BL
    for e in BL.load():
        add(e['t'], e['d'], '__LEXIQUE__#t-' + BL.slug(e['t']), 'Lexique')
    add('Registre de vérification', 'Les affirmations contrôlées à leur source primaire, une par ligne', '__REGISTRE__', 'Page')
    add('Nouveautés et corrections', 'Journal des ajouts et corrections', '__NOUVEAUTES__', 'Page')
    add('Comparer les pays', 'Comparer les 27 pays de l’Union sur une trentaine d’indicateurs', '__COMPARER__', 'Page')
    add('Ce que donnent les mesures', 'Ce que les études ont mesuré après les grandes mesures prises en Europe : effets positifs et négatifs', '__MESURES__', 'Page')
    for mp in sorted((SRC / 'mesures' / 'fiches').glob('*.json')):
        mf = json.loads(mp.read_text(encoding='utf-8'))
        mx = ' '.join([e[0] + ' ' + e[1] + ' ' + e[2] for e in mf.get('episodes', [])]
                      + [c[0] for c in mf.get('consequences', [])]
                      + list(mf.get('court', {}).values()) + [mf.get('mesure', '')])
        add(mf['titre'], 'Ce que donnent les mesures · ' + mf['question'], 'mesure-' + mf['slug'] + '.html', 'Mesure', mx)
    # gouvernements fédéraux depuis 1999 (ajout du 15/12/2026)
    G = json.loads(read('gouvernements/gouvernements.json'))
    for g in G['gouvernements']:
        nom = 'Gouvernement ' + g['nom'] + (f' ({g["surnom"]})' if g.get('surnom') else '')
        per = g['debut'][:4] + '-' + ((g.get('fin') or '')[:4] or 'en cours')
        gx = ' '.join([m.get('titre', '') for m in g.get('mesures', [])] + [(g.get('accord') or {}).get('titre', '')])
        add(nom, f'{per} · Premier ministre : {g["pm"]} ({g["pm_parti"]}) · ' + ', '.join(g.get('partis', [])), '__GOUV__#g-' + g['id'], 'Gouvernement', gx)
    # penseurs des pages « Idées »
    for n in names:
        for _, a in authors_of(n):
            add(a + ' · ' + THEME_TITLES[n], 'Idées et interprétations · ' + THEME_TITLES[n], '__IDEES_' + n.upper() + '__', 'Penseur')
    # sources de la bibliographie
    for r in json.loads(read('biblio/refs.json')):
        if r.get('ti'):
            add(r['ti'], (r.get('a') or '') + (' · ' + str(r['y']) if r.get('y') else ''), '__BIBLIO__', 'Source', ' '.join(r.get('src', [])))
    return out


_SHARED = None
def shared(html):
    """Ajoute à chaque page le menu mobile, la recherche globale et le sommaire des dossiers."""
    global _SHARED
    if _SHARED is None:
        # l'index de recherche est un fichier à part (search-index.json), chargé seulement à l'ouverture de la recherche (15/12/2026)
        _SHARED = (read('shared/site.css'), '<script>var CJS_URL="search-index.json";\n' + read('shared/site.js') + '</script>\n')
    css, js = _SHARED
    i = html.index('</style>')
    return html[:i] + css + html[i:] + js


def build_dossier(name):
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css')
    if name == 'finances':
        css += read('shared/pie.css')
    title, desc = DOSSIERS[name]
    head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + '</style>\n'
    nav = nav_for('q')
    js, _ = split_js(name)
    if name == 'finances':
        js = read('shared/pie.js') + '\n' + js
    body, pens, lect = theory_parts(name)
    body = re.sub(r'(<span class="kick" data-r>)Dossier (\d+) · une question du débat', r'\1Les faits · thème \2', body, count=1)
    sys.path.insert(0, str(SRC / 'actualite'))
    import render as ACT
    idl = '__IDEES_' + name.upper() + '__'
    auth = [a for _, a in authors_of(name)]
    de = lambda a: ('d’' if a[:1] in 'AEIOUYÉÈÊÂÎÔŒ' else 'de ') + a
    who = ('les analyses ' + de(', '.join(auth[:-1])) + (', ainsi que ' if ' et ' in auth[-1] else ' et ') + auth[-1]) if len(auth) > 1 else ('l’analyse ' + de(auth[0]) if auth else 'les lectures des grands courants de pensée')
    band_top = ('<section class="band grain idlink" aria-label="Deux rubriques"><div class="wrap"><p><b>Ici, les faits</b> : données des administrations, statistiques européennes, études. '
                f'<b>Les idées</b> ({who}, et les lectures des courants de pensée) sont dans la rubrique <a href="{idl}">Idées et interprétations →</a></p></div></section>\n')
    m2 = re.search(r'<section class="twomin".*?</section>\n?', body, re.S)
    body = body[:m2.end()] + band_top + body[m2.end():]
    d0 = body.index('id="decision"')
    d1 = body.index('</section>', d0) + len('</section>')
    band_mid = (f'\n<section class="band grain idlink idnext" aria-labelledby="tId"><div class="wrap"><h2 id="tId">Et les idées ?</h2>'
                f'<p>Ce que les chiffres ne tranchent pas, les auteurs l’interprètent : {who}, et les grandes lectures du débat, avec leurs critiques.</p>'
                f'<p><a class="idgo" href="{idl}">Lire « Idées et interprétations » sur ce thème →</a></p></div></section>\n')
    body = body[:d1] + band_mid + body[d1:]
    sys.path.insert(0, str(SRC / 'medias'))
    import arte as ARTE
    vs = ARTE.section(name, None)
    if vs:
        c = body.index('<section class="band grain cite"')
        cc = body.rfind('<!--', 0, c)
        if cc >= 0 and '-->' in body[cc:c] and body[body.index('-->', cc) + 3:c].strip() == '':
            c = cc
        body = body[:c] + vs + body[c:]
    mk = '<div id="approfondir" aria-hidden="true"></div>'
    assert mk in body, name
    # « Et ailleurs en Europe ? » après les fiches, juste avant « Recherche » : on compare mieux ce qu’on a déjà compris
    r = body.index('id="recherche"')
    r0 = body.rindex('<section', 0, r)
    c0 = body.rfind('<!--', 0, r0)
    if c0 >= 0 and body[c0:r0].strip().endswith('-->') and '<' not in body[c0:r0].strip()[4:-3]:
        r0 = c0
    body = body[:r0] + read('compare/section.html') + '\n' + body[r0:]
    body = verif_badge(body, name)
    body = re.sub(r'(<p class="maj">Dossier vérifié[^<]*)</p>', r'\1 · <a href="#europe">Voir ce dossier pour un autre pays</a></p>', body, count=1)
    i = body.index('id="recherche"')
    j = body.index('</section>', i)
    k = body.rindex('</div>', i, j)
    body = body[:k] + SELECTION_NOTE + body[k:]
    body = add_cite(body, DOSSIERS[name][0].split(' · ')[0], 'dossier-' + name + '.html', 'dossier')
    cmp = cmp_script(DOSSIER_IND[name], 'CJC.dossier({ind:' + json.dumps(DOSSIER_IND[name]) + '});')
    body = body.replace('<main id="top">', '<main id="top">\n' + dsub(name, 'donnees'), 1)
    # Repères d’histoire politique tirés de manuels universitaires (Delwit 2025 ; Deschouwer et al. 2026), croisés page par page
    rp = json.loads(read('dossiers/reperes.json'))
    if rp.get(name):
        SR = rp['_sources']
        def _refs(x):
            return ' ; '.join(f'{SR[k][0]}, p. {pg}' for k, pg in x['refs'])
        def _li(x):
            e = f'<span class="dw-e"><b>Les sources divergent.</b> {x["ecart"]}</span>' if x.get('ecart') else ''
            lo = f' · texte officiel : <a href="{x["loi"][1]}" rel="noopener">{x["loi"][0]}</a>' if x.get('loi') else ''
            return f'<li><b>{x["date"]}</b> {x["texte"]} <span class="dw-p">({_refs(x)}{lo})</span>{e}</li>'
        used = [k for k in SR if any(r[0] == k for x in rp[name] for r in x['refs'])]
        srcs = ' ; '.join(f'<a href="{SR[k][2]}" rel="noopener">{SR[k][1]}</a>' for k in used)
        sec = ('<section class="sec papier dw" id="reperes" aria-labelledby="tDw"><div class="wrap"><span class="kick">Repères</span>'
               '<h2 class="sub" id="tDw">Dans l’histoire politique belge</h2>'
               '<p class="dw-i">Ces repères viennent de manuels universitaires, page citée. Quand deux auteurs racontent un fait différemment, l’écart est indiqué.</p>'
               '<ul class="dw-l">' + ''.join(_li(x) for x in rp[name]) + '</ul>'
               f'<p class="dw-s">Sources : {srcs}. Ces repères situent les chiffres dans leur histoire ; ils ne remplacent pas les sources officielles des fiches.</p></div></section>\n')
        ih = body.index('id="histoire"'); jh = body.index('</section>', ih) + len('</section>')
        body = body[:jh] + '\n' + sec + body[jh:]
        head = head.replace('</style>', '.dw-l{padding-left:1.1em;max-width:72ch}.dw-l li{margin:0 0 14px;line-height:1.55}.dw-l b{font-family:var(--serif);font-weight:400;font-size:1.15em;margin-right:6px}.dw-p,.dw-s,.dw-i{font-size:14px;color:var(--grey)}.dw-i{max-width:72ch;margin:0 0 18px}.dw-s a{color:inherit}.dw-e{display:block;margin-top:6px;padding:6px 0 6px 12px;border-left:2px solid #B02E1B;font-size:15px}.dw-e b{font:600 15px var(--sans);font-size:inherit;margin-right:4px}</style>', 1)
    # Direction artistique v1 (crayon du vérificateur), dossier par dossier
    sys.path.insert(0, str(SRC / 'dossiers' / 'da'))
    import apply as DA
    if True:
        body = DA.apply(body, name)
        head = head.replace('</style>', DA.css() + '</style>', 1)
        js = js + '\n' + DA.js()
    body = body.replace('</main>', mesures_liees(name) + '</main>', 1)
    return head + nav + body + '<script>' + read('dossiers/cjd.js') + '\n' + js + '\n' + read('dossiers/common.js') + '</script>\n<script>' + cmp + '</script>\n', title, desc


IDEES_DA_CSS = '''
.id-open{min-height:auto;padding-bottom:clamp(40px,7vh,72px)}
.id-open h1{max-width:18ch;font-size:clamp(44px,6.4vw,104px)}
.id-open .da-mk{padding:0;margin:0}
.id-lede{font-size:18px;line-height:1.6;max-width:66ch;margin:26px 0 0}
.id-lede a{color:inherit;text-decoration-thickness:1.5px;text-underline-offset:3px}
'''

def build_idees(name):
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css')
    theme = THEME_TITLES[name]
    title = f'{theme} : idées et interprétations · Au plus Juste'
    auth = [a for _, a in authors_of(name)]
    def _d(k):
        lst = ', '.join(auth[:k]) + (f' et {len(auth) - k} autres penseurs' if len(auth) > k else '')
        return f'{theme} : ce qu’en disent {lst}, avec leurs critiques et les lectures plurielles du débat.'
    desc = next((_d(k) for k in (4, 3, 2, 1) if len(_d(k)) <= 155), _d(1)) if auth else f'{theme} : ce qu’en disent les grands courants de pensée, avec leurs critiques.'
    full = read(f'dossiers/{name}-body.html')
    _, pens, lect = theory_parts(name)
    q = re.search(r'<h2 id="t2min">(.*?)</h2>', full, re.S).group(1)
    works = re.search(r'(<h3 class="mt">Œuvres citées dans les lectures</h3>\s*<ul>.*?</ul>)', full, re.S)
    fl = '__' + name.upper() + '__'
    # ouverture dans la DA « crayon du vérificateur » (14/12/2026)
    toc = [('penseurs', 'Les penseurs')] if pens else []
    toc += [('lectures', 'Les lectures'), ('sources', 'Les textes cités')]
    toc_html = ''.join(f'<li><a href="#{a}"><span>0{k + 1}</span>{t}</a></li>' for k, (a, t) in enumerate(toc))
    hero = (f'<main id="top">\n<section class="da-open id-open" aria-labelledby="t1">'
            f'<p class="da-dossier">Idées et interprétations · {theme}</p>'
            f'<h1 id="t1">{q}</h1>'
            '<p class="da-claim">Des auteurs et leurs idées, <span class="da-mk">à l’épreuve des faits<svg class="da-under" viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M4 12 C 60 6, 120 16, 180 9 S 270 7, 296 12"/></svg></span>.</p>'
            '<p class="id-lede">Cette rubrique ne donne pas de chiffres nouveaux : elle présente des analyses et des interprétations. '
            'Chaque auteur est situé dans son époque, son idée est résumée, puis confrontée aux données et à ses critiques ; chaque énoncé porte son statut (fait, résultat d’études, interprétation, jugement normatif). '
            f'Les faits et les données des administrations sont dans le dossier <a href="{fl}">{theme}</a>.</p>'
            + ('' if pens else '<p class="id-lede">Aucun des auteurs de notre liste ne s’applique à ce thème sans lien forcé : seules les lectures des grands courants sont présentées ici.</p>')
            + f'<ol class="da-toc" aria-label="Parties de la page">{toc_html}</ol>'
            + '</section>\n')
    tail = ('<section class="sec papier" id="sources" aria-labelledby="tB"><div class="wrap"><span class="kick">Sources</span>'
            '<h2 class="giant" id="tB">Les textes <span>cités.</span></h2>'
            '<p>Les références de chaque auteur figurent dans sa carte (« Sources »).</p>'
            + (works.group(1) if works else '') +
            f'<p class="bbl"><a href="__BIBLIO__">Toutes les sources du site, en APA 7 et en Chicago →</a></p>'
            f'<p class="bbl"><a href="{fl}">← Retour aux faits : dossier {theme}</a></p></div></section>\n</main>\n'
            f'<footer><div class="meta"><span>Au plus Juste · Idées et interprétations · {theme}</span><span><a href="mailto:contact@auplusjuste.be?subject=Id%C3%A9es%20%E2%80%93%20{name}">Signaler une erreur</a> · <a href="__HOME__#idees">Tous les thèmes →</a></span></div><div class="wm" aria-hidden="true">Au plus Juste</div></footer>\n')
    body = hero.replace('</section>\n', '</section>\n' + dsub(name, 'penseurs'), 1) + pens + lect + tail
    _, js = split_js(name)
    da = SRC / 'dossiers' / 'da'
    css += (da / 'da.css').read_text(encoding='utf-8') + IDEES_DA_CSS
    js += '\n' + (da / 'da.js').read_text(encoding='utf-8')
    head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + '</style>\n'
    return head + nav_for('i') + body + '<script>document.documentElement.classList.add("js");\n' + js + '\n' + read('dossiers/common.js') + '</script>\n', title, desc



def dossier_meta(name):
    full = read(f'dossiers/{name}-body.html')
    g = lambda pat, d='': (re.search(pat, full, re.S).group(1) if re.search(pat, full, re.S) else d)
    hero = g(r'(<section class="hero brun grain" id="dossier".*?</section>)')
    m = {
        'num': g(r'Dossier (\d+) · une question du débat', ''),
        'title': THEME_TITLES[name],
        'lede': re.search(r'<p class="lede hq"[^>]*>(.*?)</p>', hero, re.S).group(1),
        'facts': (re.search(r'(<div class="facts"[^>]*>.*?)</div>\s*</section>', hero, re.S).group(1) if 'class="facts"' in hero else ''),
        'q': g(r'<h2 id="t2min">(.*?)</h2>'),
        'twomin': g(r'(<section class="twomin".*?</section>)'),
        'cards': re.findall(r'<a href="#(f-[^"]+)"><span class="n">(\d+)</span><h3>(.*?)</h3><p>(.*?)</p>', full),
        'maj': g(r'<p class="maj">(Dossier vérifié[^<]*)</p>'),
        'authors': [a for _, a in authors_of(name)],
    }
    return m


def dsub(name, cur):
    """Barre de navigation interne au dossier : page d’entrée · données · penseurs."""
    N = name.upper()
    items = [('donnees', 'Graphiques et données', f'__{N}__'), ('penseurs', 'Penseurs et théories', f'__IDEES_{N}__')]
    li = ''.join(f'<a href="{u}"' + (' aria-current="page" class="on"' if k == cur else '') + f'>{t}</a>' for k, t, u in items)
    return (f'<nav class="dsub" aria-label="Parties du dossier"><div class="dsub-in"><a class="dsub-h" href="__THEME_{N}__"'
            + (' aria-current="page"' if cur == 'hub' else '') + f'><span>Dossier</span>{THEME_TITLES[name]}</a>{li}</div></nav>\n')


def eurostat_codes(name):
    txt = read(f'dossiers/{name}-body.html') + read(f'dossiers/{name}.js')
    E = json.loads(read('biblio/eurostat.json'))
    codes = set(re.findall(r'databrowser/view/([A-Za-z0-9_]+)', txt)) | {c for c in E if not c.startswith('_') and re.search(r'\b' + re.escape(c) + r'\b', txt)}
    out = [(c, E[c]) for c in codes if c in E]
    def d(v):
        dd, mm, yy = v[2].split('.')
        return yy + mm + dd
    return sorted(out, key=lambda x: d(x[1]), reverse=True)


def home_questions(name):
    body = read('accueil/questions-archive.html')
    i = body.index('id="q-be"')
    seg = body[i:body.index('</section>', i)]
    return [li for li in re.findall(r'<li data-r>(<a href="__' + name.upper() + r'__[^"]*">.*?</a>)</li>', seg, re.S)]


def en_bref(M):
    """La phrase qui conclut « Comprendre en deux minutes », remontée au premier écran."""
    return re.search(r'<p class="tm-concl"[^>]*>(.*?)</p>', M['twomin'], re.S).group(1)


def resume(M):
    """« Comprendre en deux minutes » sans la question ni la conclusion, déjà données au premier écran."""
    t = re.sub(r'<p class="tm-concl".*?</p>', '', M['twomin'], flags=re.S)
    t = re.sub(r'<span class="kick"[^>]*>Comprendre en deux minutes</span>\s*', '', t, count=1)
    return re.sub(r'(<h2 id="t2min">).*?(</h2>)', r'\1Comprendre en deux minutes\2', t, count=1, flags=re.S)


def build_hub(name):
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css')
    M = dossier_meta(name)
    N = name.upper()
    title = f'{M["title"]} · dossier · Au plus Juste'
    desc = DOSSIERS[name][1]
    sys.path.insert(0, str(SRC / 'actualite'))
    import render as ACT
    news = [i for i in ACT.load()['items'] if i['theme'] == name]
    data = eurostat_codes(name)
    cards = ''.join(f'<li><b>{n} · {t}</b><span>{p}</span></li>' for a, n, t, p in M['cards'])
    au = M['authors']
    pens_txt = ('Ce qu’en disent ' + ', '.join(au[:-1]) + (', ainsi que ' if ' et ' in au[-1] else ' et ') + au[-1] + ' ; et les lectures des grands courants de pensée.') if len(au) > 1 else 'Les lectures des grands courants de pensée, avec leur meilleur argument et leur principale critique.'
    qs = home_questions(name)
    doors = (
        '<ol class="doors">'
        f'<li class="door d1"><a href="__{N}__"><span class="dn">1</span><h3>Graphiques et données</h3><p>Les chiffres, leur définition et leur évolution, la comparaison européenne, l’histoire, ce que mesurent les études, les limites et les sources.</p>'
        f'<ul class="dl">{cards}</ul><span class="dgo">Ouvrir les données →</span></a></li>'
        f'<li class="door d2"><a href="__IDEES_{N}__"><span class="dn">2</span><h3>Penseurs et théories</h3><p>{pens_txt}</p><p class="dm">Chaque énoncé porte son statut : fait, résultat d’études, interprétation ou jugement normatif.</p><span class="dgo">Lire les penseurs →</span></a></li>'
        '</ol>')
    qhtml = ('<section class="sec papier hubq" aria-labelledby="tHq"><div class="wrap"><span class="kick" data-r>Les questions du débat sur ce thème</span><h2 class="giant" id="tHq" data-r>Une question, <span>une réponse actuelle.</span></h2>'
             '<ul class="qlist">' + ''.join(f'<li data-r>{q}</li>' for q in qs) + '</ul></div></section>\n') if qs else ''
    body = (f'<main id="top">\n<section class="hero brun grain hub" id="hub" aria-labelledby="t1"><div class="wrap">'
            f'<span class="kick" data-r>Dossier {M["num"]} · {M["title"]}</span>'
            f'<h1 class="title hubt" id="t1">{M["q"]}</h1><p class="lede hq" data-r>{en_bref(M)}</p>{M["facts"]}</div></section>\n'
            + dsub(name, 'hub') +
            re.sub(r'href="#([^"]+)"', lambda m: f'href="__{N}__#{m.group(1)}"', resume(M)) + '\n' +
            f'<section class="sec papier hubdoors" aria-labelledby="tDo"><div class="wrap"><span class="kick" data-r>Deux façons d’entrer dans le sujet</span>'
            f'<h2 class="giant" id="tDo" data-r>Les données <span>et les idées.</span></h2>{doors}</div></section>\n'
            + qhtml + mesures_liees(name) +
            f'<section class="sec papier hubmaj"><div class="wrap"><p class="maj">{M["maj"]}</p>'
            f'<p class="bbl"><a href="__BIBLIO__">Toutes les sources du site, en APA 7 et en Chicago →</a></p></div></section>\n</main>\n'
            f'<footer><div class="meta"><span>Au plus Juste · Dossier {M["num"]} · {M["title"]}</span><span><a href="__HOME__#dossiers">Tous les dossiers →</a></span></div><div class="wm" aria-hidden="true">Au plus Juste</div></footer>\n')
    head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + '</style>\n'
    js = 'document.documentElement.classList.add("js");\n' + read('dossiers/common.js')
    return head + nav_for('') + body + '<script>' + js + '</script>\n', title, desc


def build_actu(name):
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css')
    M = dossier_meta(name)
    N = name.upper()
    title = f'{M["title"]} : actualités · Au plus Juste'
    desc = f'{M["title"]} en Belgique : faits récents datés et sourcés, et dernières mises à jour des statistiques officielles utilisées par le dossier d’Au plus Juste.'
    sys.path.insert(0, str(SRC / 'actualite'))
    import render as ACT
    A = ACT.load()
    import mesures as MES
    news = [i for i in A['items'] if i['theme'] == name]
    mb = MES.dossier_block(name)
    mes_sec = ('<section class="sec papier actu qdeb" id="decisions" aria-labelledby="tMs"><div class="wrap"><span class="kick" data-r>Lois, règlements, arrêts · liste vérifiée le ' + MES.load()['maj_txt'] + '</span>'
               '<h2 class="giant" id="tMs" data-r>Les décisions <span>qui comptent.</span></h2><p class="lede" data-r>Les décisions publiques récentes qui changent les règles sur ce thème, du plus récent au plus ancien. <b class="off">Officiel</b> : texte ou communiqué d’une institution. <b class="rf">Référence</b> : base de données juridique ou organisme professionnel. <b class="pr">Presse</b> : pour dater un événement en cours.</p>'
               + mb + '</div></section>\n') if mb else ''
    nh = (ACT.items_html(news, False) if news else
          '<p class="actnone">Pas encore de fait daté retenu pour ce thème. La veille hebdomadaire propose chaque lundi les faits officiels de la semaine ; ils apparaissent ici après vérification.</p>')
    rows = ''.join(f'<tr><td><time>{v[2].replace(".", "/")}</time></td><td><a href="https://ec.europa.eu/eurostat/databrowser/view/{c}/default/table?lang=fr" target="_blank" rel="noopener">{v[0]}</a></td><td><code>{c}</code></td><td>{"jeu de données" if v[1] == "dataset" else "tableau"}</td></tr>' for c, v in eurostat_codes(name))
    nxt = re.search(r'prochaine mise à jour\s*:\s*([^<]*)', M['maj'])
    body = (f'<main id="top">\n<section class="hero brun grain hub" aria-labelledby="t1"><div class="wrap">'
            f'<span class="kick" data-r>Dossier {M["num"]} · actualités</span><h1 class="title" id="t1">{M["title"]}</h1>'
            f'<p class="lede hq" data-r>Ce qui vient de se passer sur ce thème, et ce qui a changé dans les données officielles. Chaque fait est daté et sourcé ; la presse n’y sert qu’à dater un événement en cours, jamais à fournir un chiffre.</p></div></section>\n'
            + dsub(name, 'actu') +
            f'<section class="sec papier actu qdeb" id="actualite" aria-labelledby="tAc"><div class="wrap"><span class="kick" data-r>Faits datés · mis à jour le {A["maj_txt"]}</span>'
            '<h2 class="giant" id="tAc" data-r>Ce qui vient <span>de se passer.</span></h2>'
            '<p class="lede" data-r><b class="off">Officiel</b> : publication d’une institution. <b class="pr">Presse</b> : article de presse, pour dater un événement en cours.</p>'
            + nh + '</div></section>\n'
            + mes_sec +
            f'<section class="sec papier actdata" aria-labelledby="tAd"><div class="wrap"><span class="kick" data-r>Données officielles · catalogue d’Eurostat lu le 19 octobre 2026</span>'
            '<h2 class="giant" id="tAd" data-r>Les données <span>qui ont bougé.</span></h2>'
            '<p class="lede" data-r>Les tables d’Eurostat utilisées par ce dossier, de la plus récemment mise à jour à la plus ancienne. Une mise à jour peut ajouter une année ou réviser les précédentes : les chiffres du dossier sont revérifiés après chaque publication importante.</p>'
            f'<div class="acttab"><table><thead><tr><th scope="col">Mise à jour</th><th scope="col">Table</th><th scope="col">Code</th><th scope="col">Type</th></tr></thead><tbody>{rows}</tbody></table></div>'
            + (f'<p class="actnext"><b>Prochaine mise à jour prévue du dossier</b> : {nxt.group(1).strip()}</p>' if nxt else '') +
            '</div></section>\n</main>\n'
            f'<footer><div class="meta"><span>Au plus Juste · Dossier {M["num"]} · {M["title"]} · actualités</span><span><a href="__THEME_{N}__">Retour au dossier →</a></span></div><div class="wm" aria-hidden="true">Au plus Juste</div></footer>\n')
    head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + '</style>\n'
    js = 'document.documentElement.classList.add("js");\n' + read('dossiers/common.js')
    return head + nav_for('') + body + '<script>' + js + '</script>\n', title, desc


def build_registre():
    import csv
    names = {'emploi':'Emploi','finances':'Finances publiques','pensions':'Pensions','immigration':'Immigration','justice':'Justice','sante':'Santé','education':'Éducation','inegalites':'Inégalités','climat':'Climat et énergie','logement':'Logement','fiscalite':'Fiscalité','fiche':'Fiche chômage','allocations':'Allocations de chômage','accueil':'Accueil et carte'}
    rows = list(csv.DictReader(open(ROOT / 'verif' / 'registre.csv', encoding='utf-8')))
    data = [[names.get(r['page'], r['page']), r['affirmation'], r['valeur_site'], r['source_primaire'], r['valeur_source'], r['statut'], r['note']] for r in rows]
    js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    html = read('registre/registre.html').replace('__REGDATA__', js)
    return html, 'Registre de vérification · Au plus Juste', 'Chaque affirmation d’Au plus Juste contrôlée à sa source primaire : valeur affichée, source consultée, statut.'


NAV_SIMPLE = nav_for('')
A11Y_INIT = ("(function(){var D=document,H=D.documentElement,ab=D.getElementById('a11y'),calm=false;H.classList.add('js');"
            "try{calm=localStorage.getItem('cj-a11y')==='1'}catch(e){}"
            "function set(on){calm=on;H.classList.toggle('calm',on);ab.setAttribute('aria-pressed',on);ab.querySelector('b').textContent=on?'Activé':'Désactivé';try{localStorage.setItem('cj-a11y',on?'1':'0')}catch(e){}}"
            "set(calm);ab.onclick=function(){set(!calm)};"
            ""
            "})();\n")


def build_comparer():
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css') + '\n.cmp-page{padding-top:140px}.cmp-page .cmp-how{margin-top:56px;max-width:80ch}.cmp-page .cmp-how ul{font:17px/1.55 var(--sans);padding-left:1.2em;display:grid;gap:10px}\n'
    title = 'Comparer les pays · Au plus Juste'
    desc = 'Comparer les 27 pays de l’Union sur une trentaine d’indicateurs Eurostat : emploi, finances publiques, santé, éducation, pauvreté, climat, logement, justice. Pays à cocher, graphiques et tableaux.'
    head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + '</style>\n'
    nav = NAV_SIMPLE
    ids = list(json.loads(read('compare/indicators.json')).keys())
    init = (A11Y_INIT +
            "CJC.page(" + json.dumps(ids) + ");")
    return head + nav + read('compare/page-body.html') + '<script>' + cmp_script(ids, init) + '</script>\n', title, desc


def build_lexique():
    sys.path.insert(0, str(SRC / 'lexique'))
    import build_lexique as BL
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css')
    nav = NAV_SIMPLE
    init = A11Y_INIT
    body, lcss, js, n = BL.build(read, nav, init)
    title = 'Lexique · Au plus Juste'
    desc = f'Lexique d’Au plus Juste : {n} définitions des termes politiques, économiques, sociaux et européens du débat public, des institutions belges aux traités de l’Union (Maastricht, Lisbonne…).'
    head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + lcss + '</style>\n'
    return head + nav + body + '<script>' + js + '</script>\n', title, desc


def build_biblio():
    sys.path.insert(0, str(SRC / 'biblio'))
    import build_biblio as BB
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css')
    body, bcss, js, n = BB.build(read, NAV_SIMPLE, A11Y_INIT)
    title = 'Bibliographie · Au plus Juste'
    desc = f'Les {n} sources d’Au plus Juste (statistiques officielles, textes, études, ouvrages, presse) en APA 7 et en Chicago, avec les dossiers où elles sont citées.'
    head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + bcss + '</style>\n'
    return head + NAV_SIMPLE + body + '<script>' + js + '</script>\n', title, desc


def build_gouv():
    sys.path.insert(0, str(SRC / 'gouvernements'))
    import build_gouv as BG
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css')
    body, gcss, js, n = BG.build(read, NAV_SIMPLE, A11Y_INIT)
    title = 'Gouvernements fédéraux depuis 1999 · Au plus Juste'
    desc = f'Les {n} gouvernements fédéraux belges depuis 1999 : partis, accord de gouvernement et grandes mesures sociales et économiques, avec leurs sources officielles.'
    head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + gcss + '</style>\n'
    return head + NAV_SIMPLE + body + '<script>' + js + '</script>\n', title, desc


def _mesures():
    sys.path.insert(0, str(SRC / 'mesures'))
    import build_mesures as BM
    pages, mcss, js = BM.build(read, NAV_SIMPLE, A11Y_INIT)
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css') + mcss
    out = {}
    for f, (body, title, desc) in pages.items():
        head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + '</style>\n'
        out[f] = (lambda h=head + NAV_SIMPLE + body + '<script>' + js + '</script>\n', t=title, d=desc: (h, t, d))
    return out


def _ia():
    """Rubrique « Intelligence artificielle et souveraineté » : volets publiés."""
    sys.path.insert(0, str(SRC / 'ia'))
    import build_ia as BI
    pages, icss, js = BI.build(read, NAV_SIMPLE, A11Y_INIT)
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css') + icss
    out = {}
    for f, (body, title, desc) in pages.items():
        head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + '</style>\n'
        out[f] = (lambda h=head + NAV_SIMPLE + body + '<script>' + js + '</script>\n', t=title, d=desc: (h, t, d))
    return out


def build_nouveautes():
    """Page « Nouveautés et corrections » : journal du site, journaux des dossiers (repris automatiquement) et calendrier des prochaines mises à jour."""
    import html as H
    sys.path.insert(0, str(SRC / 'nouveautes'))
    import nv_journal as SJ
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css')
    css += """
.nv-page{padding-top:140px}
.nv-page h2.sub{margin-top:64px}
.nv-log{list-style:none;padding:0;margin:24px 0 0;max-width:90ch;font:17px/1.55 var(--sans)}
.nv-log>li{padding:18px 0;border-top:1px solid rgba(26,26,26,.18)}
.nv-log time{display:block;font-weight:700;margin-bottom:6px}
.nv-log ul{margin:0;padding-left:1.2em;display:grid;gap:6px}
.nv-log a{color:var(--ink)}
.nv-cal{width:100%;max-width:1000px;border-collapse:collapse;margin-top:24px;font:16px/1.45 var(--sans)}
.nv-cal th,.nv-cal td{text-align:left;padding:10px 12px;border-top:1px solid rgba(26,26,26,.18);vertical-align:top}
.nv-cal thead th{border-top:0;font-size:13px;letter-spacing:.06em;text-transform:uppercase}
.nv-cal a{color:var(--ink)}
.nv-how{max-width:80ch;font:17px/1.55 var(--sans)}
.nv-how ul{padding-left:1.2em;display:grid;gap:10px}
@media (max-width:640px){.nv-cal thead{display:none}.nv-cal tr{display:block;padding:10px 0;border-top:1px solid rgba(26,26,26,.18)}.nv-cal td,.nv-cal th{display:block;border:0;padding:2px 0}}
"""
    pages = [('fiche', 'Fiche chômage', '__FICHE__', fiche)] + [(n, DOSSIERS[n][0].split(' · ')[0], '__' + n.upper() + '__', read(f'dossiers/{n}-body.html')) for n in DOSSIERS]
    cal, logs = [], []
    for key, nom, ph, src in pages:
        txt = re.sub(r'<[^>]+>', '', src)
        mv = re.search(r'[Vv]érifiée? le (\d{1,2}(?:er)? \w+ \d{4})', txt)
        mn = re.search(r'prochaine mise à jour : ([^\n<]+)', src)
        cal.append(f'<tr><th scope="row"><a href="{ph}">{nom}</a></th><td>{mv.group(1) if mv else "—"}</td><td>{mn.group(1).strip() if mn else "—"}</td></tr>')
        mj = re.search(r'<p class="maj">Journal des corrections · (.*?)</p>', src, re.S)
        if mj:
            for d, t in re.findall(r'(\d{1,2}(?:er)? \w+ \d{4}) : (.*?)(?=\s\d{1,2}(?:er)? \w+ \d{4} : |$)', mj.group(1), re.S):
                logs.append((d, nom, ph, t.strip()))
    MO = {'janvier': 1, 'février': 2, 'mars': 3, 'octobre': 10, 'novembre': 11, 'décembre': 12, 'septembre': 9}
    def key_d(d):
        j, m, a = d.split(' ')
        return (int(a), MO.get(m, 0), int(j.replace('er', '')))
    dates = sorted({d for d, _ in SJ.SITE} | {l[0] for l in logs}, key=key_d, reverse=True)
    items = []
    for d in dates:
        lien = lambda t: re.sub(r'&lt;a href=&quot;([\w.#-]+)&quot;&gt;(.*?)&lt;/a&gt;', r'<a href="\1">\2</a>', H.escape(t))   # seuls les liens internes du journal restent actifs
        lis = [f'<li>{lien(t)}</li>' for dd, ts in SJ.SITE if dd == d for t in ts]
        lis += [f'<li><a href="{ph}">{nom}</a> : {t}</li>' for dd, nom, ph, t in logs if dd == d]
        items.append(f'<li><time>{d}</time><ul>{"".join(lis)}</ul></li>')
    body = f"""<main id="top">
<section class="sec papier nv-page" aria-labelledby="nvT">
  <div class="wrap">
    <span class="kick">Nouveautés et corrections</span>
    <h1 class="giant" id="nvT">Ce qui a changé, <span>et quand.</span></h1>
    <p class="lede">Un chiffre corrigé n’est jamais remplacé en silence. Cette page rassemble les ajouts et les corrections de tout le site, du plus récent au plus ancien, et les prochaines publications attendues des sources. Le détail ligne par ligne des vérifications est dans le <a href="__REGISTRE__">registre de vérification</a>.</p>
    <h2 class="sub">Journal</h2>
    <ol class="nv-log">{''.join(items)}</ol>
    <h2 class="sub">Prochaines mises à jour</h2>
    <p class="nv-how">Les instituts publient à dates fixes : quand une nouvelle donnée paraît, le dossier est mis à jour et la date de vérification change. Une date ancienne invite à consulter la source, dont le lien figure sous chaque graphique.</p>
    <table class="nv-cal"><thead><tr><th scope="col">Page</th><th scope="col">Dernière vérification</th><th scope="col">Prochaine mise à jour attendue</th></tr></thead><tbody>{''.join(cal)}</tbody></table>
    <div class="nv-how">
      <h2 class="sub">Comment le site est tenu à jour</h2>
      <ul>
        <li><b>Chaque mois</b>, les tables utilisées (Eurostat et sources belges) sont comparées à leur dernière mise à jour publiée ; une nouvelle donnée ou une révision donne lieu à une vérification à la source, puis à une entrée dans ce journal.</li>
        <li><b>Les révisions comptent</b> : les instituts corrigent souvent les années récentes. Une valeur révisée est mise à jour et signalée ici, comme une erreur corrigée.</li>
        <li><b>Signaler une erreur</b> : voir la <a href="__HOME__#methode">méthode</a>, point 07.</li>
      </ul>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="meta"><span>Au plus Juste · Nouveautés et corrections</span><span><a href="mailto:contact@auplusjuste.be?subject=Signaler%20une%20erreur">Signaler une erreur</a> · <a href="__HOME__#dossiers">Tous les dossiers →</a></span></div>
  <div class="wm" aria-hidden="true">Au plus Juste</div>
</footer>
"""
    title = 'Nouveautés et corrections · Au plus Juste'
    desc = 'Journal des ajouts et corrections d’Au plus Juste, et calendrier des prochaines mises à jour des sources.'
    head = f'<title>{title}</title>\n' + FONTS + '<style>' + css + '</style>\n'
    return head + NAV_SIMPLE + body + '<script>' + A11Y_INIT + '</script>\n', title, desc


def build_404():
    """Page d’erreur servie par GitHub Pages pour une adresse inconnue."""
    li = ''.join(f'<li><a href="/theme-{n}.html">{t}</a></li>' for n, t in THEME_TITLES.items())
    (ROOT / '404.html').write_text('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Page introuvable · Au plus Juste</title><link rel="stylesheet" href="/fonts/fonts.css"><style>body{margin:0;background:#FFF4E2;color:#1E1914;font:18px/1.6 "Source Sans 3",system-ui,sans-serif}main{max-width:720px;margin:0 auto;padding:12vh 24px}h1{font:400 clamp(40px,8vw,72px)/1.05 "EB Garamond",Georgia,serif;margin:0 0 20px}a{color:inherit}ul{columns:2;padding-left:1.1em}</style></head><body><main><h1>Cette page n’existe pas.</h1><p>L’adresse est peut-être incomplète ou ancienne. <a href="/">Retour à l’accueil</a></p><h2>Les dossiers</h2><ul>' + li + '</ul></main></body></html>\n', encoding='utf-8')


def build_alloc():
    import build_mesures as BM
    sys.path.insert(0, str(SRC / 'allocations'))
    import build_alloc as BA
    _, mcss, js = BM.build(read, NAV_SIMPLE, A11Y_INIT)
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css') + mcss
    body, title, desc = BA.build(BM, BM.load()['fiches'])
    return f'<title>{title}</title>\n' + FONTS + '<style>' + css + '</style>\n' + NAV_SIMPLE + body + '<script>' + js + '</script>\n', title, desc


def build_entendu():
    sys.path.insert(0, str(SRC / 'mesures'))
    import build_mesures as BM
    EN.controle(ROOT)
    _, mcss, js = BM.build(read, NAV_SIMPLE, A11Y_INIT)
    fiche = read('fiche/fiche-chomage.html')
    css = fiche[fiche.index('<style>') + 7:fiche.index('</style>')] + read('dossiers/dossier.css') + mcss + EN.CSS
    maj = {n: re.match(r'Dossier vérifié le [^·]+', dossier_meta(n)['maj']).group(0).strip() for n in DOSSIERS}
    body, ejs = EN.page(THEME_TITLES, maj)
    return f'<title>{EN.TITRE}</title>\n' + FONTS + '<style>' + css + '</style>\n' + NAV_SIMPLE + body + '<script>' + js + '\n' + ejs + '</script>\n', EN.TITRE, EN.DESC


def mesures_liees(name):
    sys.path.insert(0, str(SRC / 'mesures'))
    import build_mesures as BM
    return SEO.bloc_mesures(name, BM.load()['fiches'], THEME_TITLES[name])



# Sigles développés à leur première apparition dans le texte courant d’une page
SIGLES = {
    'SMIC': 'salaire minimum interprofessionnel de croissance, le salaire minimum français',
    'CDI': 'contrat à durée indéterminée',
    'CDD': 'contrat à durée déterminée',
    'IMV': 'ingreso mínimo vital, le revenu minimum national espagnol',
    'RSA': 'revenu de solidarité active, le revenu minimum français',
    'AAH': 'allocation aux adultes handicapés',
    'ISF': 'impôt de solidarité sur la fortune',
    'IFI': 'impôt sur la fortune immobilière',
    'PFU': 'prélèvement forfaitaire unique',
    'TTF': 'taxe sur les transactions financières',
    'AVC': 'accidents vasculaires cérébraux',
    'NO2': 'dioxyde d’azote',
    'DIW': 'Institut allemand de recherche économique',
    'SOEP': 'panel socio-économique allemand',
    'IAB': 'institut de recherche de l’Agence fédérale allemande pour l’emploi',
    'Dares': 'service statistique du ministère français du Travail',
    'Drees': 'service statistique du ministère français de la Santé et des Solidarités',
    'Cnaf': 'Caisse nationale des allocations familiales',
    'CCMSA': 'Caisse centrale de la Mutualité sociale agricole',
    'AIReF': 'autorité budgétaire indépendante espagnole',
    'INPS': 'institut national italien de sécurité sociale',
    'RTT': 'réduction du temps de travail',
    'RNB': 'revenu national brut',
    'PNB': 'produit national brut',
    'OLO': 'obligation linéaire, le principal emprunt de l’État belge',
    'INASTI': 'Institut national d’assurances sociales pour travailleurs indépendants',
    'RER': 'réseau express régional',
}
SIGLES_Q = {
    'BNB': 'Banque nationale de Belgique', 'ETS2': 'marché européen du carbone pour le chauffage et le transport routier',
    'VDAB': 'service flamand de l’emploi', 'PEB': 'performance énergétique des bâtiments',
    'KCE': 'Centre fédéral d’expertise des soins de santé', 'ONEM': 'Office national de l’emploi',
    'INCC': 'Institut national de criminalistique et de criminologie', 'HFCS': 'enquête européenne sur le patrimoine des ménages',
    'EUROMOD': 'modèle européen de simulation des impôts et des prestations', 'GRAPA': 'garantie de revenus aux personnes âgées',
    'FSMA': 'autorité belge des services et marchés financiers', 'CDS': 'contrats d’assurance contre le défaut d’un État',
    'OMT': 'programme de rachat de dettes publiques sans limite annoncé par la Banque centrale européenne',
    'PEPP': 'programme d’achats d’urgence face à la pandémie', 'BCE': 'Banque centrale européenne',
    'FMI': 'Fonds monétaire international', 'SPF': 'service public fédéral', 'INAMI': 'Institut national d’assurance maladie-invalidité',
    'OMS': 'Organisation mondiale de la santé', 'SILC': 'statistiques européennes sur les revenus et les conditions de vie',
    'ICVS': 'enquête internationale sur les victimes de la criminalité', 'HERMES': 'modèle macroéconomique du Bureau fédéral du Plan',
    'TIMSS': 'enquête internationale en mathématiques et en sciences', 'PIRLS': 'enquête internationale en lecture',
    'CCSP': 'Conseil central de surveillance pénitentiaire', 'IBSA': 'Institut bruxellois de statistique et d’analyse',
    'SLRB': 'Société du logement de la Région de Bruxelles-Capitale', 'CPAS': 'centre public d’action sociale',
}

def sigles_q(js):
    """Développe les sigles à leur première apparition dans chaque question de la partie Recherche (variable Q)."""
    i = js.find('var Q=[')
    if i < 0:
        return js
    j = js.find('\n    ];', i)
    j = j if j > 0 else js.find('];', i)
    chunks = re.split(r'(?=\n\s*\{q:)', js[i:j])
    out = []
    for ch in chunks:
        done = set()
        def fld(m):
            txt = m.group(2)
            for sig, sens in SIGLES_Q.items():
                if sig in done:
                    continue
                mm = re.search(r'(?<![\w-])' + re.escape(sig) + r'(?![\w-])(?! \()', txt)
                if mm:
                    done.add(sig)
                    if sens.lower() in txt.lower()[:mm.start()] or txt[mm.end():mm.end() + 2] == ' (' or (txt[mm.start() - 1:mm.start()] == '(' and txt[mm.end():mm.end() + 1] in ')'):
                        continue
                    inside = txt[:mm.start()].count('(') > txt[:mm.start()].count(')')
                    txt = txt[:mm.end()] + ((' [' + sens + ']') if inside else (' (' + sens + ')')) + txt[mm.end():]
            return m.group(1) + txt + m.group(3)
        out.append(re.sub(r"(\b(?:q|j|c|vc|v|t|p|x):')([^']*)(')", fld, ch))
    return js[:i] + ''.join(out) + js[j:]

SIGLES_SKIP = {'bibliographie.html', 'registre-verification.html', 'nouveautes.html', 'lexique.html'}

def sigles(fname, html):
    """Ajoute entre parenthèses le sens d’un sigle à sa première apparition dans le texte courant."""
    if fname in SIGLES_SKIP or '<main' not in html:
        return html
    head, rest = html.split('<main', 1)
    body, tail = rest.split('</main>', 1) if '</main>' in rest else (rest, '')
    done = set()
    def plain(s):
        return re.sub(r'<[^>]+>', ' ', s)
    for sig, sens in SIGLES.items():
        if sig in done:
            continue
        parts = re.split(r'(<[^>]+>)', body)
        depth = {'a': 0, 'script': 0, 'style': 0, 'th': 0, 'h1': 0, 'h2': 0, 'h3': 0, 'h4': 0, 'title': 0}
        spans = []
        for i, seg in enumerate(parts):
            if seg.startswith('<'):
                m = re.match(r'<(/?)([a-zA-Z0-9]+)', seg)
                if m:
                    tag = m.group(2).lower()
                    if tag in depth:
                        depth[tag] += -1 if m.group(1) else 1
                    if tag == 'span' and not seg.endswith('/>'):
                        if m.group(1):
                            if spans: spans.pop()
                        else:
                            spans.append(('ms-src' in seg) or ('class="src' in seg) or ('srcl' in seg))
                continue
            if any(v > 0 for v in depth.values()) or any(spans):
                continue
            stop = False
            for mm in re.finditer(r'(?<![\w-])' + re.escape(sig) + r'(?![\w-])(?!\s*\()(?!\s+(?:activité|socle)\b)', seg):
                before = plain(''.join(parts[:i])) + seg[:mm.start()]
                if sens.split(',')[0].lower() in before.lower() or ('(' + sig + ')') in before:
                    stop = True
                    break
                if before.count('«') > before.count('»'):
                    continue
                parts[i] = seg[:mm.end()] + f' ({sens})' + seg[mm.end():]
                done.add(sig)
                stop = True
                break
            if stop:
                break
        body = ''.join(parts)
    return head + '<main' + body + ('</main>' + tail if tail or '</main>' in rest else '')


def main():
    artifact = '--artifact' in sys.argv
    jobs = {'index.html': build_home, 'fiche-chomage.html': build_fiche, 'registre-verification.html': build_registre, 'comparer.html': build_comparer, 'lexique.html': build_lexique, 'nouveautes.html': build_nouveautes, 'bibliographie.html': build_biblio, 'gouvernements.html': build_gouv}
    jobs.update(_mesures())
    jobs.update(_ia())
    jobs['allocations-chomage.html'] = build_alloc
    jobs['methode.html'] = lambda: build_part('methode', 'Méthode : sources, vérifications, limites · Au plus Juste', 'D’où viennent les chiffres d’Au plus Juste : sources, vérifications, limites, échelles de preuve et correction des erreurs.')
    jobs['a-propos.html'] = lambda: build_part('apropos', 'À propos · Au plus Juste', 'Au plus Juste, projet citoyen et bénévole : qui le fait, pourquoi, avec quelles règles d’indépendance et de vérification.')
    jobs['penseurs.html'] = lambda: build_part('idees', 'Penseurs et théories · Au plus Juste', 'Les grands auteurs et les courants de pensée, dossier par dossier, avec un index : leurs idées confrontées aux données et aux critiques.')
    for n in DOSSIERS:
        jobs[f'dossier-{n}.html'] = (lambda n=n: build_dossier(n))
        jobs[f'idees-{n}.html'] = (lambda n=n: build_idees(n))
        jobs[f'theme-{n}.html'] = (lambda n=n: build_hub(n))
    jobs['entendu.html'] = build_entendu  # en dernier : relit les dossiers construits
    outdir = ROOT / '.artifacts'
    for fname, fn in jobs.items():
        html, title, desc = fn()
        html = re.sub(r'<nav class="top".*?</nav>', lambda m: nav_html(page_section(fname), fname == 'index.html'), html, count=1, flags=re.S)
        k, _, dn = fname[:-5].partition('-')
        if k in ('theme', 'dossier', 'idees') and dn in DOSSIERS and '<footer' in html:
            j = html.rindex('<footer')
            html = html[:j] + PV.suite(k, dn, THEME_TITLES.get, lambda x: dossier_meta(x)['q']) + html[j:]
        html = shared(html)
        html = sigles(fname, html)
        site = links(html, 'site')
        left = set(re.findall(r'__(?:HOME|FICHE|EMPLOI|FINANCES|PENSIONS|IMMIGRATION|JUSTICE|SANTE|EDUCATION|INEGALITES|CLIMAT|LOGEMENT|FISCALITE|REGISTRE|COMPARER|LEXIQUE|NOUVEAUTES|BIBLIO|GOUV|MESURES|IDEES_[A-Z]+|THEME_[A-Z]+|ACTUP_[A-Z]+|MAP|DATA|WORLD)__', site))
        if left:
            sys.exit(f'{fname} : marqueurs non remplacés {left}')
        ACC.controle(fname, site)
        (ROOT / fname).write_text(dater(fname, wrap(site, title, desc, fname)), encoding='utf-8')
        if artifact:
            outdir.mkdir(exist_ok=True)
            (outdir / fname).write_text(links(html, 'artifact'), encoding='utf-8')
        print('construit', fname)
    for n in DOSSIERS:
        # anciennes pages « Actualités » retirées le 28/10/2026 : simple renvoi vers la page du dossier
        (ROOT / f'actu-{n}.html').write_text(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=theme-{n}.html"><link rel="canonical" href="{BASE}theme-{n}.html"><title>Page déplacée · Au plus Juste</title></head><body><p>Cette page n’existe plus. <a href="theme-{n}.html">Aller au dossier</a>.</p></body></html>\n', encoding='utf-8')
    idx = json.dumps(search_index(), ensure_ascii=False, separators=(',', ':'))
    (ROOT / 'search-index.json').write_text(links(idx, 'site'), encoding='utf-8')
    print('construit search-index.json', len(idx) // 1024, 'Ko')
    write_seo_files(list(jobs))
    SEO.save(list(jobs))
    build_404()
    check_anciennes(list(jobs))


if __name__ == '__main__':
    main()
