"""Coordinate independent research runs from the primary main checkout."""

import argparse
import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

from . import board


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--owner", default=os.getenv("CODEX_THREAD_ID") or os.getenv("RESEARCHER_ID")
    )
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    launch = commands.add_parser(
        "launch", help="register an authorized run with existing session IDs"
    )
    launch.add_argument("program")
    launch.add_argument("sprint")
    launch.add_argument("run")
    launch.add_argument("roster", type=Path)
    commands.add_parser("status").add_argument("run")
    stop = commands.add_parser("stop")
    stop.add_argument("run")
    stop.add_argument("reason", type=board.tickets.nonempty)
    ticket = commands.add_parser("ticket")
    ticket.add_argument("run")
    ticket.add_argument("args", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    root = Path.cwd().resolve()
    if board.tickets.board_path(root).parents[2].resolve() != root:
        raise ValueError("run from the primary checkout root")
    if args.action == "list":
        return [board.status(root, run) for run in board.runs(root)]
    if args.action == "status":
        return board.status(root, args.run)
    if args.action == "launch":
        return board.launch(
            root, args.program, args.sprint, args.run, board.read(args.roster)
        )
    if args.action == "stop":
        return board.stop(root, args.run, args.owner, args.reason)
    if args.action == "ticket":
        return board.operate(root, args.run, args.owner, args.args)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), indent=2, ensure_ascii=False))
    except (
        KeyError,
        ValueError,
        OSError,
        sqlite3.Error,
        subprocess.SubprocessError,
    ) as exc:
        sys.exit(str(exc))
