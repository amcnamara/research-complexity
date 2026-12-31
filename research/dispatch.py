"""One optional foreground host for all programs. No background installation."""

import secrets
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

from . import board, sessions
from .board import tickets

STEP = board.SLOT_SECONDS
LEASE = 20 * 60
COORDINATOR_POLICY = (
    "Only relay particularly unexpected or novel findings or important progress "
    "toward the primary goal. If none qualify, stay silent. Explain what changed "
    "from the previous understanding and why it matters for the goal. Include scope, "
    "verification and a short evidence reference. Keep routine handbacks, staffing, "
    "audits, cutoff and closeout in the run. This replaces older blanket reporting "
    "instructions."
)


def due(db, config, now):
    if board.phase(db, config, now) in ("stopped", "blocked", "paused"):
        return None
    start = board.clock_start(config)
    elapsed = min(now, config["review"]) - start
    if elapsed < 0 or now >= config["review"] + board.CLOSEOUT_GRACE:
        return None
    slot = start + elapsed // STEP * STEP
    if config.get("pauses") and slot < config["pauses"][-1]["resumed"]:
        # A partially elapsed slot belongs to the old grid. Never deliver it twice.
        return None
    if slot == config["review"]:
        return slot, "closeout"
    if slot == start:
        return slot, "startup"
    if slot == config["cutoff"]:
        return slot, "cutoff"
    if slot > config["cutoff"]:
        return slot, "handbacks"
    minutes = (slot - start) // 60
    return slot, (
        "audit"
        if minutes % 60 == 0
        else "alignment"
        if minutes % 30 == 0
        else "staffing"
    )


def queue(root, thread, message):
    sessions.verify(root, {"recipient": thread}, launch=False)
    reply = subprocess.run(
        [
            "codex",
            "queue",
            "--thread",
            thread,
            "--cd",
            str(root),
            "--resume",
            "--message",
            message,
        ],
        cwd=root,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=90,
        check=True,
    )
    return (reply.stdout + reply.stderr).strip()[:500]


def assign(root, run, owner, key, send=queue):
    with board.board(root, run) as (db, c):
        board.supervisor(c, owner)
        item = tickets.ticket(db, key)
        now = int(time.time())
        if item["state"] != "open" or not board.open_allowed(
            c, board.phase(db, c, now), item, now
        ):
            raise ValueError("only dispatch an open ticket before cutoff")
        role = item["family"]
        reading = (
            "Statement-only CHECK. Read GOAL.md and the scoped skill and workflow only. "
            "Use show and claim, then freeze your test and prior exposure before reading "
            "SPRINT.md, program state, evidence or broader search results. "
            if role == "CHECK"
            else "Read the assigned SPRINT.md. "
        )
        prompt = (
            "Follow harness/skills/researcher/SKILL.md and harness/README.md in this checkout. "
            f"Program {c['program']}, sprint {c['sprint']}, run {run}, role {role}, ticket {key}. "
            f"{reading}Check ownership with python3 -m research ticket {run} show {key}. "
            f"Claim only this ticket before {tickets.utc(c.get('pause_at', c['cutoff']))}. If stale, stop. "
            "Use the scoped workflow through publication. No legacy board. "
            f"Send handoffs only to supervisor thread {c['roster']['supervisor']} via "
            "send_message_to_thread. Keep private IDs out of publications."
        )
        thread = c["roster"][role]
    return send(root, thread, prompt)


