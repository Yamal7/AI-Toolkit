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
from pracownia import apply, git, images, report, review, usage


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
        for verdict in ("regresja", "do_sprawdzenia", "poprawa"):
            note = dict(wynik=verdict, telefon="opis", komputer="opis", wniosek="próba")
            reply = dict(status="completed",usage=dict(input_tokens=50,output_tokens=10,
                         input_tokens_details=dict(cached_tokens=0)),output=[dict(type="message",
                         content=[dict(type="output_text",text=json.dumps(note))])])
            api.return_value.__enter__.return_value.read.return_value = json.dumps(reply)
            if verdict == "poprawa":
                review("demo", self.root)
            else:
                with self.assertRaises(SystemExit):
                    review("demo", self.root)
            self.assertIn(verdict, Path("wnioski.md").read_text())
            self.assertEqual(api.call_args.args[0].data.count(b"input_image"),4)


if __name__ == "__main__":
    unittest.main()
