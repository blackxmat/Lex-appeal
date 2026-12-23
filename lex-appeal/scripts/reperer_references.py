#!/usr/bin/env python3
"""Liste les références juridiques françaises d'un texte et signale les pièges.

Usage :
    python3 reperer_references.py fichier.md      (ou - pour lire l'entrée standard)
    python3 reperer_references.py --requetes fichier.md   (les appels OpenLegi groupés)

Sortie : une ligne par référence, « ligne | type | référence | remarques ».
Le script ne vérifie rien sur Légifrance : il prépare la liste à vérifier.
Une référence absente de la liste n'est pas forcément correcte ni inexistante :
relisez aussi le texte.

Code de sortie : 0 (liste produite), 2 (erreur d'usage ou de lecture).
"""
import datetime
import re
import sys

MONTHS = {
    "janvier": 1, "janv": 1, "février": 2, "fevrier": 2, "févr": 2, "fév": 2,
    "mars": 3, "avril": 4, "avr": 4, "mai": 5, "juin": 6, "juillet": 7,
    "juil": 7, "juill": 7, "août": 8, "aout": 8, "septembre": 9, "sept": 9,
    "octobre": 10, "oct": 10, "novembre": 11, "nov": 11, "décembre": 12,
    "decembre": 12, "déc": 12,
}
MONTH_RE = "|".join(sorted(MONTHS, key=len, reverse=True))
DATE = (r"(?:(?<![\d./-])\d{1,2}(?:er)?\s+(?:" + MONTH_RE + r")(?![a-zéû])\.?\s+\d{4}"
        r"|(?<![\d./-])\d{1,2}/\d{1,2}/\d{4})")
DATE_RE = re.compile(DATE, re.I)

# Abréviation ou nom écrit -> nom exact attendu par OpenLegi (code_name).
CODES = [
    (r"code\s+de\s+procédure\s+civile|C\.\s?(?:pr|proc)\.\s?civ\.|CPC\b", "Code de procédure civile"),
    (r"code\s+de\s+procédure\s+pénale|C\.\s?(?:pr|proc)\.\s?pén\.|CPP\b", "Code de procédure pénale"),
    (r"code\s+de\s+justice\s+administrative|CJA\b", "Code de justice administrative"),
    (r"code\s+des\s+relations\s+entre\s+le\s+public\s+et\s+l['’]administration|CRPA\b",
     "Code des relations entre le public et l'administration"),
    (r"code\s+général\s+des\s+collectivités\s+territoriales|CGCT\b",
     "Code général des collectivités territoriales"),
    (r"code\s+général\s+des\s+impôts|CGI\b", "Code général des impôts"),
    (r"livre\s+des\s+procédures\s+fiscales|LPF\b", "Livre des procédures fiscales"),
    (r"code\s+monétaire\s+et\s+financier|CMF\b|C\.\s?mon\.\s?fin\.", "Code monétaire et financier"),
    (r"code\s+de\s+la\s+construction\s+et\s+de\s+l['’]habitation|CCH\b",
     "Code de la construction et de l'habitation"),
    (r"code\s+de\s+la\s+consommation|C\.\s?(?:de\s+la\s+)?cons(?:om)?\.", "Code de la consommation"),
    (r"code\s+de\s+la\s+sécurité\s+sociale|CSS\b|C\.\s?séc\.\s?soc\.", "Code de la sécurité sociale"),
    (r"code\s+de\s+la\s+santé\s+publique|CSP\b", "Code de la santé publique"),
    (r"code\s+de\s+la\s+propriété\s+intellectuelle|CPI\b", "Code de la propriété intellectuelle"),
    (r"code\s+de\s+l['’]environnement|C\.\s?env\.", "Code de l'environnement"),
    (r"code\s+de\s+l['’]urbanisme|C\.\s?urb\.", "Code de l'urbanisme"),
    (r"code\s+des\s+assurances|C\.\s?assur\.", "Code des assurances"),
    (r"code\s+de\s+commerce|C\.\s?com\.", "Code de commerce"),
    (r"code\s+du\s+travail|C\.\s?trav\.", "Code du travail"),
    (r"code\s+pénal|C\.\s?pén\.", "Code pénal"),
    (r"code\s+électoral|C\.\s?élect?\.", "Code électoral"),
    (r"code\s+civil|C\.\s?civ\.", "Code civil"),
]
# Textes qui ne sont pas des codes : pas de code_name à passer à OpenLegi.
OTHER_TEXTS = [
    (r"Constitution", "Constitution"),
    (r"DDHC\b|Déclaration\s+des\s+droits\s+de\s+l['’]homme", "DDHC"),
    (r"(?:la\s+)?loi\b[^,.;()]{0,40}", None),
    (r"(?:l['’])?ordonnance\b[^,.;()]{0,40}", None),
    (r"(?:le\s+)?décret\b[^,.;()]{0,40}", None),
    (r"CEDH\b|Convention\s+européenne", "Convention EDH"),
    (r"TFUE\b|TUE\b", "traité UE"),
]

