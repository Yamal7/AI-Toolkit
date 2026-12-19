import sys
import unittest
from copy import deepcopy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from quality import (ROOT, CHECKS, PROFILES, agreement, audit, compare, jury,
                     margin, read, score, template, weights)


def case(profile):
    r = template(profile)
    r.update(subject="Próba", reviewer="A", evidence="test lokalny")
    for k in r["checks"]:
        r["checks"][k] = ["++++", "Próba kontrolna"]
    return r


class Ocena(unittest.TestCase):
    def test_priorities(self):
        for p in PROFILES:
            self.assertEqual(sum(weights(p).values()), 100)
            a, b = case(p), case(p)
            a["checks"]["D1"][0] = "----"
            a["checks"]["K1"][0] = "----"
            b["checks"]["U1"][0] = "----"
            b["checks"]["U4"][0] = "----"
            self.assertEqual(compare(a, b)["verdict"], "B" if p == "reklama" else "A")

    def test_blocker(self):
        a, b = case("reklama"), case("reklama")
        b["checks"]["U2"][0] = "+-++"
        self.assertGreater(score(b)["points"], 98)
        self.assertEqual(compare(a,b)["verdict"], "blokada B")
        b["checks"]["U2"][0] = "+?++"
        self.assertEqual(score(b)["upper"], 100)
        self.assertEqual(score(b)["pending"], ["U2.2"])
        self.assertEqual(compare(a,b)["verdict"], "nierozstrzygnięte")

    def test_missing_and_invalid(self):
        r = case("kontakt")
        with self.assertRaises(ValueError):
            compare(r, case("sprzedaz"))
        for bad in [["+++", "test"], ["++++", " "], ["0++?", "test"]]:
            r["checks"]["U1"] = bad
            with self.assertRaises(ValueError):
                score(r)
        r["checks"] = template("kontakt")["checks"]
        self.assertEqual(score(r)["coverage"], 0)

    def test_calibration(self):
        self.assertEqual(sum(n for _,_,n,_ in jury()), 108)
        self.assertEqual(margin(), 5.5)
        rows = read(ROOT / "examples.json")
        for r in rows:
            self.assertLess(score(r)["coverage"], 100)
        self.assertEqual([r["checks"]["U1"][0] for r in rows[:3]], ["++++","+-++","++++"])
        with self.assertRaises(ValueError):
            agreement(rows, rows)
        other = deepcopy(rows)
        for r in other:
            r["reviewer"] = "Próba techniczna"
        other[0]["checks"]["U1"][0] = "-?++"
        result = agreement(rows, other)
        self.assertEqual(result["reference"] - result["common"], 1)
        self.assertEqual(result["common"] - result["matched"], 1)

    def test_audit(self):
        side = {k:"????" for k in CHECKS}
        side.update(U2="++++ test", U3="++?? test", D1="---- test")
        data = dict(wynik="poprawa", przed=side, po=side.copy())
        config = dict(profile="reklama", task="Obejrzyj film")
        audit(config, data)
        self.assertEqual(data["wynik"], "do_sprawdzenia")
        data.update(wynik="poprawa")
        data["po"]["D1"] = "++++ test"
        audit(config, data)
        self.assertEqual(data["wynik"], "poprawa")
        data["po"]["U2"] = "-+++ test"
        audit(config, data)
        self.assertEqual(data["wynik"], "regresja")
        data["po"]["U4"] = "++++ test"
        with self.assertRaises(ValueError):
            audit(config, data)


if __name__ == "__main__":
    unittest.main()