def dispatch(root, run, send=queue, now=None):
    with board.board(root, run, True) as (db, c):
        now = int(time.time()) if now is None else now
        current = due(db, c, now)
        if not current:
            if c.get("pauses") and board.phase(db, c, now) == "accepting":
                return "waiting"
            return "inactive"
        slot, kind = current
        old = db.execute("SELECT * FROM slots WHERE slot=?", (slot,)).fetchone()
        if old and (
            old["state"] not in ("failed", "queued")
            or now - old["at"] < (60 if old["state"] == "failed" else 300)
        ):
            return old["state"]
        if (
            kind not in ("closeout", "cutoff")
            and db.execute(
                "SELECT 1 FROM slots WHERE state='running' AND at>? AND slot<>?",
                (now - LEASE, slot),
            ).fetchone()
        ):
            return "busy"
        if kind == "handbacks":
            return "draining"
        token = secrets.token_hex(16)
        db.execute(
            "INSERT OR REPLACE INTO slots VALUES (?,?,?,?,?)",
            (slot, token, "queued", now, kind),
        )
        scope = f"{c['program']}/sprints/{c['sprint']}"
        prompt = (
            "Follow harness/skills/supervisor/SKILL.md and harness/README.md in this checkout. "
            f"Run {run}, programs/{scope}/SPRINT.md and harness/programs/{scope}/sprint.json. "
            f"Scheduled {kind} at {tickets.utc(slot)}. "
            f"First run python3 -m research accept {run} {token}. If refused, stop. "
            f"Cutoff {tickets.utc(c['cutoff'])}, soft review {tickets.utc(c['review'])}. "
            f"Use only this run and its roster. No legacy board, new host, or clock adjustment. "
            "Keep research structural. No cryptanalysis or solver development. "
            f"Inspect cross-team suggestions with python3 -m research leads {run} after blind freezes. "
            f"Finish with python3 -m research receipt {run} {token} 'summary or published SHA'."
        )
        if "pause_at" in c:
            prompt += (
                f" User pause at {tickets.utc(c['pause_at'])}. Stop new assignments and "
                "dispatch then. Preserve open tickets, claims and review pins. Existing "
                "owners may finish, publish and hand back. No closeout or automatic resume."
            )
        if c.get("notify"):
            settings = board.settings(root, c["program"], c["sprint"])
            title = board.read(settings.parents[1] / "program.json")["title"]
            prompt += (
                f" For the initiating thread {c['notify']} follow the coordinator "
                f"notification rule in harness/README.md. {COORDINATOR_POLICY} "
                f"For qualifying results use send_message_to_thread, prefix [{title}], "
                f"and name run {run}. Keep private IDs out of publications."
            )
    try:
        reply = send(root, c["roster"]["supervisor"], prompt)
    except (OSError, subprocess.SubprocessError) as exc:
        with board.board(root, run, True) as (db, _):
            db.execute(
                "UPDATE slots SET state='failed',detail=? WHERE token=? AND state='queued'",
                (str(exc), token),
            )
        raise
    return {"kind": kind, "time": tickets.utc(slot), "delivery": reply}


def acknowledge(root, run, owner, token, summary=None, now=None):
    with board.board(root, run, True) as (db, c):
        board.supervisor(c, owner)
        now = int(time.time()) if now is None else now
        row = db.execute("SELECT * FROM slots WHERE token=?", (token,)).fetchone()
        if summary is None:
            current = due(db, c, now)
            if (
                not row
                or row["state"] != "queued"
                or not current
                or row["slot"] != current[0]
            ):
                raise ValueError("stale, disabled or duplicate delivery")
            db.execute(
                "UPDATE slots SET state='running', at=? WHERE token=?", (now, token)
            )
            accepted = {
                "kind": current[1],
                "role_sessions": c["roster"],
                "board": board.snapshot(db, c, now),
            }
            # A long-running host may have queued an older reporting instruction.
            if c.get("notify"):
                accepted["coordinator_notifications"] = COORDINATOR_POLICY
            return accepted
        if not row or row["state"] != "running":
            raise ValueError("no matching active slot")
        db.execute(
            "UPDATE slots SET state='done',detail=?,at=? WHERE token=?",
            (summary, now, token),
        )
        return {"run": run, "slot": tickets.utc(row["slot"]), "receipt": summary}


def slots(root, run):
    with board.board(root, run) as (db, _):
        return [
            {
                "slot": tickets.utc(r["slot"]),
                "state": r["state"],
                "at": tickets.utc(r["at"]),
                "detail": r["detail"],
            }
            for r in db.execute("SELECT * FROM slots ORDER BY slot DESC LIMIT 12")
        ]


def tick(root):
    def process(run):
        try:
            return run, dispatch(root, run)
        except Exception as error:  # noqa: BLE001 - one faulty board must not stop other runs
            return run, {"error": str(error)}

    with ThreadPoolExecutor(max_workers=8) as pool:
        return dict(pool.map(process, board.runs(root)))


def serve(root):
    import json

    while True:
        results = tick(root)
        print(json.dumps(results), flush=True)
        if all(r == "inactive" for r in results.values()):
            return
        time.sleep(30)
