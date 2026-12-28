"""Read the original single-window ledger. Use python3 -m research for named runs."""

import json
import sqlite3
import subprocess
import sys
import time
from contextlib import closing
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from research import tickets


def main(argv=None):
    args = tickets.arguments(argv, archive=True)
    path = tickets.board_path(args.repo)
    now = int(time.time())
    if not path.exists():
        if args.action == "window":
            return {"status": "unconfigured", "outstanding": 0}
        if args.action == "list":
            return {"catalog_revision": 0, "utc": tickets.utc(now), "tickets": []}
        if args.action == "show":
            raise ValueError(f"unknown ticket {args.id!r}")
        raise ValueError("no archived board")
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True, timeout=15)) as db:
        db.row_factory = sqlite3.Row
        db.execute("BEGIN")
        return tickets.inspect_ledger(db, args, now)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), indent=2))
    except (ValueError, sqlite3.Error, OSError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
