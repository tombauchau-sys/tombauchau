# Veille actualité – brouillon du lundi 28 décembre 2026

Rubrique **Questions** uniquement. Période couverte : du 21 au 28 décembre 2026 (Europe/Brussels).
Proposition complète au format de `src/actualite/actu.json` : `veille/actu-2026-12-28.json` (rien n’est modifié dans `src/`).

**Base utilisée :** `veille/actu-2026-12-21.json` (branche `veille/2026-12-21`, dont cette branche part). **Aucune proposition depuis le 26/10 n’est fusionnée dans `main`** : en ligne, la bande affiche toujours la version du 21/10.

**En bref :** semaine de fêtes, très peu de publications officielles. Un fait marquant, l’**indice-pivot dépassé en décembre** (annonce Statbel du 23/12), mais la page Statbel reste illisible : l’entrée est en type « presse » et **sans le taux d’inflation**. Je rattrape aussi un fait manqué la semaine passée : le **vote des douzièmes provisoires** pour janvier-mars 2027 (17/12). Seulement **2 nouvelles entrées** : rien d’autre d’officiel et de vérifié cette semaine.

## 1. Entrées proposées (2 nouvelles, 2 corrigées, 1 retirée)

| Date | Type | Thème | Fait | Question liée | Source lue |
|---|---|---|---|---|---|
| 23/12 | presse | inegalites | Statbel publie l’IPC de décembre ; indice-pivot dépassé ; allocations sociales, pensions et traitements publics indexés de 2 % en mars 2027. Taux d’inflation **non repris** | `__INEGALITES__#f-redistribution` | [RTBF, 23/12/2026](https://www.rtbf.be/article/inflation-en-belgique-statbel-annonce-qu-elle-s-eleve-a-5-15-en-decembre-l-indice-pivot-est-depasse-11834161) ; Statbel (page non lisible) |
| 17/12 | presse | finances | La Chambre adopte la première tranche de douzièmes provisoires (janvier, février, mars 2027), majorité sortante contre opposition ; projet approuvé en Conseil des ministres le 20/11 | `__FINANCES__#f-deficit` | [Conseil des ministres, 20/11/2026](https://news.belgium.be/fr/octroi-des-douziemes-provisoires-pour-janvier-fevrier-et-mars-2027) (officiel) ; [BX1, 17/12/2026](https://bx1.be/categories/politique/la-chambre-adopte-la-premiere-tranche-de-douziemes-provisoires-pour-2027/) |
| **corrigée** 17/12 | presse | finances | Article 195 : ajout « le 21 décembre, les cabinets ont commencé à discuter de la liste des articles à réviser ; accord Chambre et Sénat nécessaire ; aucune date d’élection » | inchangée | + [RTBF, 21/12/2026](https://www.rtbf.be/article/revision-de-la-constitution-les-cabinets-ministeriels-federaux-entament-leurs-discussions-ce-lundi-11833206) |
| **corrigée** ONEM octobre | officiel | emploi | Date corrigée : **27/11/2026** au lieu du 20/12 provisoire (dépêche Belga reprenant les chiffres, publiée le 27/11 à 15 h 44 ; chiffres identiques : 177 820, −37,3 %, 140 691 fins de droit) | inchangée | [La Libre/Belga, 27/11/2026](https://www.lalibre.be/dernieres-depeches/2026/11/27/reforme-du-chomage-le-nombre-de-chomeurs-complets-indemnises-a-continue-de-descendre-en-octobre-TCYGTZ24YNFCVBGQD5M4NSQ4IE/) (pour la date seulement) |

Remarques :
- **Inflation de décembre** : quatre médias (RTBF, La Libre, L’Avenir, BX1) donnent le même taux (5,15 %) et la RTBF un indice santé lissé de 102,81 (pivot 102,29), mais Statbel renvoie une page anti-robot et la copie anglaise disponible date de mars 2024. Conformément à la règle, aucun chiffre tiré de la presse n’est repris. Le « 2 % » est le mécanisme légal d’indexation et non une mesure statistique ; à retirer si tu préfères.
- **Douzièmes** : le vote du 17/12 n’est confirmé que par la presse (compte rendu de la Chambre non lu) : type « presse ». Aucun montant n’est cité.
- La copie de la page RTBF sur l’inflation ne donne pas le taux de novembre dans son texte.

## 2. Publications officielles repérées, non lues ou partielles

| Thème | Publication | Statut |
|---|---|---|
| inegalites / climat | Statbel, IPC de décembre 2026 (23/12) | Page bloquée. be.STAT et page des prévisions du Bureau du Plan : lecture refusée par l’outil cette semaine |
| immigration | CGRA, statistiques d’asile de novembre 2026 (publiées le 15/12 selon Brussels Times) | Page CGRA en cache arrêtée à octobre ; chiffres de presse (2 018 demandes en novembre, 22 716 depuis janvier) **non repris** |
| emploi | ONEM, nouveau rapport de suivi des fins de droit (03/12 selon L’Avenir) | Pas trouvé sur le site de l’ONEM. Incohérence dans la presse : « un peu plus d’une personne sur huit » au travail, alors que 19 687 + 1 579 sur 137 130 font 15,5 % |
| finances / emploi | Eurostat (PIB et emploi du 3e trimestre, chômage de novembre) | Non lus (9e semaine) |

## 3. Entrées à retirer

- **Retirée dans la proposition** : 16/11 (Palais, pas d’accord budgétaire), dépassée par les entrées du 12/12 et du 17/12 (option proposée la semaine passée).
- **Plus de 4 mois** (avant le 28/08/2026) : aucune dans la proposition. Le nouveau Code pénal (01/09) atteint 4 mois le 01/01/2027 : **à retirer à la veille du 04/01**.
- Toujours présentes sur `main` et à retirer à la fusion : 21/07 ×2, 03/07, 12/06, 29/05, 01/03.

## 4. Réponses de questions à mettre à jour

- `#f-redistribution` (inégalités) : rien de périmé ; si la fiche mentionne l’indexation, on peut préciser « prochaine indexation : mars 2027 » une fois Statbel lu.
- Rien de périmé repéré par ailleurs cette semaine (pas de nouvelle donnée officielle lue).
- Reste à faire (signalé le 14/12) : repérer les formulations qui présentent le gouvernement comme en plein exercice.

## À vérifier par Tom

1. **Inflation de décembre** sur statbel.fgov.be (5,15 % ? indice santé lissé 102,81 ?). Si confirmé, l’entrée du 23/12 peut passer en « officiel » avec le taux.
2. **Mention « 2 % »** dans l’entrée du 23/12 : garder (mécanisme légal) ou retirer ?
3. **Douzièmes** : confirmer le vote du 17/12 dans le compte rendu de la Chambre ; une deuxième tranche (avril-juin) sera nécessaire sans budget.
4. **Article 195** : liste des articles, vote des deux Chambres, date des élections : rien de fixé à ce jour.
5. **CGRA novembre** et **rapport ONEM du 03/12** : retrouver les publications originales avant toute entrée.
6. **Accès bloqués** : Eurostat (9e semaine), Statbel.
7. **Fusion en attente** : `veille/actu-2026-12-28.json` reprend toutes les entrées encore valables des branches `veille/2026-10-26` à `veille/2026-12-21`.

## Sources consultées cette semaine

- [RTBF, inflation de décembre, 23/12/2026](https://www.rtbf.be/article/inflation-en-belgique-statbel-annonce-qu-elle-s-eleve-a-5-15-en-decembre-l-indice-pivot-est-depasse-11834161)
- [RTBF, révision de la Constitution, 21/12/2026](https://www.rtbf.be/article/revision-de-la-constitution-les-cabinets-ministeriels-federaux-entament-leurs-discussions-ce-lundi-11833206)
- [Conseil des ministres, douzièmes provisoires, 20/11/2026](https://news.belgium.be/fr/octroi-des-douziemes-provisoires-pour-janvier-fevrier-et-mars-2027)
- [BX1, douzièmes adoptés, 17/12/2026](https://bx1.be/categories/politique/la-chambre-adopte-la-premiere-tranche-de-douziemes-provisoires-pour-2027/)
- [La Libre/Belga, chômage d’octobre, 27/11/2026](https://www.lalibre.be/dernieres-depeches/2026/11/27/reforme-du-chomage-le-nombre-de-chomeurs-complets-indemnises-a-continue-de-descendre-en-octobre-TCYGTZ24YNFCVBGQD5M4NSQ4IE/)
- [ONEM, réforme du chômage : chiffres](https://www.onem.be/index.php/statistiques/reforme-de-la-reglementation-du-chomage-chiffres)
- [L’Avenir, rapport ONEM, 03/12/2026](https://www.lavenir.net/actu/belgique/2026/12/03/une-personne-sur-huit-exclue-du-chomage-a-retrouve-de-lemploi-mais-un-sur-trois-a-disparu-des-radars-selon-lonem-GDMXQTVGNFB5JDGGQA4RCLBQNE/)
- [Brussels Times, asile, 15/12/2026](https://www.brusselstimes.com/2451486/asylum-applications-set-to-reach-their-lowest-level-in-five-years)
- [CGRA, archive des actualités](https://www.cgrs.be/en/news/archive) (copie en cache, arrêtée à octobre)
- Statbel, page IPC : non lisible.
