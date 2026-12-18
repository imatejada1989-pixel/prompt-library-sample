"""Run: python3 -m unittest discover -s tests -v"""
import contextlib
import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import prompt_library as pl  # noqa: E402


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = pl.main(list(args))
    return code, out.getvalue()


class PromptLibraryTests(unittest.TestCase):
    def test_library_validates(self):
        self.assertEqual(pl.validate(pl.load()), [])

    def test_ids_unique(self):
        ids = [p["id"] for p in pl.load()]
        self.assertEqual(len(ids), len(set(ids)))

    def test_validate_command(self):
        code, out = run("validate")
        self.assertEqual(code, 0)
        self.assertIn("OK", out)

    def test_fill_replaces_values(self):
        code, out = run("fill", "PV-001", "--var", "tone=warm")
        self.assertEqual(code, 0)
        self.assertIn("Tone: warm", out)
        self.assertNotIn("{tone}", out)

    def test_unknown_id(self):
        code, _ = run("show", "PV-999")
        self.assertEqual(code, 1)

    def test_validator_catches_undeclared_placeholder(self):
        bad = [{"id": "X", "category": "c", "title": "t", "goal": "g", "inputs": ["a"],
                "prompt": "{a} {b}", "qa_checks": ["q"], "output_format": "o"}]
        self.assertTrue(any("placeholders" in e for e in pl.validate(bad)))


if __name__ == "__main__":
    unittest.main()
