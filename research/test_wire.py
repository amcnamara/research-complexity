"""Exercise skill routing only in a temporary Codex home."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from .wire import wire


class SkillRouting(unittest.TestCase):
    def test_upgrade_and_new_install(self):
        home = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        originals = {}
        for role in ("supervisor", "researcher"):
            path = home / "skills" / role / "SKILL.md"
            path.parent.mkdir(parents=True)
            old = "<!-- scoped-research-v1 -->\nOld route.\n" if role == "supervisor" else ""
            originals[role] = f"---\nname: {role}\n---\n{old}Original instructions.\n"
            path.write_text(originals[role])

        wire(home)
        self.assertFalse((home / "backups").exists())
        wire(home, apply=True)
        wire(home, apply=True)
        for role, original in originals.items():
            path = home / "skills" / role / "SKILL.md"
            updated = path.read_text()
            self.assertEqual(updated.count("<!-- scoped-research-v2 -->"), 1)
            self.assertIn(f"harness/skills/{role}/SKILL.md", updated)
            self.assertIn("harness/README.md", updated)
            self.assertTrue(updated.endswith(original.split("\n---\n")[1]))
            backup = home / "backups" / "scoped-research-v2" / role / "SKILL.md"
            self.assertEqual(backup.read_text(), original)
