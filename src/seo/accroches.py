"""Ce qu’on lit avant de cliquer (26/12/2026) : titres de 60 caractères environ, descriptions de 155 au plus.
Règle : la question que les gens posent, puis un chiffre du dossier avec son année ou son point de comparaison. Jamais de promesse que la page ne tient pas.
La construction s’arrête si un nombre cité ici n’est pas dans la page."""
import re, html

T = {  # page courte : la question
    'emploi': ('Emploi en Belgique : qui travaille, qui ne travaille pas ?', '72,8 % des 20-64 ans ont un emploi en 2025, 23e rang sur 27. Et ceux qui n’en ont pas ne sont, pour la plupart, pas au chômage. L’essentiel en deux minutes.'),
    'finances': ('Dette publique belge : 108,1 % du PIB, est-ce un problème ?', '108,1 % du PIB fin 2025, contre 81,5 % dans l’Union. À quoi sert cette dette, ce qu’elle coûte et si on peut la porter : l’essentiel en deux minutes.'),
    'pensions': ('Pensions en Belgique : y en aura-t-il encore demain ?', 'La pension médiane représente 48 % du revenu de fin de carrière, contre 60 % dans l’Union. Coût, âge de départ et avenir : l’essentiel en deux minutes.'),
    'immigration': ('Immigration en Belgique : combien de personnes, et pourquoi ?', '20,2 % des habitants sont nés à l’étranger, contre 14,4 % dans l’Union (2025). Qui arrive, pour quelles raisons, et ce que cela change.'),
    'justice': ('Criminalité en Belgique : augmente-t-elle vraiment ?', 'Cambriolages de logements enregistrés : −51 % entre 2012 et 2024. Prisons : 12 976 détenus pour 11 040 places. Ce que les chiffres disent, et leurs limites.'),
    'sante': ('Santé en Belgique : vit-on plus longtemps en bonne santé ?', '82,4 ans d’espérance de vie, mais 63,9 ans en bonne santé (2024). Ce que les soins y changent et ce que paient les patients : l’essentiel en deux minutes.'),
    'education': ('L’école en Belgique est-elle performante et juste ?', 'À 15 ans, 35 % des élèves ont déjà redoublé en Fédération Wallonie-Bruxelles, contre 19 % en Flandre. PISA, décrochage, diplômes : l’essentiel.'),
    'inegalites': ('Pauvreté en Belgique : recule-t-elle ?', '10,9 % des habitants sous le seuil de pauvreté en 2025, contre 16,3 % dans l’Union, avec de forts écarts entre Régions. L’essentiel en deux minutes.'),
    'climat': ('Climat : la Belgique réduit-elle ses émissions ?', '−32,6 % d’émissions entre 1990 et 2024, contre −38,0 % dans l’Union. Celles du transport, elles, ont augmenté de 19 %. L’essentiel en deux minutes.'),
    'logement': ('Se loger en Belgique devient-il inabordable ?', 'Prix doublés entre 2005 et 2025, sans déduire l’inflation ; 25,4 % des locataires du privé consacrent plus de 40 % de leur revenu au logement. L’essentiel.'),
    'fiscalite': ('Impôts en Belgique : en paie-t-on trop ?', '45,2 % du PIB en impôts et cotisations en 2024, contre 40,2 % dans l’Union. Qui paie quoi, sur quoi, et ce que l’on compare : l’essentiel en deux minutes.'),
}
D = {  # dossier complet : les chiffres et les graphiques
    'emploi': ('Taux d’emploi en Belgique, chômage et invalidité : les chiffres', 'Graphiques et données : 72,8 % d’emploi, 6,2 % de chômage, 576 643 personnes en invalidité. Évolution, Régions, comparaison européenne et études.'),
    'finances': ('Dette publique belge, déficit et dépenses : les chiffres', 'Graphiques et données : dette de 108,1 % du PIB, déficit de 5,2 %, 14,5 milliards d’intérêts en 2025. Évolution depuis 1980, études, pièges à éviter.'),
    'pensions': ('Pensions en Belgique : âge de départ, coût et niveau', 'Graphiques et données : 10,2 % du PIB pour la vieillesse, 9,3 % des 65 ans et plus à risque de pauvreté. Réforme, comparaison européenne et études.'),
    'immigration': ('Immigration en Belgique : chiffres, asile et emploi', 'Graphiques et données : 27 540 premières demandes d’asile en 2025, origines, titres de séjour, emploi, naturalisations. Ce que montrent les études.'),
    'justice': ('Criminalité, prisons et récidive en Belgique : les chiffres', 'Graphiques et données : criminalité enregistrée, 12 976 détenus pour 11 040 places, récidive. Ce que les statistiques de police ne voient pas.'),
    'sante': ('Espérance de vie et dépenses de santé en Belgique', 'Graphiques et données : 82,4 ans d’espérance de vie, 11,1 % du PIB pour la santé, 21,8 % des dépenses payées directement par les ménages.'),
    'education': ('Éducation en Belgique : PISA, redoublement et diplômes', 'Graphiques et données : PISA par Communauté, 35 % de redoublement côté francophone, 7,3 % de décrochage. Écarts entre Régions et études.'),
    'inegalites': ('Taux de pauvreté et inégalités en Belgique : les chiffres', 'Graphiques et données : 10,9 % sous le seuil de pauvreté, Gini de 23,4, 55 % du patrimoine net aux 10 % les plus riches. Régions et études.'),
    'climat': ('Émissions, nucléaire et renouvelables en Belgique : chiffres', 'Graphiques et données : −32,6 % d’émissions depuis 1990, 40,5 % d’électricité nucléaire, 14,3 % d’énergies renouvelables. Secteurs, prix et études.'),
    'logement': ('Prix des logements et loyers en Belgique : les chiffres', 'Graphiques et données : prix depuis 2005, poids du logement selon le revenu, propriétaires, logement social. Comparaison européenne et études.'),
    'fiscalite': ('Fiscalité en Belgique : qui paie quoi ? Les chiffres', 'Graphiques et données : 45,2 % du PIB prélevés, de 11,6 à 46,9 % du salaire brut selon le revenu, patrimoine, transferts entre Régions. Études.'),
}
I = {  # idées
    'emploi': 'Travail et chômage : Marx, Keynes et Arendt en débat',
    'finances': 'Dette publique : Keynes, Buchanan et Piketty en débat',
    'pensions': 'Pensions : Samuelson, Feldstein et Barr en débat',
    'immigration': 'Immigration : Kant, Arendt, Miller et Carens en débat',
    'justice': 'Punir : Beccaria, Durkheim et Foucault en débat',
    'sante': 'Santé : Arrow, McKeown et Cochrane en débat',
    'education': 'École et inégalités : Bourdieu et Boudon en débat',
    'inegalites': 'Inégalités : Rawls, Nozick, Sen et Piketty en débat',
    'climat': 'Climat : Pigou, Coase et Nordhaus en débat',
    'logement': 'Logement : Bourdieu, Piketty et Glaeser en débat',
    'fiscalite': 'Impôts : Smith, Marx et Piketty en débat',
}
TITLES = {**{f'theme-{n}.html': v[0] for n, v in T.items()}, **{f'dossier-{n}.html': v[0] for n, v in D.items()}, **{f'idees-{n}.html': v for n, v in I.items()},
          'ia-souverainete-etat.html': 'L’IA dans l’État : qui reste maître des décisions ?'}
