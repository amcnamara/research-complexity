"""Render an offline portfolio from public snapshots or a local view of live boards."""

import argparse
import json
import os
import re
from pathlib import Path


def read(path):
    return json.loads(path.read_text())


def collect(root, live=None):
    runs = []
    programs = []
    live = live or {}
    for manifest in sorted(root.glob("programs/*/program.json")):
        program = read(manifest)
        program["id"] = manifest.parent.name
        programs.append(program)
        for brief in sorted(manifest.parent.glob("sprints/*/sprint.json")):
            spec = read(brief)
            path = brief.parent
            questions = dict(
                re.findall(
                    r"^\| \d+ · ([A-Z0-9_]+) \| ([^|]+) \|",
                    (path / "SPRINT.md").read_text(),
                    re.MULTILINE,
                )
            )
            saved = {
                p.parent.name: read(p) for p in sorted(path.glob("runs/*/status.json"))
            }
            for key, row in live.items():
                if (row["program"], row["sprint"]) == (program["id"], path.name):
                    saved[key] = row
            if not saved:
                saved[""] = {
                    "status": "planned",
                    "roles": spec["roles"],
                    "run": "",
                    "tickets": [
                        {
                            "family": role,
                            "id": role,
                            "state": "planned",
                            "question": questions.get(role, "See sprint brief"),
                        }
                        for role in spec["roles"]
                    ],
                }
            for key, snapshot in saved.items():
                base = path / "runs" / key
                snapshot.update(
                    program=program["id"],
                    sprint=path.name,
                    title=spec["title"],
                    brief=str((path / "SPRINT.md").relative_to(root)),
                    hours=[spec["admission_hours"], spec["review_hours"]],
                    reports=[
                        str(p.relative_to(root))
                        for p in sorted(base.glob("reports/*.md"))
                    ],
                )
                for t in snapshot["tickets"]:
                    t["basis"] = spec.get("starting_points", {}).get(t["family"], {})
                    source = base / "results" / (t["id"] + ".json")
                    if key and t["state"] == "done" and source.is_file():
                        result = read(source)
                        t.update(result)
                    t["key"] = (key or program["id"] + "/" + path.name) + "/" + t["id"]
                    t["edges"] = list(t.get("links", []))
                    if t.get("verifies"):
                        t["edges"].append(f"reviews={key}/{t['verifies']}")
                runs.append(snapshot)
    return {"programs": programs, "runs": runs}


def render(root, target, *, repo=None, live=None):
    data = collect(root, live)
    if repo:
        data.update(prefix=repo.rstrip("/") + "/", archive="index.html")
    else:
        prefix = os.path.relpath(root, target.parent) + "/"
        data.update(prefix=prefix, archive=prefix + "graph/research-tree.html")
    data["local"] = live is not None
    template = Path(__file__).with_name("dashboard.html").read_text()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        template.replace("__DATA__", json.dumps(data).replace("<", "\\u003c"))
    )
    return str(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--repo")
    options = parser.parse_args()
    print(render(Path.cwd(), options.target, repo=options.repo))
