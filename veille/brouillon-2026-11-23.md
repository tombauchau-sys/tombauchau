# Veille actualité – brouillon du lundi 23 novembre 2026

Rubrique **Questions** uniquement. Période couverte : 16 au 23 novembre 2026 (Europe/Brussels), recherche faite le 23/11 vers 9 h, donc **avant** le kern (9 h 30) et l’audience du Premier ministre chez le Roi (11 h 30).
Proposition complète au format de `src/actualite/actu.json` : `veille/actu-2026-11-23.json` (rien n’est modifié dans `src/`).

**Base utilisée :** `veille/actu-2026-11-16.json` (branche `veille/2026-11-16`), qui reprend les propositions des 26/10, 02/11 et 09/11. **Aucune n’est fusionnée dans `main`.** Cette branche part de `veille/2026-11-16` : tu peux ne fusionner que le fichier du 23/11.

Bonne nouvelle : cette semaine, deux pages officielles ont pu être lues (Commission européenne, Palais royal). Les pages Eurostat restent bloquées.

## 1. Entrées proposées (2)

| Date | Type | Thème | Fait | Question liée | Sources lues |
|---|---|---|---|---|---|
| 17/11 | officiel | finances | Prévisions d’automne de la Commission : déficit belge 5,2 % du PIB en 2026, 5,5 % en 2027, 5,7 % en 2028 ; dette 111,2 % fin 2026, puis 113,4 % et 115,8 %. 2027-2028 à politique inchangée (pas de budget fédéral 2027) | `__FINANCES__#f-europe` | [Commission, page Belgique (datée du 17/11/2026)](https://economy-finance.ec.europa.eu/economic-surveillance-eu-member-states/country-pages-including-country-reports/belgium/economic-forecast-belgium_en) ; [rapport complet IP 348, PDF](https://economy-finance.ec.europa.eu/document/download/e6bb4d2e-5c46-44e6-a716-6624a57494f3_en?filename=ip348_en.pdf) (section Belgique p. 108-109 et tableau 1) |
| 16/11 | officiel | finances | Audience au Palais : pas d’accord sur le budget ; le Roi invite le Premier ministre à poursuivre « dans les meilleurs délais » ; nouveau rapport le 23/11 | `__FINANCES__#f-deficit` | [Palais royal, communiqué du 16/11/2026](https://www.monarchie.be/en/node/27306) |

- L’entrée du 16/11 (officielle) **remplace** l’entrée presse du 15/11 (kern sans accord).
- Autres chiffres de la Commission pour la Belgique (non repris dans l’entrée, disponibles si utiles) : croissance 0,7 % (2026), 0,8 % (2027), 1,2 % (2028) ; chômage 6,4 / 6,5 / 6,3 % ; inflation (IPCH) 3,6 / 3,2 / 2,5 %. Union : déficit 3,6 / 3,7 / 3,8 % ; zone euro 3,5 / 3,6 / 3,8 %.
- Contexte presse, non repris : selon [L’Avenir (Belga), 22/11, 18 h 23](https://www.lavenir.net/actu/belgique/politique/2026/11/22/budget-federal-bart-de-wever-convoque-un-kern-lundi-avant-son-audience-chez-le-roi-philippe-les-negociations-toujours-dans-limpasse-FLIJYFU7V5COVJKKXJ5NGLP7QM/), entretien de trois heures De Wever–Rousseau le 20/11, kern convoqué le 23/11 à 9 h 30, audience au Palais à 11 h 30 ; un article lié (non lu) mentionne l’adoption par le gouvernement d’une première tranche de douzièmes provisoires le 20/11.

Texte exact : voir le fichier JSON.

## 2. Publications officielles repérées mais NON LUES

| Date | Thème | Publication | Statut |
|---|---|---|---|
| ~16/11 | immigration | Eurostat, demandes d’asile d’août 2026 | Page Eurostat non lue. Seul un relais de presse lu ([Brussels Times, 16/11](https://www.brusselstimes.com/2409138/eu-asylum-applications-drop-33-year-on-year-but-afghanistan-leads-surge)) : chiffres non repris, conformément à la règle |
| 19 et 20/11 | ? | Eurostat, articles `ddn-20261119-1` et `ddn-20261120-2` | Titre et contenu inconnus (accès refusé) |
| 13/11 | finances / emploi | Eurostat, PIB et emploi 3e trimestre 2026 (`2-13112026-ap`) | Redirection vers sorry.ec.europa.eu |
| 30/10 | emploi | Eurostat, chômage de septembre 2026 | Toujours non lu |
| ~27/11 | — | Statbel, inflation de novembre | À venir |
| début déc. | emploi | Eurostat, chômage d’octobre 2026 | À venir |

## 3. Entrées à retirer

- **Remplacée** : entrée presse du 15/11 (kern sans accord), par celle du 16/11.
- **Plus de 4 mois** : aucune nouvelle (la plus ancienne de la proposition date du 01/09).
- Rappel, toujours présentes sur `main` : 21/07 ×2, 03/07, 12/06, 29/05, 01/03.

## 4. Réponses de questions à mettre à jour

**Finances, fiche 09 « Sous surveillance européenne » (`#f-europe`)** — le site cite encore les prévisions de **printemps** :

- Tableau, ligne « 3 juillet 2026 » : « Prévisions de la Commission : déficit de 5,2 % en 2026 et 5,4 % en 2027 ; dette de 110,5 % puis 112,8 % du PIB. » Cette ligne décrit le document du Conseil de juillet : elle peut rester, mais il faudrait ajouter sous le tableau : « Prévisions d’automne 2026 (17 novembre 2026) : déficit de 5,2 % en 2026, 5,5 % en 2027 et 5,7 % en 2028 ; dette de 111,2 %, 113,4 % puis 115,8 % du PIB ; 2027 et 2028 à politique inchangée, faute de budget fédéral. » Source : page Belgique de la Commission ci-dessus.
- Note de source : « Les prévisions sont celles de la Commission au printemps 2026 » → à compléter par la mention de l’automne.
- Encadré « piège ! » : « … ce que les prévisions de la Commission ne montrent pas avant 2027 ». Avec les prévisions d’automne, le déficit ne repasse sous 3 % à aucun horizon publié (jusqu’en 2028). Proposition : « … ce que les prévisions d’automne 2026 de la Commission ne montrent pas d’ici 2028, à politique inchangée. »

**Emploi** : la réponse cite 6,2 % de chômage en 2025 (donnée annuelle Eurostat) : toujours valable. La prévision de 6,4 % pour 2026 est une prévision, pas un résultat : ne pas la substituer.

## À vérifier par Tom

1. **Audience au Palais du 23/11 (11 h 30)** : son issue n’était pas connue lors de la recherche. Si un communiqué du Palais paraît aujourd’hui, il peut remplacer l’entrée du 16/11.
2. **Date des prévisions** : la page Belgique de la Commission affiche « 17 November 2026 » sans dire explicitement qu’il s’agit de la date de publication ; la VRT (17/11, 12 h 43) confirme la parution ce jour-là. Le PDF n’indique que « November 2026 ».
3. **Comparaison printemps / automne** : la VRT écrit que la Commission prévoyait 5,4 % pour 2027 au printemps, ce qui concorde avec la fiche 09. Je n’ai pas lu le communiqué général de la Commission sur les prévisions d’automne.
4. **Douzièmes provisoires** : adoption par le gouvernement le 20/11 connue seulement par un titre d’article lié non lu ; aucune trace vérifiée à la Chambre. Non repris.
5. **Accès bloqués** : Eurostat (`ec.europa.eu/eurostat/...`) refusé pour la 4e semaine (sauf une page de tableau de bord sans chiffres belges). Statbel et BNB non tentés cette semaine.
6. **Fusion en attente** : les branches `veille/2026-10-26`, `-11-02`, `-11-09` et `-11-16` ne sont pas dans `main` ; `veille/actu-2026-11-23.json` contient toutes leurs entrées encore valables.
