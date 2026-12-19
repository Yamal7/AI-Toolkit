"""Jawne wagi, dowody i porównania. Bez sieci i zależności zewnętrznych."""
import json
from itertools import combinations
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1] / "quality"


def read(path):
    def unique(pairs):
        if len(dict(pairs)) != len(pairs):
            raise ValueError("Powtórzony klucz w JSON")
        return dict(pairs)
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)


RULES = read(ROOT / "rubric.json")
CHECKS = RULES["checks"]
PROFILES = RULES["profiles"]


def weights(profile):
    groups = PROFILES[profile]
    if set(groups) != set("DUKT") or sum(groups.values()) != 100 or min(groups.values()) <= 0:
        raise ValueError("Niepoprawne wagi")
    result = {}
    for key, items in CHECKS.items():
        if len(items) != 4:
            raise ValueError(key)
        count = sum(k.startswith(key[0]) for k in CHECKS)
        for i in range(1, 5):
            result[f"{key}.{i}"] = groups[key[0]] / (count * 4)
    if not set(RULES["critical"]) <= result.keys() or sum(result.values()) != 100:
        raise ValueError("Niepoprawne kryteria")
    return result


def template(profile):
    return dict(version=RULES["version"], profile=profile, task=RULES["tasks"][profile],
                subject="", reviewer="", evidence="", checks={key: ["????", ""] for key in CHECKS})


def validate(case):
    if case["version"] != RULES["version"] or set(case["checks"]) != set(CHECKS):
        raise ValueError("Niezgodna wersja lub lista kryteriów")
    for field in ("evidence", "subject", "task", "reviewer"):
        if not isinstance(case[field], str) or not case[field].strip():
            raise ValueError("Uzupełnij " + field)
    marks = {}
    for key, pair in case["checks"].items():
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError(key)
        code, note = pair
        if not isinstance(code, str) or len(code) != 4 or set(code) - set("+-?"):
            raise ValueError("Wymagane cztery znaki + - ? dla " + key)
        if not isinstance(note, str) or (code != "????" and not note.strip()):
            raise ValueError("Brak uzasadnienia " + key)
        marks.update({f"{key}.{i}": mark for i, mark in enumerate(code, 1)})
    return marks


def score(case):
    marks = validate(case)
    w = weights(case["profile"])
    obtained = sum(w[k] for k, v in marks.items() if v == "+")
    missing = sum(w[k] for k, v in marks.items() if v == "?")
    failed = [k for k in RULES["critical"] if marks[k] == "-"]
    pending = [k for k in RULES["critical"] if marks[k] == "?"]
    return dict(points=obtained, coverage=100-missing, upper=obtained+missing,
                failed=failed, pending=pending)


def report(case):
    s = score(case)
    marks, w = validate(case), weights(case["profile"])
    state = "BLOKADA" if s["failed"] else "NIEPEŁNA" if s["coverage"] < 100 else "PEŁNA"
    print(f'{case["subject"]} · {case["profile"]} · {case["task"]} · {case["reviewer"]}')
    print(f'{state} · zdobyto {s["points"]:g} z {s["coverage"]:g} sprawdzonych · '
          f'zakres {s["points"]:g}–{s["upper"]:g}/100')
    print(case["evidence"])
    for k, val in marks.items():
        group, n = k.split(".")
        if n == "1":
            print(group, case["checks"][group][1])
        print(f'  {val} {k} ({w[k]:g}) {CHECKS[group][int(n)-1]}')
    print("Blokady", s["failed"], "· do sprawdzenia obowiązkowo", s["pending"])


def jury():
    data = read(ROOT / "jury.json")
    gaps = []
    for site, row in data.items():
        scores = row["votes"]
        gap = median(abs(a-b) for a, b in combinations(scores, 2))
        gaps.append(gap)
        yield site, row["score"], len(scores), gap


def margin():
    return median(row[3] for row in jury())


def compare(a, b):
    if any(a[f] != b[f] for f in ("task", "profile")):
        raise ValueError("Porównaj ten sam cel i profil")
    left, right = validate(a), validate(b)
    w = weights(a["profile"])
    shared = [k for k in w if "?" not in (left[k], right[k])]
    coverage = sum(w[k] for k in shared)
    delta = sum(w[k]*((right[k]=="+")-(left[k]=="+")) for k in shared)
    changes = [k for k in shared if left[k] != right[k]]
    verdict = "nierozstrzygnięte"
    if score(b)["failed"]:
        verdict = "blokada B"
    elif (coverage == score(a)["coverage"] == score(b)["coverage"]
          and not score(b)["pending"] and abs(delta) > margin()):
        if delta > 0:
            verdict = "B"
        elif not score(a)["failed"]:
            verdict = "A"
    return dict(common=coverage, delta=delta, changes=changes, verdict=verdict)


