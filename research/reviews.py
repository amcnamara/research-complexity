"""Statement-first review protocol. The checkout itself is shared and trusted."""

import hashlib
import json
import re
import subprocess
from pathlib import Path

from . import board
from .board import tickets


def record(db, key):
    return {
        row["action"]: json.loads(row["note"])
        for row in db.execute(
            "SELECT action,note FROM events WHERE ticket=? AND action IN ('freeze','pin')",
            (key,),
        )
    }


def sources(root, config, parent, revision, source):
    if not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("supply a full commit ID on origin/main")

    def git(*args):
        return subprocess.check_output(
            ["git", "--literal-pathspecs", *args], cwd=root, timeout=30
        )

    git("merge-base", "--is-ancestor", revision, "origin/main")
    base = board.output(root, config).relative_to(root)
    if source:
        spec = board.read(
            board.settings(root, config["program"], config["sprint"]) / "sprint.json"
        )
        if source not in spec.get("review_sources", {}).get(parent["family"], []):
            raise ValueError("historical source must be listed for this parent family")
        paths = [source]
    else:
        folder = base / "tickets" / parent["id"]
        paths = (
            git("ls-tree", "-r", "--name-only", revision, str(folder))
            .decode()
            .splitlines()
        )
        if not paths:
            raise ValueError("no published parent evidence at this revision")
        result = str(base / "results" / (parent["id"] + ".json"))
        if git("ls-tree", revision, result):
            paths.append(result)
    hashes = {}
    for path in paths:
        if Path(path).is_absolute() or ".." in Path(path).parts:
            raise ValueError("invalid review source")
        hashes[path] = hashlib.sha256(git("show", f"{revision}:{path}")).hexdigest()
    return hashes


def checkpoint(
    root,
    run,
    owner,
    key,
    epoch,
    action,
    *,
    exposure=None,
    test=None,
    revision=None,
    source=None,
):
    """Use the existing lease check and event transaction for both checkpoints."""

    def capture(db, config, item, now):
        if not item["verifies"]:
            raise ValueError("only an assigned CHECK may freeze or pin")
        current = record(db, key)
        if action in current:
            raise ValueError("review checkpoint already saved for this ticket")
        data = {"at": tickets.utc(now)}
        if action == "freeze":
            if not (test and test.strip() and exposure and exposure.strip()):
                raise ValueError("record prior exposure and a falsification test")
            data.update(test=test.strip(), exposure=exposure.strip())
        elif action == "pin":
            if "freeze" not in current:
                raise ValueError("freeze the first test before pinning")
            parent = tickets.ticket(db, item["verifies"])
            data.update(
                revision=revision, files=sources(root, config, parent, revision, source)
            )
        else:
            raise ValueError("unknown review checkpoint")
        tickets.event(db, item, now, action, owner, json.dumps(data))
        return data

    return board.operate(
        root, run, owner, ["checkpoint", key, str(epoch), action], capture=capture
    )
