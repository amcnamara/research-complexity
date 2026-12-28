"""Route installed skills to the active checkout, retaining their original fallback."""

import argparse
import os
import shutil
from pathlib import Path


def wire(home, apply=False):
    for role in ("supervisor", "researcher"):
        installed = home / "skills" / role / "SKILL.md"
        marker = "<!-- scoped-research-v2 -->"
        if not installed.is_file():
            print(role, "not installed. Use the checkout directly.")
            continue
        text = installed.read_text()
        if marker in text:
            print(role, "already routed")
            continue
        header, body = text.split("\n---\n", 1)
        if not header.startswith("---\n") or f"name: {role}\n" not in header + "\n":
            raise ValueError("unexpected skill header")
        # Prepend the new route. Retain any v1 rule for older checkouts.
        skill = f"harness/skills/{role}/SKILL.md"
        rule = (
            f"\n{marker}\nIf this checkout contains both `research/board.py` and "
            f"`{skill}`, read and follow the checkout's `{skill}` "
            "and `harness/README.md` in place of the remaining instructions here. "
            "Require an explicit run for ticket or supervision work. Never invoke the bundled single-window helpers in that checkout.\n"
        )
        if apply:
            backup = home / "backups" / "scoped-research-v2" / role / "SKILL.md"
            backup.parent.mkdir(parents=True, exist_ok=True)
            if not backup.exists():
                shutil.copy2(installed, backup)
            temp = installed.with_suffix(".md.new")
            temp.write_text(header + "\n---\n" + rule + body)
            temp.replace(installed)
        print(role, "routed" if apply else "would route", installed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument(
        "--home",
        type=Path,
        default=Path(os.getenv("CODEX_HOME", Path.home() / ".codex")),
    )
    args = parser.parse_args()
    wire(args.home, args.apply)
