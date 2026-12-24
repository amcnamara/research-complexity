"""Shared register for publication, the atlas and the published search shard."""

import hashlib
import posixpath
import re
from graphlib import TopologicalSorter
from pathlib import PurePosixPath


def parse(program, text):
    """Keep the readable Markdown table as the only source of obligation IDs."""
    lines = iter(text.splitlines())
    header = "| ID | Question | Standing | Inputs | Scope | Remaining test | Evidence |"
    if header not in lines or not next(lines, "").startswith("|---"):
        raise ValueError(f"missing proof register table for {program}")
    rows = {}
    for line in lines:
        if not line.startswith("|"):
            break
        key, question, status, inputs, scope, gap, evidence = [
            cell.strip() for cell in line.strip("|").split("|")
        ]
        if key in rows or not re.fullmatch("[a-z][a-z0-9-]*", key):
            raise ValueError(f"invalid or duplicate obligation {key}")
        link = re.fullmatch(r"\[([^\]]+)\]\(([^)#]+)(?:#([^)]+))?\)", evidence)
        if not link or not all((question, status, scope, gap)):
            raise ValueError(f"incomplete obligation {key}")
        label, path, section = link.groups()
        path = posixpath.normpath(posixpath.join("programs", program, path))
        if not path.startswith(("programs/", "metrics/")) or not path.endswith(".md"):
            raise ValueError(f"expected a program or metrics Markdown source for {key}")
        rows[key] = {
            "id": key,
            "question": question,
            "status": status,
            "scope": scope,
            "inputs": [] if inputs == "—" else inputs.split(", "),
            "gap": gap,
            "evidence": path,
            "label": label,
            "section": section,
        }
    if not rows or any(set(row["inputs"]) - rows.keys() for row in rows.values()):
        raise ValueError(f"empty register or unknown input in {program}")
    TopologicalSorter({k: r["inputs"] for k, r in rows.items()}).prepare()
    return rows


def load(directory):
    path = directory / "OBLIGATIONS.md"
    return parse(directory.name, path.read_text()) if path.exists() else {}


def default_obligation(defaults, ticket, by_id):
    """A rotating review follows the assigned parent, even before publication."""
    own = defaults.get(ticket["family"])
    parent = by_id.get(ticket.get("verifies"))
    if parent:
        return parent.get("obligation") or defaults.get(parent["family"], own)
    return own


def review_status(record, digest):
    """A changed file warrants reassessment. Retain the original verdict."""
    pin = record.get("review", {}).get("pin")
    if not pin:
        return "unpinned" if record.get("outcome") == "confirmed" else None
    for path, expected in pin["files"].items():
        if PurePosixPath(path).is_absolute() or ".." in PurePosixPath(path).parts:
            raise ValueError("invalid review file")
        if digest(path) != expected:
            return "stale"
    return None


def file_digest(root, path):
    source = root / path
    if not source.is_file() or not source.resolve().is_relative_to(root.resolve()):
        return None
    return hashlib.sha256(source.read_bytes()).hexdigest()
