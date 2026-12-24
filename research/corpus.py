"""Coalesce contributions from multiple teams and keep outage evidence for retry."""

import re
import sqlite3
import subprocess
import sys
import time
from contextlib import closing, contextmanager

from . import board


@contextmanager
def database(root):
    file = board.state(root) / "corpus.db"
    file.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(file, timeout=30)) as db, db:
        db.row_factory = sqlite3.Row
        db.executescript("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY, source TEXT, uid TEXT, status TEXT, detail TEXT, updated INTEGER,
                UNIQUE(source,uid));
            CREATE TABLE IF NOT EXISTS requests (
                job INTEGER REFERENCES jobs(id), run TEXT, role TEXT,
                PRIMARY KEY(job,run,role));
        """)
        yield db


def request(root, run, owner, source, uid, refresh=False):
    with board.board(root, run) as (_, config):
        roles = {v: k for k, v in config["roster"].items()}
        if owner not in roles:
            raise ValueError("requesting session is not on this roster")
    uid = uid.strip().lower()
    if uid.startswith("arxiv:"):
        uid = re.sub(r"v[0-9]+$", "", uid)
    if not re.fullmatch(
        r"arxiv:(?:\d{4}\.\d{4,5}|[a-z.-]+/\d{7})|doi:10\.\d{4,9}/\S+|s2:[a-f0-9]{40}|cid:\d{1,10}",
        uid,
    ):
        raise ValueError("expected a public arxiv:, doi:, s2: or cid: identifier")
    if source == "pdf" and not uid.startswith("arxiv:"):
        raise ValueError("cache-pdf requires indexed arXiv ID")
    with database(root) as db:
        db.execute(
            "INSERT OR IGNORE INTO jobs VALUES(NULL,?,?,'pending','',?)",
            (source, uid, int(time.time())),
        )
        row = db.execute(
            "SELECT id FROM jobs WHERE source=? AND uid=?", (source, uid)
        ).fetchone()
        if refresh:
            db.execute(
                "UPDATE jobs SET status='pending' WHERE id=? AND status IN ('failed','done')",
                (row[0],),
            )
        db.execute(
            "INSERT OR IGNORE INTO requests VALUES(?,?,?)", (row[0], run, roles[owner])
        )
        return row[0]


def jobs(root):
    with database(root) as db:
        return [
            dict(r)
            for r in db.execute("""SELECT jobs.*, group_concat(run||'/'||role) AS requested_by
                 FROM jobs JOIN requests ON jobs.id=requests.job GROUP BY jobs.id ORDER BY jobs.id""")
        ]


def update(root, job):
    cmd = (
        ["cache-pdf", job["uid"]]
        if job["source"] == "pdf"
        else [
            "scholar",
            "refresh",
            job["uid"],
            "--provider",
            job["source"],
            "--direction",
            "both",
        ]
    )
    result = subprocess.run(
        [sys.executable, "-B", "graph/ontology.py", *cmd],
        cwd=root,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=900,
    )
    if result.returncode:
        raise ValueError(result.stdout[-1000:])
    return result.stdout[-500:]


def drain(root, limit=5, worker=update):
    if not 1 <= limit <= 50:
        raise ValueError("choose a batch size from 1 to 50")
    processed = []
    with board.locked(board.state(root) / "corpus.lock"):
        # No other worker can still own a running job after acquiring the lock.
        with database(root) as db:
            db.execute("UPDATE jobs SET status='pending' WHERE status='running'")
            selected = db.execute(
                "SELECT * FROM jobs WHERE status='pending' ORDER BY id LIMIT ?",
                (limit,),
            ).fetchall()
        for job in selected:
            with database(root) as db:
                db.execute("UPDATE jobs SET status='running' WHERE id=?", (job["id"],))
            try:
                status, detail = "done", worker(root, job)
            except (ValueError, OSError, subprocess.SubprocessError) as exc:
                status, detail = "failed", str(exc)
            with database(root) as db:
                db.execute(
                    "UPDATE jobs SET status=?,detail=?,updated=? WHERE id=?",
                    (status, detail, int(time.time()), job["id"]),
                )
            processed.append({"job": job["id"], "status": status, "detail": detail})
            if status == "failed" and re.search("throttl|429", detail, re.IGNORECASE):
                break
    return processed


def reindex(root):
    if not (root / "graph/ontology.py").exists():
        return None
    tasks = ["build"]
    if (root / ".research-cache/model").is_dir() and (
        root / ".research-cache/venv/bin/python"
    ).exists():
        tasks.append("embed")
    for task in tasks:
        result = subprocess.run(
            [sys.executable, "-B", "graph/ontology.py", task, "programs"],
            cwd=root,
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=180,
        )
        if result.returncode:
            return task + " needed: " + result.stdout[-500:]
    return "updated"


def leads(root, run):
    """Supervisor suggestions only. Never send raw matches to a blind reviewer."""
    snapshot = board.status(root, run)
    index = root / ".research-cache/programs.sqlite"
    with closing(sqlite3.connect(index.as_uri() + "?mode=ro", uri=True)) as db:
        suggestions = []
        for item in snapshot["tickets"]:
            if (
                item["state"] not in ("active", "open", "expired")
                or item["family"] == "CHECK"
            ):
                continue
            words = sorted(
                set(
                    re.findall(
                        "[a-z]{5,}", (item["question"] + " " + item["test"]).lower()
                    )
                )
                - {
                    "about",
                    "their",
                    "which",
                    "there",
                    "whether",
                    "under",
                    "using",
                    "after",
                    "before",
                    "where",
                    "these",
                    "those",
                    "prove",
                    "given",
                }
            )
            if not words:
                continue
            expr = " OR ".join('"' + word + '"' for word in words[:40])
            rows = db.execute(
                """SELECT id,nodes.title,locator,status FROM terms JOIN nodes ON nodes.n=terms.rowid
                 WHERE terms MATCH ? AND kind IN ('finding','assignment','evidence') AND json_extract(meta,'$.run')<>?
                 ORDER BY bm25(terms) LIMIT 3""",
                (expr, run),
            )
            for key, title, locator, status in rows:
                suggestions.append(
                    {
                        "for": item["id"],
                        "candidate": key,
                        "title": title,
                        "path": locator,
                        "status": status,
                    }
                )
    return suggestions