def calibrate():
    print("Site of the Day · wynik /10 · liczba ocen · mediana różnicy /100")
    for row in jury():
        print(*row)
    print("Pasmo ostrożności ±", margin())
    cases = read(ROOT / "examples.json")
    for case in cases:
        s = score(case)
        print(f'{case["subject"]} · {case["profile"]} · {s["points"]:.2f} z {s["coverage"]:.2f}'
              f' sprawdzonych · blokady {s["failed"]}')


def agreement(reference, candidate):
    """Porównaj decyzje na tych samych materiałach, bez premiowania pominięć."""
    if not reference or len(reference) != len(candidate):
        raise ValueError("Potrzebne te same przypadki")
    def index(rows):
        return {(r["subject"], r["profile"], r["task"], r["evidence"]): r for r in rows}
    keys, other = index(reference), index(candidate)
    if keys.keys() != other.keys() or len(keys) != len(reference):
        raise ValueError("Różne lub powtórzone przypadki")
    known = common = matched = 0
    disagreements = {}
    for key, a in keys.items():
        b = other[key]
        if a["reviewer"] == b["reviewer"]:
            raise ValueError("Potrzebny niezależny recenzent")
        left, right = validate(a), validate(b)
        for k, val in left.items():
            if val == "?":
                continue
            known += 1
            if right[k] != "?":
                common += 1
                matched += val == right[k]
            if val != right[k]:
                disagreements[k] = disagreements.get(k, 0) + 1
    if not common:
        raise ValueError("Brak wspólnych obserwacji")
    return dict(reference=known, common=common, matched=matched,
                agreement=round(matched/common, 3), differences=disagreements)


def review_setup(project):
    path = Path("projects", project, "quality.json")
    if not path.exists():
        return None
    data = read(path)
    weights(data["profile"])
    if not isinstance(data["task"], str) or not data["task"].strip():
        raise ValueError("Brak celu w quality.json")
    return dict(profile=data["profile"], task=data["task"], weights=PROFILES[data["profile"]],
                checks=CHECKS, critical=RULES["critical"])


def review_schema():
    fields = {k: {"type":"string"} for k in CHECKS}
    side = {"type":"object", "properties":fields, "required":list(fields),
            "additionalProperties":False}
    return {"przed":side, "po":side}


def audit(config, verdict):
    cases = []
    for side in ("przed", "po"):
        case = template(config["profile"])
        case.update(subject=side, task=config["task"], reviewer="Pracownia",
                    evidence=f'{side} · 390 i 1440 px oraz test-{side}.txt')
        if set(verdict[side]) != set(CHECKS):
            raise ValueError("Brak wiersza w ocenie")
        for k, value in verdict[side].items():
            code, _, note = value.strip().partition(" ")
            case["checks"][k] = [code, note]
        # Obrazy i automatyczne testy nie stanowią badania z ludźmi.
        marks = validate(case)
        if any(marks[k] != "?" for k in ("U4.3", "U4.4", "K2.4", "T2.4")):
            raise ValueError("Brak danych z badania użytkowników")
        cases.append(case)
    a, b = cases
    comparison = compare(a, b)
    if score(b)["failed"]:
        verdict["wynik"] = "regresja"
    elif verdict["wynik"] == "poprawa" and comparison["verdict"] != "B":
        verdict["wynik"] = "do_sprawdzenia"
    lines = [f'Profil {config["profile"]} · różnica na wspólnych próbach '
             f'{comparison["delta"]:+.2f} pkt · wspólne pokrycie {comparison["common"]:.2f}/100']
    for case in cases:
        s = score(case)
        lines.append(f'{case["subject"]} · {s["points"]:.2f} z {s["coverage"]:.2f} sprawdzonych'
                     f' · blokady {s["failed"]} · oczekujące {s["pending"]}')
        lines.extend(f"{k} {v[0]} {v[1]}" for k,v in case["checks"].items())
    return "\n".join(lines)
