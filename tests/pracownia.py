"""Próby offline. Bez praw zapisu do GitHub i bez wywołań modelu."""
import json
import os
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from browser import launch, LaunchTimeout
from quality import CHECKS
from pracownia import apply, decision, route, git, images, report, review, usage


class Pracownia(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(tmp.name)
        self.root = Path(tmp.name)
        self.project = Path("projects/demo")
        (self.project / "library").mkdir(parents=True)
        (self.project / "BRIEF.md").write_text("Brief")
        settings = patch.dict(os.environ, MODEL="test", GITHUB_STEP_SUMMARY="summary",
                              RATES='{"test":[2,1,4]}', TASK="Popraw", GITHUB_RUN_ID="42",
                              OPENAI_API_KEY="fixture")
        settings.start()
        self.addCleanup(settings.stop)

    def test_retry(self):
        pw = Mock()
        start = pw.chromium.launch
        start.side_effect = [LaunchTimeout("start"), "ok"]
        self.assertEqual(launch(pw), "ok")
        start.reset_mock()
        start.side_effect = LaunchTimeout("start")
        with self.assertRaises(LaunchTimeout):
            launch(pw)
        self.assertEqual(start.call_count, 2)
        start.reset_mock()
        start.side_effect = RuntimeError("awaria")
        with self.assertRaises(RuntimeError):
            launch(pw)
        self.assertEqual(start.call_count, 1)

    def test_cost(self):
        Path("sessions").mkdir()
        path = Path("sessions/rollout-demo.jsonl")
        self.assertIsNone(usage(self.root))
        event = {"payload":{"type":"token_count","info":{"total_token_usage":{
            "input_tokens":100, "cached_input_tokens":40, "output_tokens":10}}}}
        path.write_text((json.dumps(event)+"\n")*2)
        counts = usage(self.root)
        self.assertEqual(counts, [100, 40, 10])
        self.assertIn("0.000200 USD", report("Test", counts))
        os.environ["RATES"] = ""
        self.assertIn("brak stawek", report("Test", counts))

    def test_scope_and_pr(self):
        git("init", "-q")
        src = self.project/"library/index.html"
        src.write_text("A\n")
        git("add", "projects")
        git("-c", "user.name=test", "-c", "user.email=test@example.org", "commit", "-qm", "base")
        for path in (src, self.project/"BRIEF.md"):
            path.write_text("B\n")
            Path("change").write_bytes(git("diff"))
            git("restore", str(path))
            if path == src:
                tree = apply("demo", "change")
                git("restore", "--source=HEAD", "--staged", "--worktree", str(src))
                self.assertEqual(apply("demo", "change", True), tree)
                self.assertEqual(src.read_text(), "A\n")
                git("restore", "--staged", str(src))
            else:
                with self.assertRaises(ValueError):
                    apply("demo", "change")

    def test_decisions(self):
        opts = dict(FIRST="poprawa", FIRST_TREE="a"*40, SECOND_STATUS="skipped",
                    REPAIR="false", HUMAN="false", DRAFT="false")
        self.assertEqual(decision(opts)[1], "none")
        opts.update(DRAFT="true")
        self.assertEqual(decision(opts), ("poprawa", "draft", 1, "a"*40))
        opts.update(FIRST="do_sprawdzenia")
        self.assertEqual(decision(opts)[1], "none")
        opts.update(HUMAN="true", REPAIR="true")
        self.assertEqual(decision(opts)[1], "human")
        opts.update(FIRST="regresja", REPAIR="false")
        self.assertEqual(decision(opts)[1], "none")
        opts.update(REPAIR="true")
        for status in ("failure", "skipped", "cancelled"):
            with self.assertRaises(ValueError):
                decision(dict(opts, SECOND_STATUS=status))
        opts.update(SECOND_STATUS="success", SECOND_TREE="b"*40)
        for verdict, mode in (("poprawa", "draft"), ("do_sprawdzenia", "human"), ("regresja", "none")):
            opts.update(SECOND=verdict)
            self.assertEqual(decision(opts), (verdict, mode, 2, "b"*40))
        with patch.dict(os.environ, opts, GITHUB_OUTPUT="output"):
            with self.assertRaisesRegex(SystemExit, "Regresja"):
                route()
            self.assertFalse(Path("output").exists())
            os.environ["SECOND"] = "do_sprawdzenia"
            with patch("sys.stdout"):
                route()
            self.assertIn("mode=human\nround=2", Path("output").read_text())
        for invalid in ("", "awaria", "poprawa\nmode=draft"):
            with self.assertRaises(ValueError):
                decision(dict(opts, SECOND=invalid))

    @patch("urllib.request.urlopen")
    def test_review(self, api):
        for folder in ("przed", "dowody"):
            Path(folder).mkdir()
            for width in (390, 1440):
                (Path(folder)/f"{width}.png").write_bytes(
                    b"\x89PNG\r\n\x1a\n"+bytes(8)+width.to_bytes(4,"big"))
        with self.assertRaises(ValueError):
            images(Path("przed"), Path("dowody"))
        with Path("dowody/390.png").open("ab") as out:
            out.write(b"change")
        Path("autor").mkdir()
        Path("autor/raport.md").write_text("Autor: brak dostępu do Chrome")
        Path("test-przed.txt").write_text("Oryginał OK")
        with self.assertRaises(FileNotFoundError):
            review("demo", self.root)
        api.assert_not_called()
        Path("test-po.txt").write_text("Poprawka OK · dotyk i kontrast")
        for verdict in ("regresja", "do_sprawdzenia", "poprawa"):
            note = dict(wynik=verdict, telefon="opis", komputer="opis", wniosek="próba")
            reply = dict(status="completed",usage=dict(input_tokens=50,output_tokens=10,
                         input_tokens_details=dict(cached_tokens=0)),output=[dict(type="message",
                         content=[dict(type="output_text",text=json.dumps(note))])])
            api.return_value.__enter__.return_value.read.return_value = json.dumps(reply)
            self.assertEqual(review("demo", self.root), verdict)
            payload = json.loads(api.call_args.args[0].data)
            context = json.loads(payload["input"][0]["content"][0]["text"])
            self.assertIn("Autor:", context["raport_autora"])
            self.assertEqual(context["kontrola"]["przed_OK"], "Oryginał OK")
            self.assertIn("dotyk i kontrast", context["kontrola"]["po_OK"])
            self.assertIn(verdict, Path("wnioski.md").read_text())
            self.assertEqual(api.call_args.args[0].data.count(b"input_image"),4)

        config = Path("projects/demo/quality.json")
        config.write_text(json.dumps(dict(profile="kontakt", task="Umów rozmowę")))
        marks = {key:"????" for key in CHECKS}
        note.update(przed=marks, po=marks)
        reply["output"][0]["content"][0]["text"] = json.dumps(note)
        api.return_value.__enter__.return_value.read.return_value = json.dumps(reply)
        self.assertEqual(review("demo", self.root), "do_sprawdzenia")
        self.assertIn("Profil kontakt", Path("wnioski.md").read_text())
        payload = json.loads(api.call_args.args[0].data)
        schema = payload["text"]["format"]["schema"]
        self.assertEqual(set(schema["properties"]["po"]["properties"]), set(CHECKS))
        self.assertIn("przed", schema["required"])
        self.assertEqual(json.loads(payload["input"][0]["content"][0]["text"])["quality"]["weights"]["U"], 55)
        api.return_value.__enter__.return_value.read.return_value = json.dumps(dict(reply, status="incomplete"))
        with self.assertRaisesRegex(ValueError, "Niepełna ocena"):
            review("demo", self.root)


if __name__ == "__main__":
    unittest.main()
