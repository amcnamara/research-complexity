"""One private SQLite board per authorized run, using the existing ticket protocol."""

import fcntl
import json
import os
import re
import sqlite3
import time
from contextlib import closing, contextmanager

from . import register, sessions, tickets

CLOSEOUT_GRACE = 15 * 60
SLOT_SECONDS = 15 * 60


def slug(value):
    if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", value):
        raise ValueError("expected lowercase hyphenated identifier")
    return value


def read(path):
    return json.loads(path.read_text())


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(path)


@contextmanager
def locked(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def state(root):
    return root / ".tasks/research/runs"


def plan(root, program, sprint):
    """Published brief, register context and run evidence."""
    return root / "programs" / slug(program) / "sprints" / slug(sprint)


def settings(root, program, sprint):
    """Reusable configuration mirrors the public program and sprint IDs."""
    return plan(root / "harness", program, sprint)


def output(root, config):
    return (
        plan(root, config["program"], config["sprint"]) / "runs" / slug(config["run"])
    )


def runs(root):
    return sorted(
        p.stem for p in state(root).glob("*.sqlite3") if not p.name.startswith(".")
    )


@contextmanager
def board(root, run, write=False):
    path = state(root) / (slug(run) + ".sqlite3")
    if not path.is_file():
        raise ValueError(f"unknown run {run}")
    uri = path.resolve().as_uri() + ("?mode=rw" if write else "?mode=ro")
    with closing(sqlite3.connect(uri, uri=True, timeout=120)) as db, db:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
        config = json.loads(db.execute("SELECT config FROM manifest").fetchone()[0])
        if config["run"] != run:
            raise ValueError("board name mismatch")
        yield db, config


def phase(db, config, now):
    if db.execute("SELECT stopped FROM manifest").fetchone()[0] is not None:
        return "blocked" if config.get("blocker") else "stopped"
    if "pause_at" in config and now >= config["pause_at"]:
        return "paused"
    if now >= config["review"]:
        return "ended"
    return "draining" if "wind_down" in config or now >= config["cutoff"] else "accepting"


def open_allowed(config, status, item, now):
    """Only explicitly retained, already linked reviews may start in wind-down."""
    return status == "accepting" or (
        status == "draining"
        and now < config["cutoff"]
        and item["family"] == "CHECK"
        and item["id"] in config.get("wind_down", {}).get("reviews", ())
    )


def snapshot(db, config, now):
    status = phase(db, config, now)
    result = {k: config[k] for k in ("program", "sprint", "run", "roles")}
    result.update({k: tickets.utc(config[k]) for k in ("start", "cutoff", "review")})
    if "pause_at" in config and status in ("accepting", "paused"):
        result["pause_at"] = tickets.utc(config["pause_at"])
        result["remaining_at_pause"] = {
            k: config[k] - config["pause_at"] for k in ("cutoff", "review")
        }
    if "pauses" in config:
        result["pauses"] = [
            {k: tickets.utc(v) for k, v in interval.items()}
            for interval in config["pauses"]
        ]
    if "wind_down" in config:
        result["wind_down"] = config["wind_down"]
    if status in ("stopped", "blocked"):
        result["stopped_at"] = tickets.utc(db.execute("SELECT stopped FROM manifest").fetchone()[0])
        if status == "blocked":
            result["blocker"] = config["blocker"]
    # Keep descriptions distinct from private notes without migrating live boards.
    descriptions = dict(
        db.execute(
            "SELECT ticket, note FROM events WHERE action='description' AND owner=?",
            (config["roster"]["supervisor"],),
        )
    )
    rows = []
    for item in db.execute("SELECT * FROM tickets ORDER BY rowid"):
        row = tickets.report(item, now)
        if item["id"] in descriptions:
            row["description"] = descriptions[item["id"]]
        if item["state"] == "active":
            last = db.execute(
                """SELECT max(at) FROM events WHERE ticket=? AND epoch=?
                        AND owner=? AND action='checkpoint'""",
                (item["id"], item["epoch"], item["owner"]),
            ).fetchone()[0]
            row["checkpoint_at"] = tickets.utc(last) if last is not None else None
        row.pop("owner")
        row.pop("handoff")
        if (
            status != "paused"
            and row["state"] == "open"
            and not open_allowed(config, status, row, now)
        ):
            row["state"] = "parked"
        rows.append(row)
    return dict(
        result,
        status=status,
        as_of=tickets.utc(now),
        catalog_revision=len(rows),
        tickets=rows,
    )


def status(root, run, now=None):
    with board(root, run) as (db, config):
        return snapshot(db, config, int(time.time()) if now is None else now)


def launch(root, program, sprint, run, roster, now=None, *, notify=None):
    directory = plan(root, program, sprint)
    slug(run)
    defaults_dir = settings(root, program, sprint)
    spec = read(defaults_dir / "sprint.json")
    read(defaults_dir.parents[1] / "program.json")
    if not (directory / "SPRINT.md").is_file():
        raise ValueError("missing sprint brief")
    roles = spec["roles"]
    defaults = spec.get("obligations", {})
    if defaults and (
        set(defaults) != set(roles)
        or set(defaults.values()) - register.load(directory.parents[1]).keys()
    ):
        raise ValueError("expected one registered obligation per role")
    if (
        not roles
        or len(set(roles)) != len(roles)
        or "supervisor" in roles
        or not all(re.fullmatch("[A-Z][A-Z0-9_]*", x) for x in roles)
    ):
        raise ValueError("invalid roles")
    if (
        set(roster) != {"supervisor", *roles}
        or len(set(roster.values())) != len(roster)
        or not all(re.fullmatch("[a-zA-Z0-9_-]+", v) for v in roster.values())
    ):
        raise ValueError(
            "supply a distinct session ID for the supervisor and every role"
        )
    hours, review = spec["admission_hours"], spec["review_hours"]
    if type(hours) is not int or type(review) is not int or not 0 < hours < review:
        raise ValueError(
            "expected positive integer hours with admissions before review"
        )
    with locked(state(root) / "registry.lock"):
        checked_at = int(time.time()) if now is None else now
        if run in runs(root) or any(
            (root / "programs").glob(f"*/sprints/*/runs/{run}")
        ):
            raise ValueError("run ID already exists")
        for other in runs(root):
            with board(root, other) as (db, previous):
                busy = phase(db, previous, checked_at) in ("accepting", "draining", "paused")
                owners = (
                    set(previous["roster"].values())
                    if busy
                    else {
                        row[0]
                        for row in db.execute(
                            "SELECT owner FROM tickets WHERE state='active'"
                        )
                    }
                )
                if (
                    phase(db, previous, checked_at) == "ended"
                    and checked_at < previous["review"] + CLOSEOUT_GRACE
                    and not db.execute(
                        "SELECT 1 FROM slots WHERE slot=? AND state='done'",
                        (previous["review"],),
                    ).fetchone()
                ):
                    owners.add(previous["roster"]["supervisor"])
                if owners.intersection(roster.values()):
                    raise ValueError(f"session already assigned in {other}")
        sessions.verify(root, roster, launch=True)
        start = int(time.time()) if now is None else now
        config = {
            "program": program,
            "sprint": sprint,
            "run": run,
            "roles": roles,
            "roster": roster,
            "start": start,
            "cutoff": start + hours * 3600,
            "review": start + review * 3600,
        }
        if notify:
            config["notify"] = notify
        temp = state(root) / f".{run}.tmp"
        temp.unlink(missing_ok=True)
        with closing(sqlite3.connect(temp)) as db, db:
            db.row_factory = sqlite3.Row
            db.executescript(
                tickets.SCHEMA
                + """
                CREATE TABLE manifest(config TEXT NOT NULL, stopped INTEGER, reason TEXT);
                CREATE TABLE slots(slot INTEGER PRIMARY KEY, token TEXT, state TEXT, at INTEGER, detail TEXT);
            """
            )
            db.execute("INSERT INTO manifest(config) VALUES (?)", (json.dumps(config),))
            args = tickets.arguments(
                [
                    "--owner",
                    roster["supervisor"],
                    "start-window",
                    run,
                    "--program",
                    "--fixed-cutoff",
                    "--hours",
                    str(hours),
                ]
            )
            tickets.run(db, args, start)
        temp.replace(state(root) / f"{run}.sqlite3")
    return status(root, run, start)


def supervisor(config, owner):
    if config["roster"]["supervisor"] != owner:
        raise ValueError("wrong supervisor for this run")


def clock_start(config):
    """Shift the slot grid by completed pauses without changing the launch record."""
    return config["start"] + sum(
        p["resumed"] - p["at"] for p in config.get("pauses", ())
    )


def pause(root, run, owner, at=None, now=None):
    """Register the deadline now so a sleeping host cannot miss the pause."""
    with board(root, run, True) as (db, config):
        now = int(time.time()) if now is None else now
        if not owner or owner not in (config["roster"]["supervisor"], config.get("notify")):
            raise ValueError("only the supervisor or initiating session may pause a run")
        if phase(db, config, now) != "accepting" or "pause_at" in config:
            raise ValueError("expected an accepting run without a pending pause")
        at = now if at is None else at
        if not now <= at < config["cutoff"]:
            raise ValueError("pause must be at or after now and before cutoff")
        config["pause_at"] = at
        db.execute("UPDATE manifest SET config=?", (json.dumps(config),))
        return snapshot(db, config, now)


def resume_run(root, run, owner, now=None):
    """Resume the original roster with exactly the unused admission and review time."""
    with board(root, run, True) as (db, config):
        now = int(time.time()) if now is None else now
        if not owner or owner not in (config["roster"]["supervisor"], config.get("notify")):
            raise ValueError("only the supervisor or initiating session may resume a run")
        if phase(db, config, now) != "paused":
            raise ValueError("expected a paused run")
        at = config.pop("pause_at")
        history = config.setdefault("pauses", [])
        history.append({"at": at, "resumed": now})
        config["cutoff"] += now - at
        config["review"] += now - at
        # The ticket ledger enforces its newest fixed window even after a long
        # suspension. Append a continuation. Never edit the original fixed cutoff.
        period = f"{run}-resume-{len(history)}"
        db.execute(
            "INSERT INTO research_windows(id, opened_at, closes_at) VALUES (?, ?, ?)",
            (period, now, config["cutoff"]),
        )
        db.execute("INSERT INTO fixed_cutoffs(id) VALUES (?)", (period,))
        db.execute(
            "INSERT INTO supervised_windows(id, supervisor) VALUES (?, ?)",
            (period, config["roster"]["supervisor"]),
        )
        db.execute("INSERT INTO information_windows(id) VALUES (?)", (period,))
        db.execute("UPDATE manifest SET config=?", (json.dumps(config),))
        return snapshot(db, config, now)


def wind_down(root, run, owner, cutoff, review, keep_reviews, now=None):
    """Shorten one run. Keep its fixed launch limits and all active leases intact."""
    with board(root, run, True) as (db, config):
        now = int(time.time()) if now is None else now
        if not owner or owner not in (config["roster"]["supervisor"], config.get("notify")):
            raise ValueError("only the supervisor or initiating session may wind down a run")
        if phase(db, config, now) != "accepting" or "pause_at" in config:
            raise ValueError("wind-down requires an accepting run without a pending pause")
        if not (now < cutoff <= config["cutoff"] and cutoff < review < config["review"]):
            raise ValueError(
                "expected a future cutoff within the current limit and an earlier closeout"
            )
        if any((t - clock_start(config)) % SLOT_SECONDS for t in (cutoff, review)):
            raise ValueError("use quarter-hour slots relative to the run start")

        pending = db.execute("SELECT * FROM tickets WHERE state='open'").fetchall()
        eligible = {r["id"] for r in pending if r["family"] == "CHECK" and r["verifies"]}
        if not set(keep_reviews) <= eligible:
            raise ValueError("only open linked CHECK reservations may be retained")
        for row in pending:
            if row["id"] not in keep_reviews:
                tickets.event(db, row, now, "park", owner, "User requested early closeout")
                db.execute("UPDATE tickets SET state='parked' WHERE id=?", (row["id"],))

        # The running host reads the effective deadlines from this manifest each tick.
        # The original research_windows row remains the immutable outer limit.
        config["wind_down"] = {
            "at": tickets.utc(now),
            "original_cutoff": tickets.utc(config["cutoff"]),
            "original_review": tickets.utc(config["review"]),
            "reviews": list(keep_reviews),
        }
        config.update(cutoff=cutoff, review=review)
        db.execute("UPDATE manifest SET config=?", (json.dumps(config),))
        return snapshot(db, config, now)


def stop(root, run, owner, reason):
    with board(root, run, True) as (db, config):
        supervisor(config, owner)
        now = int(time.time())
        db.execute(
            "UPDATE manifest SET stopped=?,reason=? WHERE stopped IS NULL",
            (now, reason),
        )
        return snapshot(db, config, now)


def mark_blocked(root, run, owner, blocker):
    """Classify a confirmed shutdown without changing its time, private reason or history."""
    if blocker != "model-guardrails":
        raise ValueError("unknown run blocker")
    with board(root, run, True) as (db, config):
        if not owner or owner not in (config["roster"]["supervisor"], config.get("notify")):
            raise ValueError("only the supervisor or initiating session may classify a stop")
        now = int(time.time())
        if phase(db, config, now) not in ("stopped", "blocked"):
            raise ValueError("only a stopped run can be marked blocked")
        config["blocker"] = blocker
        db.execute("UPDATE manifest SET config=?", (json.dumps(config),))
        return snapshot(db, config, now)


def operate(root, run, owner, argv, now=None, *, capture=None):
    if not argv or argv[0] not in {
        "list",
        "show",
        "resume",
        "add",
        "claim",
        "checkpoint",
        "release",
    }:
        raise ValueError(
            "use list, show, resume, add, claim, checkpoint or release. Use finish to publish and close."
        )
    args = tickets.arguments(argv)
    args.owner = owner
    write = args.action not in ("list", "show", "resume")
    with board(root, run, write) as (db, config):
        now = int(time.time()) if now is None else now
        status = phase(db, config, now)
        accepting = status == "accepting"
        pending = state(root) / "delivery.json"
        if write and pending.is_file():
            try:
                delivery = read(pending)
            except FileNotFoundError:
                delivery = {}
            if delivery.get("run") == run and delivery.get("ticket") == getattr(
                args, "id", None
            ):
                raise ValueError("pending delivery, run recover first")
        if write and not owner:
            raise ValueError("session ID required")
        if args.action == "add":
            supervisor(config, owner)
            if not accepting:
                raise ValueError("admissions closed")
            if args.description and (
                len(args.description) > 220 or len(args.description.splitlines()) != 1
            ):
                raise ValueError("use one dashboard description line up to 220 characters")
        elif write:
            item = tickets.ticket(db, args.id)
            if config["roster"][item["family"]] != owner:
                raise ValueError("wrong assigned session")
            if (
                args.action == "claim"
                and not open_allowed(config, status, item, now)
                and (item["state"] != "active" or item["owner"] != owner)
            ):
                raise ValueError("admissions closed, existing owners only")
        from . import reviews

        if (
            args.action == "checkpoint"
            and item["verifies"]
            and not capture
            and "freeze" not in reviews.record(db, item["id"])
        ):
            raise ValueError(
                "CHECK must freeze its first test before a normal checkpoint"
            )
        result = tickets.run(db, args, now, config["roles"])
        if capture:
            result["review"] = capture(db, config, item, now)
        if args.action in ("show", "claim") and owner == config["roster"].get("CHECK"):
            review = reviews.record(db, args.id)
            if result.get("verifies") and not review:
                result = {
                    k: result[k]
                    for k in (
                        "id",
                        "family",
                        "state",
                        "question",
                        "epoch",
                        "expires_at",
                    )
                }
                result["instruction"] = (
                    "Freeze prior exposure and first falsification test."
                )
            elif review:
                result["review"] = review
        if args.action == "resume":
            result["window"] = {
                k: v for k, v in snapshot(db, config, now).items() if k != "tickets"
            }
            if result["state"] == "expired":
                result["instruction"] = (
                    "Stop edits. Reclaim this exact ticket and use its new epoch."
                )
        if not accepting and status != "paused":
            for row in result.get("tickets", [result]):
                if row.get("state") == "open" and (
                    args.action == "release" or not open_allowed(config, status, row, now)
                ):
                    row["state"] = "parked"
            if args.action == "release":
                db.execute("UPDATE tickets SET state='parked' WHERE id=?", (args.id,))
        return dict(result, run=run, program=config["program"], sprint=config["sprint"])
