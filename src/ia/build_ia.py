# -*- coding: utf-8 -*-
"""Rubrique « Intelligence artificielle et souveraineté » : une page par volet publié.
Même gabarit que les fiches « Ce que donnent les mesures » (ouverture, sections papier)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'mesures'))
import build_mesures as BM

VERIFIE = '25 décembre 2026'
CSS = BM.CSS + '''
.ia-badge{margin:22px 0 0;font-size:15px}.ia-badge .bdg{margin-right:8px}
.ia-badge .bdg.b-pe{color:var(--ink)}
.ia-persp{border-left:3px solid var(--ink);padding-left:18px}
.ia-persp .ia-lab{font:600 13px/1.2 var(--sans);text-transform:uppercase;letter-spacing:.06em;margin:0 0 10px}
.ia-st{display:inline-block;font:600 12px/1.2 var(--sans);padding:3px 8px;border-radius:999px;border:1.5px solid var(--ink);white-space:nowrap}
.ia-st.off{background:#DCE9C9}.ia-st.ac{background:#E3DDF0}.ia-st.pr{background:#fff}
.ia-cite{font-size:15px;background:#fff;border:1px solid rgba(30,25,20,.22);padding:14px 16px}
.ia-next li{max-width:72ch}
'''

def bdg(cls, lab, why):
    return f'<p class="ia-badge"><span class="bdg {cls}">{lab}</span>{why}</p>'

def a(lab, url):
    return f'<a href="{url}" rel="noopener">{lab}</a>'

OFF = '<span class="ia-st off">Officiel</span>'
ACA = '<span class="ia-st ac">Académique</span>'

SOURCES = [
    ('Usages de l’IA dans les administrations (200 cas, 11 fonctions ; 57 %, 45 %, 30 %)', a('OCDE, <i>Governing with Artificial Intelligence</i>, 2025', 'https://www.oecd.org/en/publications/2025/06/governing-with-artificial-intelligence_398fa287.html'), OFF),
    ('30 pays sur 36 ont une institution chargée de l’IA publique ; 10 sur 36 mesurent l’impact de leurs usages', a('OCDE, <i>Digital Government Outlook 2026</i>, chapitre 4', 'https://www.oecd.org/fr/publications/2026/06/digital-government-outlook_4585678e/full-report/adopting-and-governing-ai-in-government_7ef312a9.html'), OFF),
    ('Jugement SyRI (5 février 2020)', a('Tribunal de La Haye, ECLI:NL:RBDHA:2020:865', 'https://uitspraken.rechtspraak.nl/inziendocument?id=ECLI:NL:RBDHA:2020:865'), OFF),
    ('Rapport « Ongekend onrecht » (17 décembre 2020)', a('Tweede Kamer, commission d’enquête parlementaire sur l’allocation de garde d’enfants', 'https://www.tweedekamer.nl/kamerleden_en_commissies/commissies/pok'), OFF),
    ('Usage illégal et discriminatoire de la nationalité, y compris dans le modèle de classement des risques', a('Autoriteit Persoonsgegevens, rapport du 16 juillet 2020, transmis à la Chambre (Kamerstuk 31066, n° 683)', 'https://www.officielebekendmakingen.nl/kst-31066-683.pdf'), OFF),
    ('Amende de 2,75 millions d’euros', a('Lettre du gouvernement du 7 décembre 2021 (Kamerstuk 31066, n° 936)', 'https://zoek.officielebekendmakingen.nl/kst-31066-936.pdf'), OFF),
    ('44 045 parents reconnus victimes au 30 juin 2026', a('23e rapport d’avancement de l’opération de réparation (Eerste Kamer, septembre 2026)', 'https://www.eerstekamer.nl/bijlage/20260918/voortgangsrapportage/document3/f=/vn11kkbagwib.pdf'), OFF),
    ('Systèmes à haut risque (annexe III, point 5 a) ; analyse d’impact (article 27) ; application au 2 décembre 2027', a('Règlement (UE) 2024/1689 sur l’IA', 'https://eur-lex.europa.eu/eli/reg/2024/1689/oj') + ', modifié par le règlement (UE) 2026/1744', OFF),
    ('Droit de ne pas être soumis à une décision fondée exclusivement sur un traitement automatisé', a('RGPD, article 22', 'https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:32016R0679'), OFF),
    ('Charte pour l’utilisation responsable de l’IA dans les services publics fédéraux (signée le 11 juillet 2025)', a('SPF Emploi, texte de la charte', 'https://emploi.belgique.be/sites/default/files/content/documents/A%20propos%20du%20SPF/CharteIA.pdf') + ' ; ' + a('annonce de la signature', 'https://emploi.belgique.be/fr/actualites/charte-pour-lutilisation-responsable-de-lintelligence-artificielle-dans-les-services'), OFF),
    ('Proposition de stratégie IA (16 septembre 2026)', a('Communiqué de la ministre Vanessa Matz', 'https://matz.belgium.be/fr/actualites/agir-sur-lia-plutot-que-la-subir-la-belgique-se-dote-dune-strategie-20'), OFF),
    ('Création de l’Agence fédérale digitale (10 juillet 2026)', a('Conseil des ministres, news.belgium.be', 'https://news.belgium.be/fr/node/44619/pdf'), OFF),
    ('Question sur l’effet de l’IA sur les effectifs fédéraux et réponse de la ministre (p. 32)', a('Chambre, DOC 56 1280/038 (13 mars 2026)', 'https://www.lachambre.be/FLWB/PDF/56/1280/56K1280038.pdf'), OFF),
]

def page():
    E = BM.E
    body = BM.opening(
        'Intelligence artificielle et souveraineté · L’État lui-même',
        'Un algorithme peut-il décider à la place d’un fonctionnaire&nbsp;?',
        'L’État n’est pas seulement l’arbitre de l’IA, il l’utilise aussi. La question devient concrète&nbsp;:',
        'qui décide, et qui en répond',
        'Répondre aux citoyens, trier les dossiers, repérer les fraudes : les administrations utilisent déjà l’intelligence artificielle. Ce volet rassemble ce que l’on sait de ces usages, ce que deux affaires néerlandaises ont montré, les règles européennes qui les encadrent, et ce qu’a fait la Belgique.'
        f' <br><small>Sources relues le {VERIFIE} · premier volet publié de la rubrique « Intelligence artificielle et souveraineté ».</small>')

    body += BM.sec('L’IA déjà au travail dans l’administration',
        '<p>L’OCDE a étudié 200 usages de l’IA dans onze fonctions de l’État de ses pays membres. Plus de la moitié (57 %) servent à automatiser, simplifier ou personnaliser un service. Près de la moitié (45 %) aident à décider ou à prévoir. Près d’un tiers (30 %) servent à contrôler, par exemple pour repérer des anomalies.</p>'
        '<p>Le même rapport note que ne rien faire a aussi un coût : l’administration reste en retard sur le secteur privé. Mais il souligne que chacun de ces usages comporte des risques s’il est mal conçu : atteintes aux droits, failles techniques, exclusion de certains publics, rejet par les citoyens. Et une autre étude de l’OCDE, parue en 2026, relève que seuls 10 pays sur 36 mesurent l’effet réel de l’IA qu’ils utilisent.</p>'
        + bdg('b-pe', 'Peu étudié', 'L’IA rend-elle l’administration plus efficace ? Peu de pays le mesurent, et aucune évaluation belge n’est publiée.'), sid='usages')

    body += BM.sec('Quand ça tourne mal : deux affaires néerlandaises',
        '<p>Aux Pays-Bas, l’État utilisait un système appelé SyRI pour repérer les risques de fraude aux allocations, aux aides et à l’impôt, en croisant les données de plusieurs administrations. Le 5 février 2020, le tribunal de La Haye a jugé la loi qui l’encadrait contraire au droit au respect de la vie privée, garanti par l’article 8 de la Convention européenne des droits de l’homme. Le système n’était ni assez transparent ni assez contrôlable.</p>'
        + bdg('b-et', 'Établi', 'Un système automatisé utilisé par l’État peut violer les droits fondamentaux : c’est ce qu’a jugé un tribunal dans l’affaire SyRI.') +
        '<p>La même année, une commission d’enquête du Parlement néerlandais publie un rapport au titre sans détour : « Une injustice sans précédent » (<i>Ongekend onrecht</i>). Dans la lutte contre la fraude aux allocations de garde d’enfants, des milliers de parents ont dû rembourser à tort de fortes sommes. Selon la commission, les principes fondamentaux de l’État de droit ont été violés. Le gouvernement démissionne en janvier 2021. Au 30 juin 2026, 44 045 parents étaient reconnus comme victimes.</p>'
        '<p>Il faut être précis : cette affaire ne tient pas seulement à un algorithme. Elle mêle une lutte très dure contre la fraude, des parents qui ne trouvaient d’écoute ni auprès de l’administration fiscale ni auprès du juge, et un contrôle démocratique défaillant. Mais la machine y a joué un rôle. En 2020, l’autorité néerlandaise de protection des données a constaté que la nationalité des demandeurs avait été utilisée de façon illégale et discriminatoire, y compris dans un modèle de classement des risques. L’administration a été sanctionnée d’une amende de 2,75 millions d’euros.</p>', True, 'pays-bas')

    body += BM.sec('Les garde-fous européens',
        '<p>Depuis, l’Union a fixé des règles. Son règlement sur l’IA classe « à haut risque » les systèmes utilisés par l’État pour décider de l’accès aux aides et aux services publics essentiels. Les administrations qui les utilisent devront d’abord évaluer leurs effets sur les droits fondamentaux.</p>'
        '<p>Mais ces règles ne s’appliqueront qu’en décembre 2027, après le report décidé en 2026. Entre-temps, le règlement sur la protection des données donne déjà à chacun le droit de ne pas être soumis à une décision importante prise uniquement par une machine, sauf contrat, loi ou consentement explicite. Dans ces cas, la personne peut au moins obtenir une intervention humaine, donner son point de vue et contester la décision.</p>'
        '<p class="ms-src">Une réforme de ce règlement est en discussion au niveau européen ; fin 2026, elle n’était pas adoptée.</p>', sid='europe')

    body += BM.sec('Et en Belgique&nbsp;?',
        '<p>La Belgique s’est dotée d’un plan national sur l’IA en 2022, mis à jour depuis. En septembre 2026, la ministre fédérale du Numérique, Vanessa Matz, a présenté une proposition de stratégie IA, base d’une future stratégie nationale à construire avec les entités fédérées.</p>'
        '<p>En juillet 2025, la ministre et les présidents des administrations fédérales ont signé une charte pour un usage responsable de l’IA. Elle promet notamment qu’un citoyen pourra toujours choisir de parler à un agent plutôt qu’à une machine. En juillet 2026, le gouvernement a décidé de créer une Agence fédérale digitale au sein du SPF BOSA, pour piloter la transformation numérique de l’État.</p>'
        '<p>Lors de l’examen du budget 2026 à la Chambre, un député a demandé si l’effet de l’IA sur le nombre de fonctionnaires avait été évalué. La ministre n’a pas avancé de chiffre ; elle a affirmé que l’objectif n’était pas de remplacer des fonctionnaires. Aucune évaluation publiée de l’application de ces engagements n’a été trouvée à ce jour.</p>'
        + bdg('b-et', 'Établi', 'La Belgique encadre l’usage de l’IA par son administration (charte, agence). Aucune évaluation de leur application n’existe encore.'), True, 'belgique')

    body += BM.sec('La souveraineté, ici, c’est la responsabilité',
        '<div class="ia-persp"><p class="ia-lab">Mise en perspective · interprétation, pas un fait</p>'
        '<p>Quand une machine aide à décider, il faut savoir qui répond de la décision : l’agent, l’administration, le ministre, ou l’entreprise qui a vendu le logiciel. Cette question se pose avec plus de force encore quand l’outil est conçu à l’étranger. Le cas néerlandais l’a montré : à la fin, c’est le gouvernement qui a dû en assumer la responsabilité politique.</p></div>', sid='responsabilite')

    body += BM.sec('Ce que l’on ne sait pas',
        '<ul><li>Combien de systèmes d’IA les administrations belges utilisent aujourd’hui, et pour quelles décisions : aucun inventaire public n’apparaît dans les sources consultées pour ce volet.</li>'
        '<li>Si l’IA a rendu l’administration plus rapide, moins coûteuse ou plus juste : aucune évaluation belge n’est publiée.</li>'
        '<li>Quel organisme contrôlera en Belgique le respect du règlement européen sur l’IA : début décembre 2026, aucune autorité n’était formellement désignée.</li></ul>', sid='inconnu')

    rows = ''.join(f'<tr><td data-l="Fait">{f}</td><td data-l="Source">{s}</td><td data-l="Statut">{st}</td></tr>' for f, s, st in SOURCES)
    body += BM.sec('Les sources',
        f'<p>Chaque fait est relié à sa source primaire, ouverte le {VERIFIE} ou avant. <span class="ia-st off">Officiel</span> : texte, décision ou rapport d’une institution publique.</p>'
        f'<table class="ms-tab"><thead><tr><th scope="col">Fait</th><th scope="col">Source</th><th scope="col">Statut</th></tr></thead><tbody>{rows}</tbody></table>', True, 'sources')

    body += BM.sec('La rubrique et ses prochains volets',
        '<p>La rubrique « Intelligence artificielle et souveraineté » compare l’Union européenne, les États-Unis et la Chine, avec un regard particulier sur la Belgique. Ce volet est le premier publié. Les suivants sont en cours de vérification :</p>'
        '<ul class="ia-next"><li><b>La règle</b> : l’Europe régule-t-elle trop l’IA ?</li><li><b>La puissance</b> : qui tient les clés de l’IA, des minerais aux modèles ?</li>'
        '<li><b>Le travail</b> : l’IA va-t-elle détruire des emplois en Belgique ?</li><li><b>La démocratie</b> : élections, information et plateformes.</li>'
        '<li><b>Idées et interprétations</b> : de Bodin à Zuboff, ce que disent les grands auteurs.</li></ul>'
        '<h3>Comment citer</h3>'
        f'<p class="ia-cite">Au plus Juste (2026). <i>Un algorithme peut-il décider à la place d’un fonctionnaire ?</i> Rubrique « Intelligence artificielle et souveraineté ». https://auplusjuste.be/ia-souverainete-etat.html (sources relues le {VERIFIE}).</p>'
        '<h3>Journal des corrections</h3>'
        f'<p class="ms-src">{VERIFIE} : première publication.</p>'
        '<p class="ms-back"><a href="mesures.html">Ce que donnent les mesures</a> · <a href="__HOME__#methode">Méthode du site</a> · <a href="mailto:contact@auplusjuste.be?subject=IA%20et%20souverainet%C3%A9">Signaler une erreur</a></p>')
    return '<main id="top">' + body + '</main>'

def build(read, nav, a11y):
    da = HERE.parent / 'dossiers' / 'da'
    css = (da / 'da.css').read_text(encoding='utf-8') + CSS
    js = a11y + '\n' + (da / 'da.js').read_text(encoding='utf-8')
    title = 'Un algorithme peut-il décider à la place d’un fonctionnaire ? · Au plus Juste'
    desc = 'IA et administration : usages mesurés par l’OCDE, affaires SyRI et des allocations aux Pays-Bas, règles européennes et engagements belges. Sources officielles.'
    return {'ia-souverainete-etat.html': (page(), title, desc)}, css, js