# Réforme de 2016 (ordonnance n° 2016-131) : ancien article du Code civil ->
# emplacement actuel de la règle. Indication à confirmer avec OpenLegi.
OLD_CIVIL = {
    "1108": "1128", "1109": "1130", "1116": "1137", "1121": "1205",
    "1134": "1103, 1104 et 1193", "1135": "1194", "1138": "1196",
    "1139": "1344", "1142": "1217 et 1221", "1146": "1231",
    "1147": "1231-1", "1148": "1218", "1149": "1231-2", "1150": "1231-3",
    "1151": "1231-4", "1152": "1231-5", "1153": "1231-6", "1154": "1343-2",
    "1156": "1188", "1162": "1190", "1165": "1199", "1166": "1341-1",
    "1167": "1341-2", "1184": "1224 à 1230", "1289": "1347",
    "1315": "1353", "1341": "1359", "1371": "1300", "1376": "1302-1",
    "1382": "1240", "1383": "1241", "1384": "1242", "1385": "1243",
    "1386": "1244",
}

# « R. 442-1 », « R*442-1 », « L121-1 », « 1240 », « 1er », « 16 bis ».
NUMBER = (r"(?:(?<![A-Za-z])[LRDA](?:\.\s?|\s)?\*{0,2}\s?)?\d+(?:er\b)?(?:[-.]\d+)*"
          r"(?:\s(?:bis|ter|quater|quinquies)\b)?")
SEP = r"(?:\s*,\s*|\s+et\s+|\s+ou\s+|\s+à\s+)(?:(?:art\.|article)\s*)?"
ARTICLE_RE = re.compile(
    r"\b(?:[Aa]rticles?|[Aa]rts?\.)\s*(?P<nums>" + NUMBER + r"(?:" + SEP + NUMBER + r")*)")
# Articles codifiés cités sans le mot « article » : « L. 1232-1 ».
BARE_RE = re.compile(r"(?<![\w.])(?P<nums>[LRD]\.?\s?\*{0,2}\s?\d{2,}(?:-\d+)+)")
# Entre le numéro et le nom du code : « , al. 2, du », « et s. de la »…
LINK = (r"(?:\s*,?\s*(?:al\.|alinéa)\s*\d+(?:er)?)?(?:\s+et\s+(?:s\.|suivants))?"
        r"(?:\s*,)?\s*(?:(?:du|de\s+la|de\s+l['’]|dudit|de\s+ce)\s*)?")

LAW_RE = re.compile(
    r"\b(?P<kind>[Ll]oi(?:\s+(?:organique|constitutionnelle))?|[Oo]rdonnance|[Dd]écret(?:-loi)?)\s+"
    r"(?:(?:n°|no|nº)\s*(?P<num>\d{2,4}-\d+)(?:\s+du\s+(?P<date>" + DATE + r"))?"
    r"|du\s+(?P<date2>" + DATE + r"))")

POURVOI = r"(?<![\d.-])\d{2}-\d{2}\.\d{3}(?![\d])"
JUDICIAL_HEAD = (r"(?:Cass\.|Cour\s+de\s+cassation|CA\b|Cour\s+d['’]appel|"
                 r"T\.\s?(?:G\.?I\.?|civ\.|com\.|jud\.)|TGI\b)")