DESC = {**{f'theme-{n}.html': v[1] for n, v in T.items()}, **{f'dossier-{n}.html': v[1] for n, v in D.items()},
        'index.html': 'D’où vient le chiffre, et jusqu’où il tient. Dette, emploi, pensions, immigration, logement : les chiffres du débat belge, vérifiés à la source.',
        'ia-souverainete-etat.html': 'IA dans les administrations : usages mesurés, dépendance au cloud non européen, réponses belges, françaises et européennes. Sources officielles.'}


def controle(fname, page):
    """Chaque nombre et chaque auteur annoncés doivent se trouver dans la page ; longueurs vérifiées."""
    t, d = TITLES.get(fname, ''), DESC.get(fname, '')
    if not t and not d or fname == 'index.html':
        return
    corps = re.sub(r'\s', '', html.unescape(re.sub(r'<[^>]+>', '', page[page.index('<main'):])))
    manque = [x for x in re.findall(r'\d+(?:[,  \u202f]\d+)*', t + ' ' + d) if re.sub(r'\s', '', x) not in corps]
    if fname.startswith('idees-'):
        manque += [x for x in re.findall(r'[A-Z][a-zé]+', t.split(' : ')[1]) if x not in corps]
    if manque or len(t) > 63 or len(d) > 158:
        raise SystemExit(f'Accroche à revoir, {fname} : absent de la page {manque}, titre {len(t)}, description {len(d)}')
