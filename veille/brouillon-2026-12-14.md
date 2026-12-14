# Veille actualité – brouillon du lundi 14 décembre 2026

Rubrique **Questions** uniquement. Période couverte : du 7 au 14 décembre 2026 (Europe/Brussels).
Proposition complète au format de `src/actualite/actu.json` : `veille/actu-2026-12-14.json` (rien n’est modifié dans `src/`).

**Base utilisée :** `veille/actu-2026-12-07.json` (branche `veille/2026-12-07`), qui reprend toutes les propositions depuis le 26/10. **Aucune n’est fusionnée dans `main`** : en ligne, la bande affiche toujours la version du 21/10. Cette branche part de `veille/2026-12-07`.

**En bref :** un seul fait majeur cette semaine, et il n’a pas de source officielle lue directement : la **démission du gouvernement fédéral, acceptée par le Roi le 12/12**. Aucune nouvelle publication statistique officielle n’a pu être confirmée (les projections de décembre de la BNB ne sont pas encore parues ; Eurostat reste illisible, 7e semaine).

## 1. Entrées proposées (1 nouvelle, 1 retirée car remplacée)

| Date | Type | Thème | Fait | Question liée | Source lue |
|---|---|---|---|---|---|
| 12/12 | presse | finances | Faute d’accord sur le budget pluriannuel, le Premier ministre remet la démission du gouvernement ; selon le communiqué du Palais cité par la presse, le Roi l’accepte et charge le gouvernement d’expédier les affaires courantes. Aucune consultation annoncée ; la Chambre se réunit mardi 15/12, seule à pouvoir voter sa dissolution | `__FINANCES__#f-deficit` (Qui dépense plus qu’il ne perçoit ?) | [L’Avenir (Belga), 12/12/2026](https://www.lavenir.net/actu/belgique/politique/2026/12/12/crise-gouvernementale-en-belgique-le-roi-philippe-a-accepte-la-demission-du-premier-ministre-bart-de-wever-ROTP2CBASFAZRKH2D7KR43X65E/) |

Remarques :
- Type « presse » car le communiqué du Palais n’a **pas** été lu à la source (monarchie.be non trouvé par la recherche). Le texte du communiqué est reproduit à l’identique par L’Avenir et BX1 : « Le premier ministre lui a remis la démission de son gouvernement suite à l’échec des négociations budgétaires. » et « Le Roi a accepté cette démission et chargé le gouvernement d’expédier les affaires courantes ». Faits concordants dans La Libre (12/12, 11 h 05, mis à jour 23 h 22), BX1 et Toute l’Europe.
- **Montants non repris** : la presse cite « 10 milliards » d’efforts d’ici 2029 (« convenus en juillet » selon La Libre), un désaccord restant de « un peu moins d’un milliard » et « peut-être 15 ou 20 » milliards (déclarations du président du MR). Ce sont des déclarations politiques sans document officiel : **non repris**.
- Pas de nom de parti « responsable » dans l’entrée : les récits divergent selon les sources (Vooruit et/ou MR cités), et ce n’est pas un fait vérifiable.
- **Retirée** : l’entrée du 06/12 (annonce du conclave), dépassée. L’entrée officielle du 16/11 (communiqué du Palais) est gardée comme jalon ; tu peux aussi la retirer.

## 2. Publications officielles repérées, lues partiellement ou non lues

| Thème | Publication | Statut |
|---|---|---|
| inflation (lié à `__INEGALITES__#f-redistribution` ou `__CLIMAT__#f-facture`) | Statbel, IPC de novembre 2026 | Le **tableau Statbel (be.STAT) lu** donne l’inflation par groupe de dépenses, sans le total : « Logement, eau, gaz, électricité et autres combustibles » **+16,54 %** sur un an en novembre (14,15 % en octobre) ; alimentation −0,15 % ; transports +4,94 % ([be.STAT, PDF](https://bestat.statbel.fgov.be/bestat/api/views/f75eb642-c826-46b2-b0e6-6eba637d2a1e/result/PDF)). Date de publication non affichée. Le total (5,09 % en novembre, 5,26 % en octobre) et l’indice santé lissé (102,25) viennent d’un blog qui cite Statbel : **non confirmés à la source**, non repris |
| finances | BNB, projections de décembre 2026 | **Pas encore publiées** au 14/12 (la page BNB annonce « décembre 2026 » sans date). Dernières en vigueur : juin 2026 (déficit −5,3 % du PIB en 2026, dette 111,3 %) |
| finances / emploi | Eurostat, PIB et emploi du 3e trimestre (estimation du 07/12 selon la presse : +0,4 % dans la zone euro) | Page Eurostat non lisible (redirection « sorry »), relais kurzy.cz en erreur. Chiffres belges **non lus** |
| emploi | ONEM, chiffres fédéraux d’octobre et de novembre 2026 | Aucune page trouvée ; dernière : septembre 2026 (déjà dans la proposition, entrée du 27/10) |
| emploi | Eurostat, chômage d’octobre 2026 (publié le 02/12 selon la presse : 6,6 % zone euro) | Non lu ; valeur belge inconnue |

## 3. Entrées à retirer

- **Plus de 4 mois** (avant le 14/08/2026) : aucune dans la proposition. La plus ancienne (01/09, nouveau Code pénal) atteindra 4 mois le 01/01/2027 : à retirer à la veille du 04/01.
- Toujours présentes sur `main` et à retirer à la fusion : 21/07 ×2, 03/07, 12/06, 29/05, 01/03.
- **Remplacée** : 06/12 (presse, conclave) → entrée du 12/12.

## 4. Réponses de questions à mettre à jour

- **Aucune réponse chiffrée devenue périmée** par un fait officiel lu cette semaine.
- **Texte à surveiller** : toute page qui présente le gouvernement fédéral comme en plein exercice (réformes « annoncées », budget « en préparation ») devient inexacte depuis le 12/12 : le gouvernement est en affaires courantes. Les réformes déjà votées (chômage, pensions, Code pénal) ne sont pas touchées ; celles qui attendaient le budget ou une loi peuvent l’être. Je n’ai **pas** relu chaque page pour repérer ces formulations : à faire par Tom ou lors d’une prochaine veille.
- Restent en attente des semaines précédentes : fiche chômage (définition des 137 130 fins de droit jusqu’en septembre ; l’ONEM précise que ces chiffres « doivent être interprétés avec prudence » après l’arrêt du 10/09) et Finances fiche 09 `#f-europe`.

## À vérifier par Tom

1. **Communiqué du Palais du 12/12** : le chercher sur monarchie.be. S’il est trouvé, l’entrée peut passer en « officiel » avec ce lien (comme celle du 16/11).
2. **Séance de la Chambre du 15/12** : dissolution votée ou non, désignation éventuelle d’un informateur ou d’un médiateur par le Roi. L’entrée devra être complétée ou remplacée selon l’issue.
3. **Douzièmes provisoires pour 2027** : sans budget, l’État fonctionne par douzièmes provisoires votés par la Chambre ; aucune page lue cette semaine ne le précise. Un article VRT du 05/11 (non lu) en parlait déjà.
4. **Démission de novembre** : Toute l’Europe rappelle qu’une première démission, début novembre, avait été refusée par le Roi. Les entrées des branches de novembre en tiennent-elles compte ? (Non relu.)
5. **Inflation de novembre** : vérifier sur statbel.fgov.be (5,09 % ? indice santé lissé 102,25 ?). Si confirmé, une entrée officielle est possible ; je propose `__INEGALITES__#f-redistribution` (indexation) ou `__CLIMAT__#f-facture` (énergie : groupe logement-énergie +16,54 %).
6. **Projections BNB de décembre** : à surveiller (habituellement mi-décembre) ; elles mettront à jour déficit, dette et chômage prévus.
7. **Accès bloqués** : Eurostat (7e semaine), calendrier BNB, Statbel (pages principales).
8. **Fusion en attente** : les branches `veille/2026-10-26` à `veille/2026-12-07` ne sont pas dans `main` ; `veille/actu-2026-12-14.json` contient toutes leurs entrées encore valables.

## Sources consultées cette semaine

- [L’Avenir, 12/12/2026](https://www.lavenir.net/actu/belgique/politique/2026/12/12/crise-gouvernementale-en-belgique-le-roi-philippe-a-accepte-la-demission-du-premier-ministre-bart-de-wever-ROTP2CBASFAZRKH2D7KR43X65E/)
- [La Libre, 12/12/2026](https://www.lalibre.be/belgique/politique-belge/2026/12/12/crise-gouvernementale-bart-de-wever-remet-la-demission-du-gouvernement-au-roi-YIIAO7LJ4JHDLNJP5D4CVUZGLA/)
- [BX1, 12/12/2026](https://bx1.be/categories/politique/crise-au-federal-bart-de-wever-va-remettre-la-demission-du-gouvernement-au-roi/)
- [Toute l’Europe, 12/12/2026](https://www.touteleurope.eu/vie-politique-des-etats-membres/belgique-le-roi-accepte-la-demission-du-premier-ministre-bart-de-wever-sur-fond-de-crise-budgetaire/)
- [BNB, projections macroéconomiques](https://www.nbb.be/fr/publications-et-recherche/publications/publications-economiques-et-financieres/projections)
- [Statbel be.STAT, IPC par groupe COICOP](https://bestat.statbel.fgov.be/bestat/api/views/f75eb642-c826-46b2-b0e6-6eba637d2a1e/result/PDF)
- [ONEM, chiffres de la réforme](https://www.onem.be/index.php/statistiques/reforme-de-la-reglementation-du-chomage-chiffres) ; [ONEM, septembre 2026](https://www.onem.be/page/chiffres-federaux-des-chomeurs-indemnises-septembre-2026)
