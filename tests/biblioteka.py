"""Próby całej biblioteki uruchamiane przez ./tools/check bez nazwy projektu."""
from pathlib import Path
from shutil import copy2
from subprocess import run
from tempfile import TemporaryDirectory
import unittest

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from browser import launch

from playwright.sync_api import expect, sync_playwright


class Biblioteka(unittest.TestCase):
    def test_katalog(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "tools").mkdir()
            (root / "library").mkdir()
            copy2("tools/zasoby", root / "tools")
            site = root / "projects/demo"
            (site / "library").mkdir(parents=True)
            brief = site / "BRIEF.md"
            brief.write_text("**Wymagane zasoby** — MODEL-01")
            header = "| ID | Zasób | Status | Pochodzenie i prawa | Próba i granice |\n|---|---|---|---|---|\n"
            engine = "| 3D-01 | [Silnik](test.js) | sprawdzony | własny | test |\n"
            (root / "library/catalog.md").write_text(header + engine)
            (root / "library/test.js").write_text("1")
            local = site / "library/catalog.md"

            def check(status, message):
                result = run(["./tools/zasoby", "demo"], cwd=root, capture_output=True, text=True)
                self.assertEqual(result.returncode, status, result.stderr)
                self.assertIn(message, result.stderr or result.stdout)

            check(1, "MODEL-01 (brak wpisu)")
            model = "| MODEL-01 | [Model](model.obj) | kandydat | własny | test |\n"
            local.write_text(header + model)
            check(1, "brak pliku")
            (site / "library/model.obj").write_text("v 0 0 0")
            check(1, "MODEL-01 (kandydat)")
            local.write_text(header + model.replace("kandydat", "sprawdzony"))
            check(0, "MODEL-01 · sprawdzony")
            local.write_text(header + model + model)
            check(1, "Powtórzone ID")
            local.write_text(header + model.replace("model.obj", "../BRIEF.md"))
            check(1, "poza biblioteką")

    def test_porownanie(self):
        with sync_playwright() as pw:
            browser = launch(pw)
            page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
            page.set_content(Path("library/web/porownanie.html").read_text())
            a, b = page.locator("input[type=file]").all()
            slider = page.get_by_role("slider")
            for field, height in [(a, 80), (b, 40), (b, 80)]:
                png = page.screenshot(clip={"x": 0, "y": 0, "width": 80, "height": height})
                field.set_input_files(dict(name="obraz.png", mimeType="image/png", buffer=png))
                if height == 40:
                    expect(page.locator("#status")).to_contain_text("Różne proporcje")
                    expect(slider).to_be_disabled()
            expect(slider).to_be_enabled()
            for key, value in [("Home", "0"), ("End", "100")]:
                slider.press(key)
                expect(page.locator("#stage")).to_have_css("--split", value + "%")
            browser.close()


if __name__ == "__main__":
    unittest.main()
