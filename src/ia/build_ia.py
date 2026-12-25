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
.ia-persp{border-left:3px solid var(--ink);padding-left:18px;margin-top:30px}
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
    ('IA utilisée dans 35 des 36 pays de l’OCDE étudiés ; 10 sur 36 mesurent l’impact de leurs usages', a('OCDE, <i>Digital Government Outlook 2026</i>, chapitre 4', 'https://www.oecd.org/fr/publications/2026/06/digital-government-outlook_4585678e/full-report/adopting-and-governing-ai-in-government_7ef312a9.html'), OFF),
    ('Accord-cadre fédéral incluant chatbots et IA, via la centrale d’achat du SPF BOSA (5 juin 2026)', a('Conseil des ministres, news.belgium.be', 'https://news.belgium.be/fr/node/44105/pdf'), OFF),
    ('France : plus de 140 produits d’IA recensés ; « shadow IA » jusqu’à 40 % des agents ; gains et coûts', a('Inspections IGF, IGA et IGAS, <i>Le déploiement de l’IA dans les administrations publiques</i>, avril 2026, synthèse p. 1-4', 'https://www.igas.gouv.fr/sites/igas/files/2026-07/Rapport%20IGF-IGAS-IGA%20D%C3%A9ploiement%20IA%20dans%20AP%20%28synth%C3%A8se%20et%20recommandations%29_0.pdf'), OFF),
    ('Trois fournisseurs non européens contrôlent plus de 70 % du cloud européen ; part des fournisseurs de l’Union passée de 29 % (2017) à 15 % (2022)', a('Commission européenne, proposition de règlement sur le développement du cloud et de l’IA, COM(2026) 502, exposé des motifs', 'https://data.consilium.europa.eu/doc/document/ST-10104-2026-INIT/fr/pdf'), OFF),
    ('Portée extraterritoriale du CLOUD Act américain et risque de conflit avec le RGPD', a('Comité européen de la protection des données et Contrôleur européen, réponse commune du 10 juillet 2019', 'https://edps.europa.eu/sites/edp/files/publication/19-07-10_edpb_edps_cloudact_annex_en.pdf'), OFF),
    ('Assistant IA de l’État français, développé par la DINUM avec Mistral AI, ouvert à tous les agents', a('Ministère de l’Économie, plan « Notre IA »', 'https://www.economie.gouv.fr/node/3240984') + ' ; ' + a('info.gouv.fr, « Albert »', 'https://www.info.gouv.fr/actualite/ia-connaissez-vous-albert'), OFF),
    ('Cadre européen de souveraineté du cloud (niveaux d’assurance) et évaluations des risques obligatoires pour le secteur public', a('Parlement européen, Legislative Train, CADA', 'https://www.europarl.europa.eu/legislative-train/package-tech-sovereignty-package/file-cloud-and-ai-development-act') + ' ; ' + a('analyse d’impact, résumé (marché ouvert)', 'https://www.parlament.gv.at/dokument/XXVIII/EU/75365/imfname_11625708.pdf'), OFF),
    ('Proposition de stratégie IA : « grille de souveraineté » pour les achats publics de cloud et d’IA ; contrôle humain garanti', a('Communiqué de la ministre Vanessa Matz, 16 septembre 2026', 'https://matz.belgium.be/fr/actualites/agir-sur-lia-plutot-que-la-subir-la-belgique-se-dote-dune-strategie-20'), OFF),
    ('Charte pour l’utilisation responsable de l’IA dans les services publics fédéraux (signée le 11 juillet 2025)', a('SPF Emploi, texte de la charte', 'https://emploi.belgique.be/sites/default/files/content/documents/A%20propos%20du%20SPF/CharteIA.pdf') + ' ; ' + a('annonce de la signature', 'https://emploi.belgique.be/fr/actualites/charte-pour-lutilisation-responsable-de-lintelligence-artificielle-dans-les-services'), OFF),
    ('Création de l’Agence fédérale digitale (10 juillet 2026)', a('Conseil des ministres, news.belgium.be', 'https://news.belgium.be/fr/node/44619/pdf'), OFF),
    ('Question sur l’effet de l’IA sur les effectifs fédéraux et réponse de la ministre (p. 32)', a('Chambre, DOC 56 1280/038 (13 mars 2026)', 'https://www.lachambre.be/FLWB/PDF/56/1280/56K1280038.pdf'), OFF),
    ('Systèmes à haut risque (annexe III, point 5 a) ; analyse d’impact (article 27) ; application au 2 décembre 2027', a('Règlement (UE) 2024/1689 sur l’IA', 'https://eur-lex.europa.eu/eli/reg/2024/1689/oj') + ', modifié par le règlement (UE) 2026/1744', OFF),
    ('Droit de ne pas être soumis à une décision fondée exclusivement sur un traitement automatisé', a('RGPD, article 22', 'https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:32016R0679'), OFF),
    ('Jugement SyRI (5 février 2020)', a('Tribunal de La Haye, ECLI:NL:RBDHA:2020:865', 'https://uitspraken.rechtspraak.nl/inziendocument?id=ECLI:NL:RBDHA:2020:865'), OFF),
    ('Nationalité utilisée de façon illégale et discriminatoire, y compris dans un modèle de classement des risques', a('Autoriteit Persoonsgegevens, rapport du 16 juillet 2020 (Kamerstuk 31066, n° 683)', 'https://www.officielebekendmakingen.nl/kst-31066-683.pdf') + ' ; amende : ' + a('Kamerstuk 31066, n° 936', 'https://zoek.officielebekendmakingen.nl/kst-31066-936.pdf'), OFF),
    ('44 045 parents reconnus victimes au 30 juin 2026', a('23e rapport d’avancement (Eerste Kamer, septembre 2026)', 'https://www.eerstekamer.nl/bijlage/20260918/voortgangsrapportage/document3/f=/vn11kkbagwib.pdf'), OFF),
    ('Registre public des algorithmes : 1 450 descriptions publiées par 513 organisations (juin 2026)', a('Algoritmeregister, tableau de bord', 'https://algoritmes.overheid.nl/en/dashboard'), OFF),
]