ADMIN_HEAD = (r"(?:CE\b|Conseil\s+d['’]État|CAA\b|Cour\s+administrative\s+d['’]appel|"
              r"TA\b|T\.\s?confl\.|TC\b|Tribunal\s+des\s+conflits)")
# Une tête de citation suivie de tout ce qui peut lui appartenir sur la phrase.
CASE_RE = re.compile(
    r"(?<![\w-])(?P<head>(?P<jud>" + JUDICIAL_HEAD + r")|(?P<adm>" + ADMIN_HEAD + r"))")
DC_RE = re.compile(
    r"(?<![\w-])(?:(?:n°|no|nº)\s*)?(?P<num>(?:19|20)?\d{2}-\d{1,4}(?:/\d+)*)\s+"
    r"(?P<type>QPC|DC|LP|FNR)(?![\w])")


def parse_date(raw):
    """Return (date, None) or (None, reason) for a French date string."""
    raw = raw.lower().replace(".", "")
    if "/" in raw:
        day, month, year = (int(p) for p in raw.split("/"))
    else:
        parts = raw.split()
        day = int(parts[0].replace("er", ""))
        month = MONTHS[parts[1]]
        year = int(parts[2])
    try:
        return datetime.date(year, month, day), None
    except ValueError:
        return None, "date impossible"


def date_notes(raw, today):
    date, error = parse_date(raw)
    if error:
        return None, ["‼ " + error]
    if date > today:
        return date, ["‼ date dans le futur"]
    return date, []


def full_year(two_digits):
    return 1900 + two_digits if two_digits > 50 else 2000 + two_digits


def flatten(text):
    """Join wrapped lines of a paragraph, keeping every character offset."""
    for space in ("\u00a0", "\u202f", "\t"):
        text = text.replace(space, " ")
    text = text.replace("**", "  ").replace("__", "  ")
    # Un saut de ligne reste un séparateur avant un titre, une puce, un tableau
    # ou une ligne vide.
    return re.sub(r"(?<!\n)\n(?!\s*(?:\n|[-*+#|>]|\d+[.)]\s))", " ", text)


def find_container(flat, end):
    """Name of the code or text that follows an article number."""
    link = re.compile(LINK, re.I).match(flat, end)
    start = link.end() if link else end
    for pattern, name in CODES:
        if re.compile(r"(?:" + pattern + r")", re.I).match(flat, start):
            return name, True
    for pattern, name in OTHER_TEXTS:
        match = re.compile(r"(?:" + pattern + r")", re.I).match(flat, start)
        if match:
            return name or match.group(0).strip(), False
    return None, False


def normalize_number(num):
    """« R. * 442-1 » -> « R*442-1 » (écriture de Légifrance)."""
    match = re.match(r"([LRDA])[.\s]*(\*{0,2})\s*(.+)", num)
    if match:
        return match.group(1) + match.group(2) + match.group(3)
    return num


def variants(num):
    match = re.match(r"([LRDA])\**(\d.*)", num)
    if not match or match.group(1) == "A":
        return []
    letter, rest = match.groups()
    stars = [""] if letter == "L" else ["", "*", "**"]
    return [letter + s + rest for s in stars] + [letter + ". " + rest]


def split_numbers(nums):
    return [normalize_number(n) for n in re.findall(NUMBER, nums)]


def find_articles(flat, today):
    found, taken = [], []
    for regex in (ARTICLE_RE, BARE_RE):
        for match in regex.finditer(flat):
            start, end = match.span("nums")
            if any(start < e and s < end for s, e in taken):
                continue
            taken.append((start, end))
            container, is_code = find_container(flat, end)
            for num in split_numbers(match.group("nums")):
                notes = []
                if container is None:
                    notes.append("code ou texte non précisé : voir le contexte")
                if container in ("Code civil", None) and num in OLD_CIVIL:
                    notes.append(
                        f"⚠ numéro réattribué en 2016 (ancien C. civ. {num} → "
                        f"{OLD_CIVIL[num]}) : vérifier quel texte la phrase vise")
                other = variants(num)
                if other:
                    notes.append("écritures à essayer : " + ", ".join(other))
                label = f"art. {num}"
                if container:
                    label += f", {container}" if is_code else f" ({container})"
                found.append((match.start(), "article", label, notes))
    return found


