"""Serialize only publication. The journal bridges Git delivery and SQLite closure."""

import hashlib
import os
import re
import subprocess
import time
from pathlib import Path

from . import board, corpus, register, reviews
from .board import tickets


def git(root, *args):
    return subprocess.check_output(
        ["git", "--literal-pathspecs", *args],
        cwd=root,
        text=True,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        timeout=120,
    ).strip()


def destination(root):
    if (
        Path(git(root, "rev-parse", "--show-toplevel")).resolve() != root
        or git(root, "branch", "--show-current") != "main"
        or git(root, "rev-parse", "--abbrev-ref", "@{upstream}") != "origin/main"
    ):
        raise ValueError("requires the primary main checkout tracking origin/main")
    urls = git(root, "remote", "get-url", "--push", "--all", "origin").splitlines()
    if urls != [git(root, "remote", "get-url", "origin")]:
        raise ValueError("expected a single matching origin destination")
    baseline = [
        str(root),
        git(root, "remote", "-v"),
        git(root, "config", "--local", "--get-regexp", r"^(remote\.|branch\.)"),
    ]
    return hashlib.sha256(repr(baseline).encode()).hexdigest()


def remote(root):
    return git(root, "ls-remote", "--exit-code", "origin", "refs/heads/main").split()[0]


def journal(root):
    return board.state(root) / "delivery.json"


def deliver(root):
    file = journal(root)
    if not file.exists():
        return None
    pending = board.read(file)
    if destination(root) != pending["destination"]:
        raise ValueError("Git destination changed during delivery")
    head = git(root, "rev-parse", "HEAD")
    if head == pending["base"]:
        # The process stopped before committing. The caller may restage and retry.
        file.unlink()
        return None
    if (
        git(root, "rev-parse", "HEAD^") != pending["base"]
        # log.showSignature can prepend verification output to the message.
        or git(root, "log", "--no-show-signature", "-1", "--format=%B")
        != pending["message"]
        or git(root, "rev-parse", "HEAD^{tree}") != pending["tree"]
    ):
        raise ValueError("pending publication diverged, inspect HEAD and delivery.json")
    if remote(root) != head:
        git(root, "push", "origin", f"{head}:refs/heads/main")
    if destination(root) != pending["destination"] or remote(root) != head:
        raise ValueError("unverified origin/main, leaving ticket open")
    run, key = pending["run"], pending["ticket"]
    if pending["finish"]:
        with board.board(root, run, True) as (db, config):
            item = tickets.ticket(db, key)
            if item["epoch"] != pending["epoch"]:
                raise ValueError("unexpected claim change during publication")
            if item["state"] != "done":
                now = int(time.time())
                # A verified delivery may outlast the lease that submitted it.
                db.execute("UPDATE tickets SET expires_at=? WHERE id=?", (now + 1, key))
                args = tickets.arguments(
                    [
                        "--owner",
                        pending["owner"],
                        "close",
                        key,
                        str(item["epoch"]),
                        head + " " + pending["summary"],
                    ]
                )
                tickets.run(db, args, now, config["roles"])
    file.unlink()
    try:
        index = corpus.reindex(root)
    except (OSError, subprocess.SubprocessError) as exc:
        index = "rebuild needed: " + str(exc)
    return {
        "index": index,
        "run": run,
        "ticket": key,
        "commit": head,
        "closed": pending["finish"],
    }


def recover(root):
    with board.locked(board.state(root) / "publish.lock"):
        return deliver(root)


def stage(root, paths, pending):
    base = git(root, "rev-parse", "HEAD")
    if remote(root) != base:
        raise ValueError("origin/main and HEAD differ, reconcile before publishing")
    # A disposable index starts at HEAD so even previously staged unrelated files
    # cannot enter this commit. The shared index is updated only for our paths.
    import tempfile

    with tempfile.TemporaryDirectory() as temp:

        def isolated(*args, **kwargs):
            return subprocess.check_output(
                ["git", "--literal-pathspecs", *args],
                cwd=root,
                env={**os.environ, "GIT_INDEX_FILE": str(Path(temp) / "index")},
                **kwargs,
            )

        isolated("read-tree", base)
        isolated("add", "--", *paths)
        isolated("diff", "--cached", "--check", "--", *paths)
        tree = isolated("write-tree").decode().strip()
        if tree == git(root, "rev-parse", "HEAD^{tree}"):
            raise ValueError("nothing changed")
        pending.update(base=base, tree=tree)
        board.save(journal(root), pending)
        if (
            git(root, "rev-parse", "HEAD") != base
            or destination(root) != pending["destination"]
        ):
            raise ValueError("checkout changed")
        isolated("commit", "-m", pending["message"], stderr=None)
        git(root, "restore", "--staged", "--source=HEAD", "--", *paths)


def published(root, run, ticket):
    files = git(root, "ls-tree", "-r", "--name-only", "HEAD", "programs")
    return any(
        p.endswith(f"/runs/{run}/results/{ticket}.json") for p in files.splitlines()
    )


