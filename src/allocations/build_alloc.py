"""Page « Allocations de chômage » : règles et montants de l’ONEM. Montants mensuels = montant journalier × 26 (règle de l’ONEM)."""
import json
from decimal import Decimal
from pathlib import Path
HERE = Path(__file__).resolve().parent

def eur(x):
    e, c = f'{Decimal(str(x)):.2f}'.split('.')
    return (e[:-3] + '&nbsp;' + e[-3:] if len(e) > 3 else e) + ',' + c + '&nbsp;€'

def build(BM, fiches):
    M = json.loads((HERE / 'montants.json').read_text(encoding='utf-8'))
    m26 = lambda j: Decimal(str(j)) * 26
    lien = lambda k, t: f'<a href="{M[k]}" rel="noopener">{t}</a>'
    src = lambda k, t: f'<p class="ms-src">Source : ONEM, {lien(k, t)}.</p>'
    tabs = ''
    for nom, ph in M['cat']:
        tr = ''.join(f'<tr><th scope="row">{p}</th><td data-l="Minimum par mois">{eur(m26(a))}</td><td data-l="Maximum par mois">{eur(m26(b))}</td><td data-l="Par jour">{eur(a)}' + (f' à {eur(b)}' if a != b else '') + '</td></tr>'
                     for p, (a, b) in zip(M['phases'], ph))
        tabs += (f'<h3>{nom}</h3><table class="ms-tab"><thead><tr><th scope="col">Période</th><th scope="col">Minimum par mois</th><th scope="col">Maximum par mois</th><th scope="col">Par jour</th></tr></thead><tbody>{tr}</tbody></table>')
    iso = M['cat'][1][1]
    body = BM.opening('Emploi · Belgique · les règles', 'Allocations de chômage : combien, à quelles conditions, combien de temps&nbsp;?',
                      'Les règles en vigueur depuis le 1<sup>er</sup> mars 2026,', 'd’après l’ONEM',
                      f'En Belgique, l’allocation de chômage vaut 65&nbsp;% du dernier salaire brut pendant trois mois, puis 60&nbsp;%, entre un minimum et un maximum. Elle dure douze mois, prolongés de douze mois au plus selon le passé professionnel. Il faut en principe 312 jours de travail en 36 mois. <br><small>Montants bruts valables à partir du {M["valable"]} · vérifié le {M["verifie"]} · cette page informe ; seul l’ONEM décide d’un droit.</small>')
    body += BM.sec('Quel est le montant des allocations de chômage&nbsp;?',
        '<ul><li><b>Mois 1 à 3</b> : 65&nbsp;% du dernier salaire brut plafonné.</li><li><b>Mois 4 à 12</b> : 60&nbsp;% du dernier salaire brut plafonné ; le plafond baisse à partir du septième mois.</li><li><b>À partir du mois 13</b>, si le droit est prolongé : un forfait, le même quel que soit l’ancien salaire.</li></ul>'
        '<p>Le montant dépend aussi de la situation familiale. L’allocation est payée par jour : l’ONEM verse en moyenne 26 allocations journalières par mois (du lundi au samedi).</p>' + tabs +
        '<p class="ms-src">Cohabitant sans charge de famille, à partir du mois 13 : 42,37&nbsp;€ par jour au lieu de 29,85&nbsp;€ si le passé professionnel est suffisant (31 ans en 2026) ; supplément de 5,65&nbsp;€ par jour si les deux conjoints n’ont droit qu’au forfait de 29,85&nbsp;€. Tableaux pour le chômage complet sans complément d’ancienneté.</p>'
        + f'<p class="ms-src">Sources : ONEM, {lien("src", "barème des montants")} et {lien("t201", "feuille info T201")}.</p>', sid='montant')
    body += BM.sec('Exemple : une personne isolée qui gagnait 2&nbsp;800&nbsp;€ brut',
        f'<ul><li><b>Mois 1 à 3</b> : environ 1&nbsp;820&nbsp;€ brut par mois (65&nbsp;%).</li><li><b>Mois 4 à 12</b> : environ 1&nbsp;680&nbsp;€ brut par mois (60&nbsp;%).</li><li><b>À partir du mois 13</b>, si le droit est prolongé : {eur(m26(iso[3][0]))} brut par mois.</li></ul>'
        '<p class="ms-src">Calcul d’Au plus Juste à partir des règles ci-dessus, pour donner un ordre de grandeur : l’ONEM calcule sur une base journalière, et le montant exact peut différer.</p>', True, 'exemple')
    body += BM.sec('Qui a droit au chômage en Belgique&nbsp;?',
        '<ul><li><b>Avoir assez travaillé</b> : 312 jours de travail salarié ou assimilés au cours des 36 mois qui précèdent la demande, quel que soit l’âge.</li><li><b>Avoir perdu son emploi sans l’avoir voulu</b> : être privé de travail et de rémunération par des circonstances indépendantes de sa volonté.</li></ul>'
        '<p>Certains jours sans travail comptent comme jours assimilés : congés payés, congé de maternité ou chômage temporaire, par exemple. Le travail comme indépendant ne compte pas. La période de 36 mois peut être prolongée dans certains cas, comme la maladie indemnisée ou le crédit-temps.</p>'
        + src('t200', 'feuille info T200'), sid='conditions')
    body += BM.sec('Combien de temps dure le chômage&nbsp;?',
        '<p>Le droit de base est de <b>12 mois</b>. Il s’allonge d’un mois par tranche de 104 jours de passé professionnel, avec un maximum de 12 mois supplémentaires, soit <b>24 mois au plus</b>.</p>'
        '<h3>Et après 55 ans&nbsp;?</h3><p>Le droit n’est pas limité dans le temps si la personne a 55 ans à l’ouverture du droit et prouve un passé professionnel suffisant : 31 ans en 2026, une exigence qui monte jusqu’à 35 ans. D’autres exceptions existent, notamment pour les travailleurs des arts et les travailleurs des ports.</p>'
        f'<h3>Et si le chômage a commencé avant le 1<sup>er</sup> mars 2026&nbsp;?</h3><p>Des règles de transition s’appliquent : la date de fin dépend du parcours. L’ONEM les détaille dans une {lien("avant", "page consacrée à ces situations")}.</p>'
        + src('t202', 'feuille info T202'), True, 'duree')
    body += BM.sec('L’allocation est-elle nette&nbsp;?',
        '<p>Les montants ci-dessus sont bruts. Un précompte professionnel de 10,09&nbsp;% est retenu pour les cohabitants sans charge de famille pendant la première période. Les personnes isolées et les cohabitants avec charge de famille n’y sont en principe pas soumis s’ils n’ont pas d’autre revenu professionnel. Cette retenue est une avance, pas l’impôt final.</p>'
        + src('t201', 'feuille info T201'), sid='net')
    body += BM.sec('Ce que ces règles ne disent pas',
        '<p>Elles ne disent pas combien de personnes sont au chômage : un chômeur au sens des statistiques n’est pas toujours indemnisé, et l’inverse est vrai aussi. Elles ne disent pas non plus si limiter les allocations aide à retrouver un emploi.</p>'
        '<ul><li><a href="__FICHE__">Taux de chômage en Belgique : ce que le chiffre compte vraiment</a></li><li><a href="mesure-allocations-chomage.html">Réduire les allocations fait-il retrouver un emploi plus vite&nbsp;? Ce que disent les études</a></li><li><a href="__GOUV__#g-de-wever">Le gouvernement De Wever, qui a fait adopter la réforme</a></li><li><a href="__THEME_EMPLOI__">Dossier Emploi et inactivité</a></li></ul>'
        '<p class="ms-back"><a href="mailto:contact@auplusjuste.be?subject=Allocations%20de%20ch%C3%B4mage">Signaler une erreur</a></p>', True, 'limites')
    foot = ('\n<footer><div class="meta"><span>Au plus Juste · Allocations de chômage · vérifié le ' + M['verifie'] + '</span><span><a href="__THEME_EMPLOI__">Dossier Emploi →</a></span></div><div class="wm" aria-hidden="true">Au plus Juste</div></footer>\n')
    return ('<main id="top">' + body + '</main>' + foot, 'Allocations de chômage en Belgique · Au plus Juste',
            'Montant des allocations de chômage en Belgique en 2026 : minimum et maximum par mois, conditions, durée de 12 à 24 mois, après 55 ans. Source : ONEM.')