def find_laws(flat, today):
    found = []
    for match in LAW_RE.finditer(flat):
        notes = []
        num = match.group("num")
        raw = match.group("date") or match.group("date2")
        if raw:
            date, notes = date_notes(raw, today)
            if date and num:
                prefix = int(num.split("-")[0])
                year = prefix if prefix > 99 else full_year(prefix)
                if year != date.year:
                    notes.append(f"‼ le numéro indique {year}, la date {date.year}")
        found.append((match.start(), "texte", match.group(0), notes))
    return found


def citation_span(flat, start, limit):
    """End of the citation that starts at `start`: number, or next separator."""
    window = flat[start:limit]
    # Fin de phrase : un point après un mot entier (pas « Cass. », « civ. »).
    stop = re.search(r"\n|;|\)|\(|«|»|\||(?<=[a-zàâéèêîôûç]{4})\.\s+(?=[A-ZÉ])", window)
    if stop:
        window = window[:stop.start()]
    number = re.search(
        r"(?:(?:n°|no|nº)\s*)?(?:" + POURVOI + r"|\d{2}/\d{4,6}|\d{2}[A-Z]{2}\d{5}|"
        r"(?<![\d/.-])\d{5,7}(?![\d/-]))", window)
    if number:
        return start + number.end()
    date = DATE_RE.search(window)
    if date:
        return start + date.end()
    return None


def find_cases(flat, today):
    found, covered = [], 0
    heads = list(CASE_RE.finditer(flat))
    for index, match in enumerate(heads):
        start = match.start()
        if start < covered:
            continue
        limit = min(start + 160, len(flat))
        # Ne pas déborder sur la citation suivante.
        for later in heads[index + 1:]:
            if later.start() >= match.end() + 8:
                limit = min(limit, later.start())
                break
        end = citation_span(flat, start, limit)
        if end is None:
            continue
        covered = end
        label = flat[start:end].strip()
        notes = []
        date = None
        raw = DATE_RE.search(label)
        if raw:
            date, notes = date_notes(raw.group(0), today)
        else:
            notes.append("sans date complète")
        pourvoi = re.search(POURVOI, label)
        if pourvoi and date:
            filed = full_year(int(pourvoi.group(0)[:2]))
            if filed > date.year:
                notes.append(f"‼ pourvoi enregistré en {filed}, décision datée de {date.year}")
        if not re.search(r"\d{2}-\d{2}\.\d{3}|\d{2}/\d{4}|\d{2}[A-Z]{2}\d|\d{5}", label):
            notes.append("sans numéro : chercher par date et objet")
        kind = "arrêt judiciaire" if match.group("jud") else "arrêt administratif"
        found.append((start, kind, label, notes))
    # Numéros de pourvoi cités seuls.
    spans = [(s, s + len(label)) for s, _, label, _ in found]
    for match in re.finditer(POURVOI, flat):
        if not any(s <= match.start() < e for s, e in spans):
            found.append((match.start(), "arrêt judiciaire", "pourvoi n° " + match.group(0),
                          ["juridiction et date à retrouver"]))
    return found


def find_constitutional(flat, today):
    found = []
    for match in DC_RE.finditer(flat):
        notes = []
        after = DATE_RE.search(flat[match.end():match.end() + 40])
        before = list(DATE_RE.finditer(flat[max(0, match.start() - 40):match.start()]))
        raw = after or (before[-1] if before else None)
        if raw:
            date, notes = date_notes(raw.group(0), today)
            if date:
                if match.group("type") == "QPC" and date < datetime.date(2010, 3, 1):
                    notes.append("‼ pas de QPC avant le 1er mars 2010")
                if date < datetime.date(1958, 10, 4):
                    notes.append("‼ antérieure au Conseil constitutionnel (1958)")
        label = f"Cons. const. n° {match.group('num')} {match.group('type')}"
        found.append((match.start(), "décision constitutionnelle", label, notes))
    return found