def evidence_files(root, folder, files):
    result = []
    for name in files:
        path = folder / name
        if (
            Path(name).is_absolute()
            or ".." in Path(name).parts
            or path.resolve() != path
            or not path.is_file()
            or not re.fullmatch(r"[a-zA-Z0-9_./-]+", name)
        ):
            raise ValueError(
                "expected an existing regular file inside this ticket directory"
            )
        result.append(str(path.relative_to(root)))
    return result


def publish(
    root,
    run,
    owner,
    summary,
    *,
    key=None,
    epoch=None,
    files=(),
    finish=False,
    outcome="candidate",
    links=(),
    subjects=(),
    significance="unassessed",
    prior="unassessed",
    obligation=None,
    premises=None,
    gap=None,
):
    summary = summary.strip()
    if not summary or "\n" in summary or len(summary) > 500:
        raise ValueError("use a one-line summary up to 500 characters")
    if finish and not key:
        raise ValueError("finish needs a ticket")
    with board.locked(board.state(root) / "publish.lock"):
        recovered = deliver(root)
        if (
            recovered
            and recovered["closed"]
            and (run, key) == (recovered["run"], recovered["ticket"])
        ):
            return recovered
        baseline = destination(root)
        with board.board(root, run, True) as (db, config):
            now = int(time.time())
            directory = board.output(root, config)
            data = board.snapshot(db, config, now)
            paths = []
            if key is None:
                board.supervisor(config, owner)
                folder = directory / "reports"
                paths = evidence_files(root, folder, files)
                if not paths:
                    raise ValueError("supply a report")
            else:
                item = tickets.ticket(db, board.slug(key))
                if (
                    item["state"] != "active"
                    or item["owner"] != owner
                    or item["epoch"] != epoch
                    or item["expires_at"] <= now
                ):
                    raise ValueError("current ticket owner and epoch required")
                review = reviews.record(db, key)
                if item["verifies"]:
                    if "freeze" not in review:
                        raise ValueError(
                            "freeze the independent test before publication"
                        )
                    if "pin" not in review and (
                        not finish or outcome not in ("blocked", "inconclusive")
                    ):
                        raise ValueError("pin the reviewed revision before a verdict")
                folder = directory / "tickets" / key
                paths = evidence_files(root, folder, files)
                if not paths:
                    raise ValueError("supply ticket evidence")
                if finish:
                    if outcome == "confirmed" and not item["verifies"]:
                        raise ValueError(
                            "confirmation requires a linked independent CHECK"
                        )
                    for link in links:
                        relation, target = link.split("=", 1)
                        other, ticket = target.split("/", 1)
                        board.slug(other)
                        board.slug(ticket)
                        if (
                            relation
                            not in ("uses", "extends", "challenges", "reproduces")
                            or (other, ticket) == (run, key)
                            or not published(root, other, ticket)
                        ):
                            raise ValueError(
                                "expected a typed link to a published result"
                            )
                    result = directory / "results" / (key + ".json")
                    record = {k: data[k] for k in ("program", "sprint", "run")}
                    record.update(
                        {
                            k: item[k]
                            for k in ("id", "question", "family", "test", "verifies")
                        }
                    )
                    record.update(
                        summary=summary,
                        outcome=outcome,
                        links=list(links),
                        subjects=list(subjects),
                        significance=significance,
                        prior=prior,
                        evidence=paths,
                        published=tickets.utc(now),
                    )
                    brief = directory.parents[1]
                    settings = board.settings(root, data["program"], data["sprint"])
                    defaults = board.read(settings / "sprint.json").get("obligations", {})
                    by_id = {t["id"]: t for t in data["tickets"]}
                    if item["verifies"]:
                        parent = item["verifies"]
                        path = directory / "results" / (parent + ".json")
                        if by_id[parent]["state"] == "done" and path.is_file():
                            by_id[parent] = board.read(path)
                    obligation = obligation or register.default_obligation(
                        defaults, item, by_id
                    )
                    rows = register.load(brief.parents[1])
                    if rows or obligation:
                        if obligation not in rows:
                            raise ValueError("name a registered --obligation")
                        if not (premises and premises.strip() and gap and gap.strip()):
                            raise ValueError("state --premises and the remaining --gap")
                        record.update(obligation=obligation, premises=premises, gap=gap)
                    if review:
                        record["review"] = review
                    board.save(result, record)
                    paths = paths + [str(result.relative_to(root))]
                    next(t for t in data["tickets"] if t["id"] == key).update(
                        state="done", expires_at=None
                    )
            snapshot = directory / "status.json"
            board.save(snapshot, data)
            paths.append(str(snapshot.relative_to(root)))
            message = f"{summary.rstrip('.')}.\n\nResearch-Run: {run}\nResearch-Ticket: {key or 'report'}"
            pending = {
                "run": run,
                "owner": owner,
                "ticket": key,
                "epoch": epoch,
                "finish": finish,
                "destination": baseline,
                "summary": summary,
                "message": message,
            }
            stage(root, paths, pending)
        return deliver(root)