def page():
    body = BM.opening(
        'Intelligence artificielle et souveraineté · L’État lui-même',
        'Un État qui utilise l’IA reste-t-il maître de ses décisions&nbsp;?',
        'L’intelligence artificielle entre dans les administrations. Trois questions de souveraineté suivent&nbsp;:',
        'avec quels outils, chez qui, et sous quel contrôle',
        'Les États ne font pas que réguler l’IA : ils l’achètent et l’utilisent pour répondre aux citoyens, rédiger, trier les dossiers ou détecter des fraudes. Or les outils les plus puissants et les infrastructures qui les font tourner appartiennent surtout à quelques entreprises non européennes. Ce volet fait le point sur ce qui est mesuré, sur les réponses de l’Union, de la France et de la Belgique, et sur les règles qui encadrent l’IA publique.'
        f' <br><small>Sources relues le {VERIFIE} · premier volet de la rubrique « Intelligence artificielle et souveraineté ».</small>')

    body += BM.sec('L’IA entre dans l’administration',
        '<p>Selon l’OCDE, 35 des 36 pays membres étudiés utilisent déjà l’IA dans au moins un domaine de l’action publique. L’organisation a analysé 200 de ces usages : plus de la moitié (57 %) servent à automatiser, simplifier ou personnaliser un service, près de la moitié (45 %) à aider à décider ou à prévoir, et près d’un tiers (30 %) à contrôler ou à repérer des anomalies.</p>'
        '<p>En Belgique, aucun inventaire public des systèmes d’IA utilisés par les administrations n’apparaît dans les sources consultées. Mais l’IA entre dans les achats : en juin 2026, le gouvernement fédéral a approuvé un accord-cadre qui inclut les chatbots et l’intelligence artificielle, mis à la disposition de toutes les administrations fédérales par la centrale d’achat du SPF BOSA.</p>'
        '<p>La France donne un ordre de grandeur. Un rapport de trois inspections de l’État, publié en avril 2026, recense plus de 140 produits d’IA dans l’administration de l’État. Il cite une estimation selon laquelle jusqu’à 40 % des agents utiliseraient des outils d’IA non autorisés par leur administration. Les gains sont confirmés par les retours d’expérience, surtout pour la programmation et la gestion de documents, mais après une phase d’apprentissage ; et les coûts sont souvent supérieurs aux prévisions.</p>'
        + bdg('b-pe', 'Peu étudié', 'L’IA rend-elle l’administration plus efficace ? Seuls 10 pays de l’OCDE sur 36 mesurent l’impact réel de leurs usages, et aucune évaluation belge n’est publiée.'), sid='usages')

    body += BM.sec('Avec quels outils, et chez qui&nbsp;?',
        '<p>Une administration qui utilise l’IA a besoin d’un modèle, et de serveurs pour le faire tourner, le plus souvent loués en ligne (le « cloud »). Sur ce marché, l’Europe dépend de l’extérieur. Selon la Commission européenne, trois fournisseurs non européens contrôlent plus de 70 % du marché européen du cloud, et la part des fournisseurs de l’Union est passée de 29 % en 2017 à 15 % en 2022.</p>'
        '<p>Pour un État, cette dépendance pose deux questions. La première est juridique : en 2019, les autorités européennes de protection des données ont rappelé que le CLOUD Act américain de 2018 permet aux autorités des États-Unis d’exiger des données d’une entreprise américaine, même stockées en Europe. Ces entreprises peuvent alors se trouver prises entre le droit américain et le RGPD, qui n’admet un tel transfert que sur la base d’un accord international. La seconde est pratique : une administration qui confie ses données et ses outils à un fournisseur peut avoir du mal à en changer.</p>'
        + bdg('b-et', 'Établi', 'Le cloud utilisé en Europe, y compris par les administrations, dépend surtout de fournisseurs non européens (Commission européenne).'), True, 'dependance')

    body += BM.sec('Les réponses : construire, acheter autrement, encadrer',
        '<p><b>Construire.</b> La France a construit son propre outil pour ses agents. Né en 2023 sous le nom d’Albert, à partir de modèles ouverts, il est devenu un « Assistant IA », conçu par la direction interministérielle du numérique avec l’entreprise française Mistral AI et ouvert à tous les agents de l’État. Le gouvernement le présente comme un outil « souverain ».</p>'
        '<p><b>Acheter autrement.</b> En juin 2026, la Commission européenne a proposé un règlement sur le développement du cloud et de l’IA. Il créerait un cadre unique pour mesurer la souveraineté d’un service, en plusieurs niveaux, et obligerait les États à évaluer quels usages publics exigent un niveau élevé. Le texte est encore une proposition. En Belgique, la proposition de stratégie présentée en septembre 2026 par la ministre du Numérique, Vanessa Matz, prévoit une « grille de souveraineté » pour les achats publics de cloud et d’IA. Elle n’annonce aucun montant.</p>'
        '<p><b>Encadrer.</b> En juillet 2025, la ministre et les présidents des administrations fédérales ont signé une charte pour un usage responsable de l’IA. Elle promet notamment qu’un citoyen pourra toujours choisir de parler à un agent plutôt qu’à une machine. La proposition de stratégie veut la traduire en outils pratiques, avec un contrôle humain garanti. En juillet 2026, le gouvernement a aussi décidé de créer une Agence fédérale digitale pour piloter la transformation numérique de l’État.</p>'
        '<p>Faut-il privilégier les fournisseurs européens ? Pour leurs défenseurs, c’est la condition pour garder la maîtrise des données publiques et éviter de dépendre de décisions prises ailleurs. Pour leurs critiques, cela peut coûter plus cher, priver les administrations des outils les plus performants et fermer un marché que des acteurs consultés veulent garder ouvert, comme le relève l’analyse d’impact de la Commission elle-même.</p>'
        + bdg('b-de', 'Débattu', 'L’arbitrage entre autonomie, coût et performance. Les effets des choix « souverains » n’ont pas encore été évalués : ils sont trop récents.'), sid='reponses')

    body += BM.sec('Sous quel contrôle&nbsp;?',
        '<p>Le règlement européen sur l’IA classe « à haut risque » les systèmes utilisés par l’État pour décider de l’accès aux aides et aux services publics essentiels. Les administrations qui les utilisent devront d’abord évaluer leurs effets sur les droits fondamentaux. Ces règles ne s’appliqueront qu’en décembre 2027, après le report décidé en 2026.</p>'
        '<p>Entre-temps, le règlement sur la protection des données donne déjà à chacun le droit de ne pas être soumis à une décision importante prise uniquement par une machine, sauf contrat, loi ou consentement explicite. Dans ces cas, la personne peut au moins obtenir une intervention humaine, donner son point de vue et contester la décision. Une réforme de ce règlement est en discussion ; fin 2026, elle n’était pas adoptée.</p>'
        '<p>Le Parlement belge s’en est saisi : lors de l’examen du budget 2026, un député a demandé si l’effet de l’IA sur le nombre de fonctionnaires avait été évalué. La ministre n’a pas avancé de chiffre ; elle a affirmé que l’objectif n’était pas de remplacer des fonctionnaires.</p>'
        '<div class="ia-persp"><p class="ia-lab">Précédent · avant l’IA actuelle</p>'
        '<p>Les Pays-Bas montrent ce qui peut arriver quand un État automatise des décisions sans transparence. Il ne s’agissait pas d’IA au sens actuel, comme les chatbots ou les grands modèles, mais d’outils de croisement de données et de classement des risques. En 2020, le tribunal de La Haye a jugé le système de détection de fraude SyRI contraire au droit au respect de la vie privée. La même année, l’autorité néerlandaise de protection des données a constaté que l’administration des allocations de garde d’enfants utilisait la nationalité des demandeurs de façon illégale et discriminatoire, y compris dans un modèle de classement des risques ; elle l’a sanctionnée de 2,75 millions d’euros. Au 30 juin 2026, 44 045 parents étaient reconnus victimes de cette affaire. Depuis 2022, les Pays-Bas tiennent un registre public des algorithmes de l’administration : 1 450 descriptions y étaient publiées en juin 2026.</p></div>', True, 'controle')

    body += BM.sec('La souveraineté, ici, c’est la responsabilité',
        '<div class="ia-persp"><p class="ia-lab">Mise en perspective · interprétation, pas un fait</p>'
        '<p>Quand une machine aide à décider, il faut savoir qui répond de la décision : l’agent, l’administration, le ministre, ou l’entreprise qui a vendu le logiciel. Cette question se pose avec plus de force encore quand l’outil est conçu et hébergé à l’étranger. Être souverain, pour un État qui utilise l’IA, ce n’est pas seulement faire la loi : c’est rester capable d’expliquer, de contrôler et, s’il le faut, de changer les outils qui décident en son nom.</p></div>', sid='responsabilite')

    body += BM.sec('Ce que l’on ne sait pas',
        '<ul><li>Combien de systèmes d’IA les administrations belges utilisent, pour quelles décisions et chez quels fournisseurs : aucun inventaire ni registre public n’apparaît dans les sources consultées pour ce volet.</li>'
        '<li>Si l’IA a rendu l’administration belge plus rapide, moins coûteuse ou plus juste : aucune évaluation n’est publiée.</li>'
        '<li>Ce que coûterait, pour les administrations, le choix de fournisseurs européens : aucune estimation officielle belge n’a été trouvée.</li>'
        '<li>Quel organisme contrôlera en Belgique le respect du règlement européen sur l’IA : début décembre 2026, aucune autorité n’était formellement désignée.</li></ul>', True, 'inconnu')

    rows = ''.join(f'<tr><td data-l="Fait">{f}</td><td data-l="Source">{s}</td><td data-l="Statut">{st}</td></tr>' for f, s, st in SOURCES)
    body += BM.sec('Les sources',
        f'<p>Chaque fait est relié à sa source primaire, ouverte le {VERIFIE} ou avant. <span class="ia-st off">Officiel</span> : texte, décision ou rapport d’une institution publique.</p>'
        f'<table class="ms-tab"><thead><tr><th scope="col">Fait</th><th scope="col">Source</th><th scope="col">Statut</th></tr></thead><tbody>{rows}</tbody></table>', sid='sources')

    body += BM.sec('La rubrique et ses prochains volets',
        '<p>La rubrique « Intelligence artificielle et souveraineté » compare l’Union européenne, les États-Unis et la Chine, avec un regard particulier sur la Belgique. Ce volet est le premier publié. Les suivants sont en cours de vérification :</p>'
        '<ul class="ia-next"><li><b>La règle</b> : l’Europe régule-t-elle trop l’IA ?</li><li><b>La puissance</b> : qui tient les clés de l’IA, des minerais aux modèles ?</li>'
        '<li><b>Le travail</b> : l’IA va-t-elle détruire des emplois en Belgique ?</li><li><b>La démocratie</b> : élections, information et plateformes.</li>'
        '<li><b>Idées et interprétations</b> : de Bodin à Zuboff, ce que disent les grands auteurs.</li></ul>'
        '<h3>Comment citer</h3>'
        f'<p class="ia-cite">Au plus Juste (2026). <i>Un État qui utilise l’IA reste-t-il maître de ses décisions ?</i> Rubrique « Intelligence artificielle et souveraineté ». https://auplusjuste.be/ia-souverainete-etat.html (sources relues le {VERIFIE}).</p>'
        '<h3>Journal des corrections</h3>'
        f'<p class="ms-src">{VERIFIE} : une première version, centrée sur deux affaires néerlandaises qui ne relevaient pas de l’IA au sens actuel, a été retirée le jour même. Cette version est recentrée sur l’usage de l’IA par l’État et la souveraineté.</p>'
        '<p class="ms-back"><a href="mesures.html">Ce que donnent les mesures</a> · <a href="__HOME__#methode">Méthode du site</a> · <a href="mailto:contact@auplusjuste.be?subject=IA%20et%20souverainet%C3%A9">Signaler une erreur</a></p>', True)
    return '<main id="top">' + body + '</main>'

def build(read, nav, a11y):
    da = HERE.parent / 'dossiers' / 'da'
    css = (da / 'da.css').read_text(encoding='utf-8') + CSS
    js = a11y + '\n' + (da / 'da.js').read_text(encoding='utf-8')
    title = 'Un État qui utilise l’IA reste-t-il maître de ses décisions ? · Au plus Juste'
    desc = 'IA dans les administrations et souveraineté : usages mesurés, dépendance au cloud non européen, réponses belges, françaises et européennes, règles. Sources officielles.'
    return {'ia-souverainete-etat.html': (page(), title, desc)}, css, js
