"""Unit tests for top-plan.py."""

from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from io import StringIO
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "top-plan.py"
SPEC = importlib.util.spec_from_file_location("top_plan", MODULE_PATH)
assert SPEC and SPEC.loader
top_plan = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(top_plan)


class TopPlanTests(unittest.TestCase):
    def test_single_project_active_and_done(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp) / "alpha"
            proj.mkdir()
            (proj / "TOP_PLAN.md").write_text(
                "---\nstatus: active\npriority: top\nupdated: 2026-12-16\n---\n\n"
                "# Top Plan: Build feature X\n\n## Goal\nShip X.\n\n## Next Action\n1. Write test.\n",
                encoding="utf-8",
            )
            buf = StringIO()
            old_stdout = sys.stdout
            sys.stdout = buf
            try:
                rc = top_plan.main(["--path", str(proj)])
            finally:
                sys.stdout = old_stdout
            self.assertEqual(rc, 0)
            self.assertIn("[TOP] alpha: Top Plan: Build feature X", buf.getvalue())
            self.assertIn("1. Write test.", buf.getvalue())

            (proj / "TOP_PLAN.md").write_text(
                "---\nstatus: done\npriority: top\nupdated: 2026-12-16\n---\n# Done\n",
                encoding="utf-8",
            )
            buf2 = StringIO()
            sys.stdout = buf2
            try:
                rc2 = top_plan.main(["--path", str(proj)])
            finally:
                sys.stdout = old_stdout
            self.assertEqual(rc2, 0)
            self.assertEqual(buf2.getvalue(), "")

    def test_scan_all_sorts_top_first_and_emits_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, status, prio, updated in [
                ("beta", "active", "normal", "2026-12-16"),
                ("gamma", "paused", "top", "2026-12-16"),
                ("alpha", "active", "top", "2026-12-15"),
            ]:
                p = root / name
                p.mkdir()
                (p / "TOP_PLAN.md").write_text(
                    f"---\nstatus: {status}\npriority: {prio}\nupdated: {updated}\n---\n# Plan {name}\n",
                    encoding="utf-8",
                )
            buf = StringIO()
            old_stdout = sys.stdout
            sys.stdout = buf
            try:
                rc = top_plan.main(["--all", "--root", str(root), "--json"])
            finally:
                sys.stdout = old_stdout
            self.assertEqual(rc, 0)
            parsed = json.loads(buf.getvalue())
            self.assertEqual([item["project"] for item in parsed], ["alpha", "beta"])


if __name__ == "__main__":
    unittest.main()