def find_references(text, today=None):
    """Return [(line, type, label, notes)] sorted by position in the text."""
    today = today or datetime.date.today()
    flat = flatten(text)
    found = []
    for finder in (find_articles, find_laws, find_cases, find_constitutional):
        found.extend(finder(flat, today))
    found.sort(key=lambda item: item[0])
    return [(text.count("\n", 0, pos) + 1, kind, label, notes)
            for pos, kind, label, notes in found]


BATCH = 10  # résultats par page sur l'accès partagé d'OpenLegi


def expand_numbers(value):
    """« 1224 à 1230 » -> 1224 … 1230 ; « 1103, 1104 et 1193 » -> les trois."""
    value = re.sub(r"(\d+) à (\d+)",
                   lambda m: " ".join(str(n) for n in range(int(m[1]), int(m[2]) + 1)), value)
    return re.findall(r"\d+(?:-\d+)*", value)


def batches(values):
    values = list(dict.fromkeys(values))
    return [values[i:i + BATCH] for i in range(0, len(values), BATCH)]


def plan_requests(references):
    """Appels OpenLegi à passer, un par un, pour tout le document."""
    codes, pourvois, others, outside = {}, [], [], []
    code_names = {name for _, name in CODES}
    for line, kind, label, _ in references:
        if kind == "article":
            num, _, container = label[len("art. "):].partition(", ")
            if container in code_names:
                numbers = codes.setdefault(container, [])
                numbers.append(num)
                numbers.extend(v for v in variants(num) if " " not in v)
                if container == "Code civil" and num in OLD_CIVIL:
                    numbers.extend(expand_numbers(OLD_CIVIL[num]))
            else:
                outside.append(f"L{line} {label}")
        elif kind == "arrêt judiciaire" and re.search(POURVOI, label):
            pourvois.extend(re.findall(POURVOI, label))
        elif kind == "décision constitutionnelle":
            num = re.search(r"n° (\S+)", label).group(1)
            others.append(f'rechercher_decisions_constitutionnelles(search="{num}", '
                          'champ="NUM_DEC", panorama=True)')
        elif kind == "arrêt administratif" and re.search(r"(?<![\d/.-])\d{5,7}(?![\d/-])", label):
            num = re.search(r"(?<![\d/.-])\d{5,7}(?![\d/-])", label).group(0)
            others.append(f'rechercher_jurisprudence_administrative(search="{num}", panorama=True)')
        elif kind == "texte" and re.search(r"\d{2,4}-\d+", label):
            num = re.search(r"\d{2,4}-\d+", label).group(0)
            others.append(f'recherche_journal_officiel(search="{num}", champ="NUM")')
        else:
            outside.append(f"L{line} {label}")

    calls = []
    for code, numbers in codes.items():
        for batch in batches(numbers):
            calls.append(f'rechercher_code(search="{" ".join(batch)}", code_name="{code}", '
                         'champ="NUM_ARTICLE", type_recherche="UN_DES_MOTS", page_size=10)')
    for batch in batches(pourvois):
        calls.append(f'rechercher_jurisprudence_judiciaire(search="{" ".join(batch)}", '
                     'champ="NUM_AFFAIRE", type_recherche="UN_DES_MOTS", panorama=True, '
                     'page_size=10)')
    calls.extend(dict.fromkeys(others))
    if outside:
        calls.append("hors OpenLegi ou à préciser (site officiel, date et objet) : "
                     + " ; ".join(dict.fromkeys(outside)))
    return calls


def main(argv):
    plan = "--requetes" in argv
    argv = [a for a in argv if a != "--requetes"]
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        if argv[1] == "-":
            text = sys.stdin.read()
        else:
            with open(argv[1], encoding="utf-8") as handle:
                text = handle.read()
    except (OSError, UnicodeDecodeError) as error:
        print(f"ERREUR : {error}")
        return 2

    references = find_references(text.replace("\r\n", "\n"))
    if plan:
        print("Appels OpenLegi à passer un par un, dans cet ordre (aucun autre) :")
        for index, call in enumerate(plan_requests(references), 1):
            print(f"{index}. {call}")
        return 0
    for line, kind, label, notes in references:
        print(f"L{line} | {kind} | {label} | {' ; '.join(notes)}".rstrip(" |"))
    print(f"{len(references)} référence(s) repérée(s). "
          "Relire aussi le texte : le repérage peut en manquer.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
