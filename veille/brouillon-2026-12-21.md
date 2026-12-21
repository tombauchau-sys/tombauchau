# Veille actualité – brouillon du lundi 21 décembre 2026

Rubrique **Questions** uniquement. Période couverte : du 14 au 21 décembre 2026 (Europe/Brussels).
Proposition complète au format de `src/actualite/actu.json` : `veille/actu-2026-12-21.json` (rien n’est modifié dans `src/`).

**Base utilisée :** `veille/actu-2026-12-14.json` (branche `veille/2026-12-14`), qui reprend toutes les propositions depuis le 26/10. **Aucune n’est fusionnée dans `main`** : en ligne, la bande affiche toujours la version du 21/10. Cette branche part de `veille/2026-12-14`.

**En bref :** une publication officielle majeure, les **projections de décembre de la BNB (18/12)**, et les **chiffres ONEM d’octobre**. Côté politique, le gouvernement en affaires courantes engage la voie de la révision de la Constitution (article 195) pour aller aux élections ; aucune date n’est fixée.

## 1. Entrées proposées (4 nouvelles, 1 remplacée)

| Date | Type | Thème | Fait | Question liée | Source lue |
|---|---|---|---|---|---|
| 18/12 | officiel | finances | BNB : sans nouvelles mesures, déficit public de **4,7 %** du PIB en 2026, 5,1 % en 2027, 5,8 % en 2028, 6,4 % en 2029 ; dette de 109,3 % à 117,0 %. Aucune mesure fédérale d’assainissement comptée à partir de 2027 | `__FINANCES__#f-deficit` | [BNB, page des projections](https://www.nbb.be/fr/publications-et-recherche/publications/publications-economiques-et-financieres/projections) ; [Revue économique, décembre 2026 (PDF)](https://www.nbb.be/doc/ts/publications/economicreview/2026/ecorevi2026_h11.pdf) |
| 18/12 | officiel | emploi | BNB : croissance de **0,8 %** en 2026, 0,9 % en 2027, 1,1 % en 2028, 1,2 % en 2029 ; quelque 100 000 emplois créés entre 2026 et 2029 ; chômage entre 6,2 et 6,3 % ; inflation de 3,7 % en 2026 et 3,8 % en 2027 | `__EMPLOI__#f-emploi` | idem |
| 20/12 (*) | officiel | emploi | ONEM : **177 820** chômeurs complets indemnisés demandeurs d’emploi en octobre 2026, −37,3 % sur un an (Flandre −21,3 %, Wallonie −44,5 %, Bruxelles −49,9 %) ; 140 691 fins de droit cumulées en 2026 | `__FICHE__` | [ONEM, octobre 2026](https://www.onem.be/index.php/page/chiffres-federaux-des-chomeurs-indemnises-octobre-2026) |
| 17/12 | presse | finances | Le Premier ministre annonce à la Chambre la voie de l’article 195 (déclaration de révision de la Constitution, qui dissout les Chambres) ; aucune date d’élection fixée | `__FINANCES__#f-deficit` | [RTBF, 18/12/2026](https://www.rtbf.be/article/crise-gouvernementale-demission-refuse-conclave-rate-demission-accepte-et-le-flou-comment-en-est-on-arrive-la-11831790) |

(*) **Date de publication de l’ONEM non affichée** sur la page. Les noms de fichiers d’images portent le 27/11/2026, ce qui suggère une mise en ligne fin novembre, mais ce n’est qu’un indice. J’ai mis provisoirement le 20/12 (date de la copie lue) et « décembre 2026 » en `date_txt` : à corriger si tu trouves la vraie date.

Remarques :
- **BNB, ce qui a été lu mot à mot** : la page française des projections (tableau complet 2025-2029, date du 18/12/2026, date de finalisation 30/11/2026, phrase « En l’absence de mesures d’assainissement budgétaire supplémentaires, le déficit public continuerait de se creuser pour atteindre 6,4 % du PIB en 2029 »). Dans le PDF, la phrase « No additional federal consolidation measures from 2027 onwards have thus been factored in » a été lue ; le tableau des finances publiques du PDF, lui, n’a pas été lu en entier (chiffres identiques à la page française).
- **Une page BNB trompeuse** : l’« actualité » « Croissance modérée et déficit persistant… » (nbb.be/fr/actualites-et-evenements/…) renvoie en fait aux projections de **décembre 2025**. Ne pas l’utiliser comme source.
- **Chômage BNB** : la page française parle de « population active, 15-64 ans, données brutes » ; le PDF parle de demandeurs d’emploi en pourcentage de la population active, et ailleurs de taux « harmonisé ». Les définitions ne coïncident pas : d’où la formulation prudente « autour de 6,2 à 6,3 % » sans nommer la mesure. Ce chiffre n’est **pas comparable** au 5,9 % d’Eurostat (août) déjà dans la bande.
- **Montants politiques non repris** : aucun montant d’effort budgétaire cité par la presse n’est repris.
- Pas de nom de parti dans l’entrée du 17/12 ; type « presse » car le compte rendu de la Chambre n’a pas été lu.

## 2. Publications officielles repérées, non lues ou partielles

| Thème | Publication | Statut |
|---|---|---|
| inegalites / climat | Statbel, IPC de novembre 2026 | Page Statbel bloquée (vérification « humaine »). Le 5,09 % cité par la presse reste **non confirmé** à la source. IPC de décembre attendu fin décembre |
| finances / emploi | Eurostat, PIB et emploi du 3e trimestre, chômage de novembre | Non lus (Eurostat illisible, 8e semaine) |
| emploi | ONEM, chiffres de novembre 2026 | Pas de page trouvée |

## 3. Entrées à retirer

- **Remplacée** : 27/10 (ONEM, septembre : 179 312) → entrée ONEM d’octobre.
- **Plus de 4 mois** (avant le 21/08/2026) : aucune dans la proposition. Le nouveau Code pénal (01/09) atteindra 4 mois le 01/01/2027 : à retirer à la veille du 04/01.
- Toujours présentes sur `main` et à retirer à la fusion : 21/07 ×2, 03/07, 12/06, 29/05, 01/03.
- Option : l’entrée du 16/11 (Palais, pas d’accord budgétaire) peut maintenant être retirée, les entrées du 12/12 et du 17/12 la dépassent.

## 4. Réponses de questions à mettre à jour

- **Aucune page de faits ne cite les projections BNB** (recherche faite dans `src/dossiers/` et l’accueil) : rien de périmé de ce côté. Si Tom souhaite ajouter une prévision à `#f-deficit` ou `#f-dette`, les chiffres officiels à jour sont ceux du tableau ci-dessus (BNB, 18/12/2026), avec la mise en garde : « à politique inchangée, sans mesure fédérale à partir de 2027 ».
- **Fiche chômage** : si elle cite le nombre de chômeurs indemnisés de septembre (179 312), il peut passer à **177 820 (octobre 2026, −37,3 % sur un an)** ; et les fins de droit cumulées de 137 130 (jusqu’en septembre) à **140 691 (2026)**. Le chiffre de septembre n’a pas été retrouvé dans `src/dossiers/` : à vérifier dans la fiche elle-même.
- Reste à faire (signalé le 14/12) : repérer les formulations qui présentent le gouvernement comme en plein exercice.

## À vérifier par Tom

1. **Date de publication des chiffres ONEM d’octobre** (fin novembre ?) : corriger `date` et `date_txt`.
2. **Projections BNB** : relire le tableau des finances publiques dans le PDF (non lu en entier) et la définition du taux de chômage utilisé.
3. **Article 195** : suivre l’adoption de la liste des articles à réviser (selon la DH du 20/12, non lue, les experts des cabinets s’y mettent « dès lundi ») et la date des élections. Une presse du 16/12 (L’Avenir, non lue) évoque une dissolution en janvier et des élections mi-mars : **non confirmé**, non repris.
4. **Douzièmes provisoires pour 2027** : aucune source lue cette semaine ne mentionne de vote.
5. **Inflation de novembre** (Statbel) : toujours non confirmée à la source.
6. **Accès bloqués** : Eurostat (8e semaine), Statbel (pages principales).
7. **Fusion en attente** : les branches `veille/2026-10-26` à `veille/2026-12-14` ne sont pas dans `main` ; `veille/actu-2026-12-21.json` contient toutes leurs entrées encore valables.

## Sources consultées cette semaine

- [BNB, projections macroéconomiques pour la Belgique](https://www.nbb.be/fr/publications-et-recherche/publications/publications-economiques-et-financieres/projections)
- [BNB, Economic projections for Belgium, December 2026 (PDF)](https://www.nbb.be/doc/ts/publications/economicreview/2026/ecorevi2026_h11.pdf)
- [BNB, actualité renvoyant aux projections de décembre 2025](https://www.nbb.be/fr/actualites-et-evenements/actualites/croissance-moderee-et-deficit-persistant-la-belgique-reste-aux) (non utilisée)
- [ONEM, chiffres fédéraux d’octobre 2026](https://www.onem.be/index.php/page/chiffres-federaux-des-chomeurs-indemnises-octobre-2026)
- [RTBF, 13/12/2026 (mis à jour le 14/12)](https://www.rtbf.be/article/la-demission-de-bart-de-wever-acceptee-quelles-sont-les-prochaines-etapes-jusqu-aux-elections-11829241)
- [RTBF, 18/12/2026](https://www.rtbf.be/article/crise-gouvernementale-demission-refuse-conclave-rate-demission-accepte-et-le-flou-comment-en-est-on-arrive-la-11831790)
- Statbel, page IPC : non lisible.
