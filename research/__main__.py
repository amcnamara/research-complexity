"""Coordinate independent research runs from the primary main checkout."""

import argparse
import json
import os
import sqlite3
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from . import board, corpus, dashboard, dispatch, publish, reviews, sessions


def deadline(value):
    instant = datetime.fromisoformat(value)
    if instant.utcoffset() is None or instant.microsecond:
        raise argparse.ArgumentTypeError("supply whole seconds with a UTC offset")
    return int(instant.timestamp())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--owner", default=os.getenv("CODEX_THREAD_ID") or os.getenv("RESEARCHER_ID")
    )
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    commands.add_parser("dashboard")
    prepare = commands.add_parser(
        "prepare", help="reserve a private roster of verified idle Max threads"
    )
    for field in ("program", "sprint", "run"):
        prepare.add_argument(field)
    launch = commands.add_parser(
        "launch", help="register an authorized run with existing session IDs"
    )
    launch.add_argument("program")
    launch.add_argument("sprint")
    launch.add_argument("run")
    launch.add_argument("roster", type=Path)
    launch.add_argument(
        "--notify",
        action="store_true",
        help="request only noteworthy research results and their significance here",
    )
    commands.add_parser("status").add_argument("run")
    pause = commands.add_parser("pause", help="hold admissions and dispatch until resume-run")
    pause.add_argument("run")
    pause.add_argument("--at", type=deadline, help="pause at this time with UTC offset (default now)")
    commands.add_parser(
        "resume-run", help="resume a paused run with its remaining time"
    ).add_argument("run")
    wind = commands.add_parser(
        "wind-down", help="stop new work and move one run's closeout earlier"
    )
    wind.add_argument("run")
    wind.add_argument(
        "--cutoff",
        required=True,
        type=deadline,
        help="last claim deadline for retained reviews",
    )
    wind.add_argument("--review", required=True, type=deadline, help="earlier closeout time")
    wind.add_argument("--keep-review", action="append", default=[], metavar="ID")
    stop = commands.add_parser("stop")
    stop.add_argument("run")
    stop.add_argument("reason", type=board.tickets.nonempty)
    blocked = commands.add_parser(
        "mark-blocked", help="classify a stopped run without changing its shutdown time"
    )
    blocked.add_argument("run")
    blocked.add_argument("blocker", choices=["model-guardrails"])
    ticket = commands.add_parser("ticket")
    ticket.add_argument("run")
    ticket.add_argument("args", nargs=argparse.REMAINDER)
    for name in ("freeze", "pin"):
        cmd = commands.add_parser(name)
        cmd.add_argument("run")
        cmd.add_argument("key")
        cmd.add_argument("epoch", type=int)
        if name == "freeze":
            cmd.add_argument("--exposure", required=True)
            cmd.add_argument("--test", required=True)
        else:
            cmd.add_argument("revision")
            cmd.add_argument("--source")
    commands.add_parser("leads").add_argument("run")
    commands.add_parser("requests")
    commands.add_parser("drain").add_argument("--limit", type=int, default=5)
    request = commands.add_parser("request")
    request.add_argument("run")
    request.add_argument("source", choices=["pdf", "openalex", "s2"])
    request.add_argument("uid")
    request.add_argument("--refresh", action="store_true")
    commands.add_parser("tick")
    commands.add_parser("serve")
    for name in ("accept", "receipt", "slots", "assign"):
        cmd = commands.add_parser(name)
        cmd.add_argument("run")
        if name in ("accept", "receipt"):
            cmd.add_argument("token")
        if name == "receipt":
            cmd.add_argument("summary", type=board.tickets.nonempty)
        if name == "assign":
            cmd.add_argument("key")
    commands.add_parser("recover")
    for name in ("publish", "finish", "report"):
        cmd = commands.add_parser(name)
        cmd.add_argument("run")
        if name != "report":
            cmd.add_argument("key")
            cmd.add_argument("epoch", type=int)
        if name == "finish":
            cmd.add_argument(
                "--outcome",
                choices=[
                    "candidate",
                    "confirmed",
                    "conditional",
                    "mismatch",
                    "refuted",
                    "blocked",
                    "known",
                    "inconclusive",
                ],
                required=True,
            )
            for field in ("obligation", "premises", "gap"):
                cmd.add_argument("--" + field, type=board.tickets.nonempty)
            cmd.add_argument("--prior", required=True)
            cmd.add_argument("--link", dest="links", action="append", default=[])
            cmd.add_argument("--subject", dest="subjects", action="append", default=[])
            cmd.add_argument("--significance", default="unassessed")
        cmd.add_argument("summary")
        cmd.add_argument("files", nargs="+")
    args = parser.parse_args()
    root = Path.cwd().resolve()
    if board.tickets.primary_checkout(root).resolve() != root:
        raise ValueError("run from the primary checkout root")
    if args.action in ("freeze", "pin"):
        return reviews.checkpoint(root, **vars(args))
    if args.action == "leads":
        return corpus.leads(root, args.run)
    if args.action == "request":
        return corpus.request(
            root, args.run, args.owner, args.source, args.uid, args.refresh
        )
    if args.action == "requests":
        return corpus.jobs(root)
    if args.action == "drain":
        return corpus.drain(root, args.limit)
    if args.action == "tick":
        return dispatch.tick(root)
    if args.action == "serve":
        return dispatch.serve(root)
    if args.action == "slots":
        return dispatch.slots(root, args.run)
    if args.action == "assign":
        return dispatch.assign(root, args.run, args.owner, args.key)
    if args.action in ("accept", "receipt"):
        return dispatch.acknowledge(
            root, args.run, args.owner, args.token, getattr(args, "summary", None)
        )
    if args.action == "recover":
        return publish.recover(root)
    if args.action in ("publish", "finish", "report"):
        options = vars(args).copy()
        options["finish"] = options.pop("action") == "finish"
        return publish.publish(root, **options)
    if args.action == "dashboard":
        return dashboard.render(
            root,
            root / ".research-cache/programs.html",
            live={run: board.status(root, run) for run in board.runs(root)},
        )
    if args.action == "list":
        return [board.status(root, run) for run in board.runs(root)]
    if args.action == "status":
        return board.status(root, args.run)
    if args.action == "pause":
        return board.pause(root, args.run, args.owner, args.at)
    if args.action == "resume-run":
        return board.resume_run(root, args.run, args.owner)
    if args.action == "wind-down":
        return board.wind_down(
            root, args.run, args.owner, args.cutoff, args.review, args.keep_review
        )
    if args.action == "prepare":
        return sessions.prepare(root, args.program, args.sprint, args.run)
    if args.action == "launch":
        if args.notify and not os.getenv("CODEX_THREAD_ID"):
            raise ValueError("--notify requires an initiating Codex conversation")
        return board.launch(
            root,
            args.program,
            args.sprint,
            args.run,
            board.read(args.roster),
            notify=os.getenv("CODEX_THREAD_ID") if args.notify else None,
        )
    if args.action == "stop":
        return board.stop(root, args.run, args.owner, args.reason)
    if args.action == "mark-blocked":
        return board.mark_blocked(root, args.run, args.owner, args.blocker)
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
