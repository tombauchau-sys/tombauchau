# Veille actualité – brouillon du lundi 30 novembre 2026

Rubrique **Questions** uniquement. Période couverte : 23 au 30 novembre 2026 (Europe/Brussels).
Proposition complète au format de `src/actualite/actu.json` : `veille/actu-2026-11-30.json` (rien n’est modifié dans `src/`).

**Base utilisée :** `veille/actu-2026-11-23.json` (branche `veille/2026-11-23`), qui reprend les propositions des 26/10, 02/11, 09/11 et 16/11. **Aucune n’est fusionnée dans `main`** : en ligne, la bande affiche toujours la version du 21/10. Cette branche part de `veille/2026-11-23` : tu peux ne fusionner que les fichiers du 30/11.

Semaine pauvre en sources officielles lisibles : Statbel (anti-robot), Eurostat et le site du Palais royal n’ont pas pu être lus. Les pages de l’ONEM et du Bureau fédéral du Plan, elles, ont été lues.

## 1. Entrées proposées (2 nouvelles, 1 modifiée)

| Date | Type | Thème | Fait | Question liée | Source lue |
|---|---|---|---|---|---|
| 23/11 | presse | finances | Budget : toujours pas d’accord après la 3e audience chez le Roi ; le Premier ministre se donne jusqu’au 31/12, faute de quoi le gouvernement « ne pourra de facto plus gouverner » (communiqué de son cabinet, cité par l’AFP) | `__FINANCES__#f-deficit` | [AFP via La DH, 23/11/2026, 15 h 47](https://www.dhnet.be/dernieres-depeches/2026/11/23/impasse-budgetaire-en-belgique-le-premier-ministre-se-donne-jusqua-la-fin-de-lannee-VRQU3MNTMNBD7AY5GII477YCDI/) |
| ~27/10 (voir § À vérifier) | officiel | emploi | Chômeurs complets indemnisés demandeurs d’emploi : 179 312 en septembre 2026, −38,1 % sur un an (Flandre −22,8 %, Wallonie −45,0 %, Bruxelles −50,5 %) ; 137 130 fins de droit depuis janvier 2026 | `__FICHE__` (Le chômage : que compte vraiment ce chiffre ?) | [ONEM, chiffres fédéraux de septembre 2026](https://www.onem.be/page/chiffres-federaux-des-chomeurs-indemnises-septembre-2026) |
| 10/09 (**modifiée**) | officiel | emploi | Arrêt de la Cour constitutionnelle : la phrase « leur nombre n’est pas publié » est périmée. L’ONEM publie désormais : 87 744 personnes théoriquement concernées (situation au 30 juin), dont 41 043 peuvent de nouveau percevoir des allocations pour une période et 39 481 ont reçu un revenu d’intégration (7 220 en maladie, pension ou décédées) | `__EMPLOI__#decision` | [ONEM, réforme : chiffres](https://www.onem.be/statistiques/reforme-de-la-reglementation-du-chomage-chiffres) ; [ONEM, 03/11/2026](https://www.onem.be/actualites/2026/11/03/page-info-sur-limpact-de-larret-de-la-cour-constitutionnelle-disponible) |

- L’entrée du 23/11 est de type **presse** : elle date un événement en cours. Les déclarations du Palais (« tout en regrettant l’absence de progrès significatifs », le Roi « a encouragé le Premier ministre à persévérer ») ne sont connues que par l’AFP ; le site monarchie.be n’a pas pu être lu. Le montant de « 10 milliards d’euros d’ici 2029 » cité par l’AFP **n’est pas repris** (chiffre de presse).
- L’entrée du 16/11 (communiqué officiel du Palais) est conservée : elle reste la dernière source officielle lue sur le budget.
- Nuance ajoutée dans le texte ONEM : il s’agit d’allocataires, pas de chômeurs au sens du BIT, et la baisse ne dit pas combien de personnes ont retrouvé un emploi (corrélation ≠ causalité). L’ONEM précise lui-même que les chiffres « doivent dès lors être interprétés avec prudence » à cause de l’arrêt de la Cour.

Texte exact : voir le fichier JSON.

## 2. Publications officielles repérées mais NON LUES

| Date | Thème | Publication | Statut |
|---|---|---|---|
| 27/11 | (inflation) | Statbel, indice des prix de novembre 2026 | Page Statbel bloquée (contrôle anti-robot). Lue seulement via la presse ([RTBF/Belga, 27/11](https://www.rtbf.be/article/l-inflation-baisse-legerement-en-belgique-et-s-eleve-a-5-09-en-novembre-11822096)) : inflation 5,09 % (5,26 % en octobre), indice santé lissé 102,25, indice-pivot (102,29) **non dépassé** de justesse. Chiffres non repris, conformément à la règle ; un autre article de presse (De Aandeelhouder, « Inflatie licht afgenomen ») n’a pas été lu |
| 1/12, 14 h | (inflation) | Bureau fédéral du Plan, nouvelles prévisions d’inflation | À venir. Prévision du 03/11 (lue) : inflation moyenne 3,7 % en 2026 et 4,4 % en 2027 ; dépassement de l’indice-pivot attendu en novembre 2026, ce que Statbel (via presse) ne confirme pas. À relire mardi |
| ~mi-nov. | immigration | Eurostat, demandes d’asile d’août 2026 | Toujours non lu |
| 13/11 | finances / emploi | Eurostat, PIB et emploi du 3e trimestre 2026 | Toujours non lu |
| début déc. | emploi | Eurostat, chômage d’octobre 2026 ; ONEM, chiffres fédéraux d’octobre 2026 | À venir (aucune page ONEM « octobre 2026 » trouvée) |

## 3. Entrées à retirer

- **Plus de 4 mois** (avant le 30/07/2026) : aucune dans la proposition (la plus ancienne date du 01/09 ; elle atteindra 4 mois le 01/01/2027).
- Rappel, toujours présentes sur `main` : 21/07 ×2, 03/07, 12/06, 29/05, 01/03 — toutes à retirer lors de la fusion.
- **Remplacement** : le texte de l’entrée du 10/09 (Cour constitutionnelle) est remplacé, voir § 1.

## 4. Réponses de questions à mettre à jour

**Fiche chômage (`src/fiche/fiche-chomage.html`)** — elle cite le premier monitoring :
- l. 344, 360 et 654 : « 55 246 personnes sorties des allocations au 31 mars 2026 ». Chiffre officiel plus récent : **137 130 personnes** ont atteint la fin de leur droit en 2026 jusqu’à septembre (13 976 allocations d’insertion, 123 154 allocations de chômage), source [ONEM, chiffres de septembre 2026](https://www.onem.be/page/chiffres-federaux-des-chomeurs-indemnises-septembre-2026). **Attention** : vérifier que la définition est la même que celle du monitoring de mars (« sorties » vs « fins de droit ») avant de remplacer.
- l. 361 : « 23 322 ont obtenu un revenu d’intégration au premier trimestre 2026 ». Le chiffre de 39 481 (ONEM, au 30 juin) porte sur une **autre population** (les personnes concernées par l’arrêt de la Cour) : **ne pas le substituer**. Le 3e monitoring de l’ONEM (18/09/2026) contient probablement un chiffre comparable plus récent, mais il n’a pas été lu.

**Finances, fiche 09 (`#f-europe`)** : la mise à jour proposée le 23/11 (prévisions d’automne de la Commission) reste à faire.

## À vérifier par Tom

1. **Date de l’entrée ONEM de septembre** : la page n’affiche aucune date de publication. Le 27/10 est **déduit** du nom des fichiers d’images (« 20261027 ») ; c’est pourquoi `date_txt` dit seulement « octobre 2026 ». À confirmer sur la page ou le PDF ONEM (non lu).
2. **Date des chiffres sur l’arrêt de la Cour** (87 744, etc.) : publiés sur une page de statistiques non datée, avec des données « arrêtées au 30 juin ». L’actualité ONEM du 03/11 annonce la page d’information mais ne contient pas ces chiffres. J’ai donc gardé la date de l’arrêt (10/09) pour l’entrée.
3. **Audience du 23/11** : seule source lue, l’AFP. Si le communiqué du Palais est en ligne sur monarchie.be, il peut remplacer la source presse et l’entrée passer en « officiel ».
4. **Inflation de novembre** : à vérifier sur la page Statbel (illisible ici). Aucune question existante ne porte directement sur l’inflation ; à toi de voir si une entrée est utile (lien possible : `__LOGEMENT__#f-acheter`, qui demande de comparer les prix à l’inflation).
5. **Douzièmes provisoires** : aucune source officielle trouvée cette semaine (le document de la Chambre 56K1280/015 trouvé porte sur le budget 2026, pas sur des douzièmes).
6. **Accès bloqués** : Eurostat (5e semaine), Statbel (contrôle anti-robot), monarchie.be (autorisation non accordée pendant l’exécution automatique).
7. **Fusion en attente** : les branches `veille/2026-10-26` à `veille/2026-11-23` ne sont pas dans `main` ; `veille/actu-2026-11-30.json` contient toutes leurs entrées encore valables.
