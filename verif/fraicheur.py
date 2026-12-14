"""Fraîcheur des chiffres d'Au plus Juste.

Lit les pages publiées et le registre de vérification, puis écrit verif/fraicheur.md :
  1. les dates « vérifié / consulté le … » de chaque page, avec leur âge ;
  2. les « prochaines mises à jour » annoncées dans les dossiers, et celles qui sont échues ;
  3. les jeux de données Eurostat cités dans le registre, à revérifier en priorité.

Usage : python3 verif/fraicheur.py [AAAA-MM-JJ]   (date du jour par défaut)
Le script ne change rien au site : il produit une liste de contrôle à relire.
"""
import csv, re, sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOIS = {m: i + 1 for i, m in enumerate(['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet',
                                        'août', 'septembre', 'octobre', 'novembre', 'décembre'])}
SAISON = {'printemps': 3, 'été': 6, 'automne': 9, 'hiver': 12, 'printemps-été': 3}
SEUIL_JOURS = 120  # au-delà, une date de vérification est signalée


def jour(s):
    m = re.match(r'(\d{1,2})(?:er)? ([a-zéû]+) (\d{4})', s)
    return date(int(m.group(3)), MOIS[m.group(2)], int(m.group(1))) if m and m.group(2) in MOIS else None


def echeance(txt):
    """Première date plausible d'une mise à jour annoncée (« printemps 2027 », « juillet 2027 »...)."""
    m = re.search(r'(printemps-été|printemps|été|automne|hiver|' + '|'.join(MOIS) + r') (\d{4})', txt)
    if not m:
        m2 = re.search(r'(\d{4})', txt)
        return date(int(m2.group(1)) + 1, 3, 1) if m2 else None  # « données 2026 » : publiées l'année suivante
    mo = SAISON.get(m.group(1)) or MOIS[m.group(1)]
    return date(int(m.group(2)), mo, 1)


def main():
    today = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    pages = sorted(p for p in ROOT.glob('*.html'))
    dates = defaultdict(Counter)
    prochaines = []
    for p in pages:
        h = p.read_text(encoding='utf-8')
        for m in re.finditer(r'(?:[Vv]érifiée?s?|[Cc]onsultée?s?) le (\d{1,2}(?:er)? [a-zéû]+ \d{4})', h):
            d = jour(m.group(1))
            if d:
                dates[p.name][d] += 1
        for m in re.finditer(r'Prochaine mise à jour : ([^<]+)', h):
            prochaines.append((p.name, m.group(1).strip(), echeance(m.group(1))))
    reg = list(csv.DictReader(open(ROOT / 'verif' / 'registre.csv', encoding='utf-8')))
    jeux = Counter()
    for r in reg:
        for code in re.findall(r'\b([a-z]{2,6}_[a-z0-9_]+|tec\d{5}|tps\d{5}|teina\d{3}|tessi\d{3}|sdg_\d{2}_\d{2})\b', r['source_primaire']):
            jeux[code] += 1

    L = [f'# Fraîcheur des chiffres, au {today:%d/%m/%Y}', '',
         f'Pages publiées analysées : {len(pages)}. Affirmations au registre : {len(reg)}.', '',
         f'## 1. Dates de vérification de plus de {SEUIL_JOURS} jours', '']
    vieux = []
    for nom, c in dates.items():
        plus_ancienne = min(c)
        age = (today - plus_ancienne).days
        if age > SEUIL_JOURS:
            vieux.append((age, nom, plus_ancienne, sum(c.values())))
    for age, nom, d, n in sorted(vieux, reverse=True):
        L.append(f'- {nom} : date la plus ancienne {d:%d/%m/%Y} ({age} jours), {n} mention(s) de date')
    if not vieux:
        L.append('- Aucune.')
    L += ['', '## 2. Mises à jour annoncées dans les dossiers', '']
    for nom, txt, ech in sorted(prochaines, key=lambda x: (x[2] or date.max)):
        etat = 'ÉCHUE : à faire' if ech and ech <= today else ('à venir' if ech else 'date non lisible')
        L.append(f'- [{etat}] {nom} : {txt}' + (f' (à partir du {ech:%d/%m/%Y})' if ech else ''))
    L += ['', '## 3. Jeux de données cités au registre (les plus utilisés d’abord)', '',
          'Pour chacun, comparer la dernière année publiée par la source avec celle du site.', '']
    for code, n in jeux.most_common():
        L.append(f'- {code} : {n} affirmation(s)')
    out = ROOT / 'verif' / 'fraicheur.md'
    out.write_text('\n'.join(L) + '\n', encoding='utf-8')
    print(f'{len(vieux)} page(s) à dater de nouveau, '
          f'{sum(1 for _, _, e in prochaines if e and e <= today)} mise(s) à jour échue(s), '
          f'{len(jeux)} jeux de données. Rapport : {out.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
