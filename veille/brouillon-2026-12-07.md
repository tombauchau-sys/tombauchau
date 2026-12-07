# Veille actualité – brouillon du lundi 7 décembre 2026

Rubrique **Questions** uniquement. Période couverte : 30 novembre au 7 décembre 2026 (Europe/Brussels).
Proposition complète au format de `src/actualite/actu.json` : `veille/actu-2026-12-07.json` (rien n’est modifié dans `src/`).

**Base utilisée :** `veille/actu-2026-11-30.json` (branche `veille/2026-11-30`), qui reprend toutes les propositions depuis le 26/10. **Aucune n’est fusionnée dans `main`** : en ligne, la bande affiche toujours la version du 21/10. Cette branche part de `veille/2026-11-30` : tu peux ne fusionner que les fichiers du 07/12.

Une seule source officielle nouvelle a pu être lue cette semaine : le Bureau fédéral du Plan. Eurostat n’a toujours pas pu être lu (6e semaine) ; Statbel n’a pas été tenté (anti-robot les semaines précédentes).

## 1. Entrées proposées (3 nouvelles, 1 retirée car remplacée)

| Date | Type | Thème | Fait | Question liée | Source lue |
|---|---|---|---|---|---|
| 01/12 | officiel | inegalites | Prévisions d’inflation : 3,7 % en 2026, 4,0 % en 2027 (4,4 % prévus le mois précédent). Indice-pivot (102,29) dépassé en décembre 2026 selon la prévision → allocations sociales et traitements publics indexés en mars 2027 ; dépassement suivant attendu en mars 2027 | `__INEGALITES__#f-redistribution` (Que changent impôts et allocations ?) | [Bureau fédéral du Plan, 01/12/2026](https://www.plan.be/fr/donn%C3%A9es/indice-des-prix-la-consommation-previsions) |
| 03/12 | presse | finances | La Chambre adopte (majorité contre opposition) le 2e ajustement du budget des dépenses 2026, surtout consacré à l’aide aux CPAS face à la réforme du chômage | `__EMPLOI__#decision` (Que peuvent faire les pouvoirs publics ?) | [Belga via La Libre, 03/12/2026, 21 h 48](https://www.lalibre.be/belgique/politique-belge/2026/12/03/budget-federal-la-chambre-approuve-le-deuxieme-ajustement-du-budget-des-depenses-2026-H4BHIFBUOVFC3BTEY5MF6QDYKI/) |
| 06/12 | presse | finances | Budget pluriannuel : le Premier ministre réunit les présidents des cinq partis de la majorité en conclave à partir du lundi 7/12 à 14 h ; seule échéance : 31/12 | `__FINANCES__#f-deficit` | [RTBF, 06/12/2026](https://www.rtbf.be/article/un-conclave-pour-trouver-un-budget-et-sauver-le-gouvernement-bart-de-wever-et-les-presidents-de-partis-en-reunion-de-la-derniere-chance-des-lundi-11825994) |

Remarques :
- **Inflation** : c’est une prévision, pas un constat ; le texte le dit. Le Bureau du Plan indique que les observations vont jusqu’à novembre 2026 (Statbel) ; son tableau donne pour novembre une inflation de 5,09 % et un indice santé lissé de 102,25. Je ne l’ai **pas** mis dans l’entrée, car je n’ai pas pu confirmer sur la page quelles lignes sont observées (code couleur non lisible) ni lire Statbel.
- La précision « indexation de 2 % » ne figure que dans la presse (Paris Match/Belga) : **non reprise**.
- **Ajustement budgétaire** : la presse cite trois montants (300 millions prévus pour les CPAS, quelque 210 millions supplémentaires, coût total d’environ 500 millions, indexation comprise) et « +14 % » pour les revenus d’intégration (d’après le SPP Intégration sociale). **Aucun n’est repris** : le document parlementaire n’a pas été lu (voir À vérifier). Les documents Chambre trouvés (DOC 56 1470/006 et /009) portent sur le **premier** ajustement (juin 2026), pas sur celui-ci.
- **Conclave** : c’est un événement en cours (type presse). L’entrée du 23/11 (même échéance du 31/12) est **retirée** au profit de celle-ci ; l’entrée officielle du 16/11 (communiqué du Palais) est gardée. Des titres de presse évoquent « 10 milliards » ou « 7,7 milliards » à trouver d’ici 2029 : chiffres contradictoires, **non repris**.

Texte exact : voir le fichier JSON.

## 2. Publications officielles repérées mais NON LUES

| Date | Thème | Publication | Statut |
|---|---|---|---|
| 16/11 | immigration | Eurostat, demandes d’asile d’août 2026 (`ddn-20261116-1`) | Page Eurostat non lue (autorisation non accordée pendant l’exécution automatique). Relayée par kurzy.cz et The Brussels Times du 16/11 : 34 835 premières demandes dans l’UE, −33 % sur un an, +2 % sur juillet ; Belgique 14 premières demandes pour 100 000 habitants. **Non repris**. Attention : Eurostat signale un changement de méthode depuis juillet 2026 (demandes « registered » au lieu de « lodged »), qui limite la comparaison avec 2025 |
| fin nov./déc. | emploi | ONEM, chiffres fédéraux d’octobre 2026 | Aucune page trouvée (dernière : septembre 2026) |
| début déc. | emploi | Eurostat, chômage d’octobre 2026 ; PIB et emploi du 3e trimestre (estimation détaillée) | Non trouvés / non lus |
| 27/11 | (inflation) | Statbel, indice des prix de novembre | Toujours non lu sur Statbel ; voir remarque inflation ci-dessus |
| mi-déc. | finances | BNB, projections économiques de décembre | À venir |

## 3. Entrées à retirer

- **Plus de 4 mois** (avant le 07/08/2026) : aucune dans la proposition. La plus ancienne (01/09, nouveau Code pénal) atteindra 4 mois le 01/01/2027.
- Toujours présentes sur `main` et à retirer à la fusion : 21/07 ×2, 03/07, 12/06, 29/05, 01/03.
- **Remplacée** : 23/11 (presse, budget) → entrée du 06/12.

## 4. Réponses de questions à mettre à jour

Aucune réponse devenue périmée par les faits **officiels** lus cette semaine (aucune page ne cite de prévision d’inflation du Bureau du Plan).
Restent en attente des semaines précédentes : fiche chômage (55 246 sorties au 31/03 → 137 130 fins de droit jusqu’en septembre, à confirmer : définition) et Finances fiche 09 `#f-europe` (prévisions d’automne de la Commission).

## À vérifier par Tom

1. **Ajustement du 3/12** : chercher le document de la Chambre (« deuxième ajustement du budget général des dépenses pour l’année budgétaire 2026 », numéro DOC non trouvé) et le compte rendu de la plénière du 03/12 ; si trouvé, l’entrée peut passer en « officiel », avec les montants du document.
2. **Date de l’article RTBF** : la page n’affiche qu’un « il y a 5 heures » ; le 06/12 est **déduit** de la copie lue. Reuters (via US News) date l’annonce du conclave au 05/12 (non lu). À ajuster si besoin.
3. **Issue du conclave** : il commence aujourd’hui à 14 h ; à mettre à jour selon le résultat (communiqué officiel du Premier ministre de préférence).
4. **Choix du thème « inegalites »** pour l’inflation : aucune question ne porte directement sur l’inflation ; j’ai lié l’entrée à la question sur les allocations (indexation). Alternative : `__LOGEMENT__#f-acheter` ou ne pas publier.
5. **Asile, août 2026** : lisible sur Eurostat depuis ton navigateur ; si confirmé, entrée possible pour `__IMMIGRATION__#f-asile`, avec la mise en garde méthodologique.
6. **Accès bloqués** : Eurostat (6e semaine), Statbel.
7. **Fusion en attente** : les branches `veille/2026-10-26` à `veille/2026-11-30` ne sont pas dans `main` ; `veille/actu-2026-12-07.json` contient toutes leurs entrées encore valables.
