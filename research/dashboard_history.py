"""Read-only navigation for evidence that predates named runs.

The archive describes old work. It never constructs a launch manifest, a
ticket, a review status or an inferred mathematical dependency.
"""

import base64
import gzip
import json
from pathlib import Path


def load_history(packed, catalogue, notes):
    """Index the frozen atlas by period, retaining the IDs of its source records."""
    programs = json.loads(Path(__file__).with_name("dashboard.history.json").read_text())
    sprints = {s["id"]: s for p in programs for s in p["sprints"]}
    if len(sprints) != sum(len(p["sprints"]) for p in programs):
        raise ValueError("duplicate archive sprint")
    specific = {}
    for key, sprint in sprints.items():
        for path in sprint.get("reports", []):
            specific[path] = key
        for field in ("cases", "decisions", "notes", "families"):
            sprint[field] = []

    # Only the metadata is needed. Avoid making another copy of the encoded
    # notebooks and proof snapshots in the large historical HTML file.
    stop = packed.index(b"</script>")
    meta = json.loads(gzip.decompress(base64.b64decode(packed[:stop])))
    tag = b'id="archive-navigation">'
    start = packed.index(tag) + len(tag)
    nav = json.loads(packed[start:packed.index(b"</script>", start)])
    tag = b'id="research-history">'
    start = packed.index(tag) + len(tag)
    history = json.loads(packed[start:packed.index(b',"refs":', start)] + b"}")
    commits = {c["rev"]: c["date"] for c in history["commits"]}
    added = {}
    for c in history["commits"]:
        for status, path in c["files"]:
            if status == "A":
                added[path] = min(c["date"], added.get(path, c["date"]))

    # These are the dates on the published evidence. Two information sprints
    # share a calendar day, so use their actual directories and board prefixes.
    def period(day):
        if day <= "2026-11-25":
            return "physical-models"
        if day <= "2026-11-27":
            return "branches"
        for sprint in sprints.values():
            # A withdrawn launch is a dated stop record, never a catch-all
            # for unrelated evidence published on the same day.
            if sprint.get("status") == "blocked":
                continue
            if sprint["start"] <= day <= sprint["end"]:
                return sprint["id"]
        raise ValueError(f"no historical period for {day}")

    def source(path):
        path = nav["moves"].get(path, path)
        if path in specific:
            return specific[path]
        if path.startswith(("research/", "PhysicalPnp", "scripts/")) or path == "INVESTIGATION.md":
            return "physical-models"
        if path.startswith("metrics/decision-comparison/"):
            return "report-comparison"
        if path.startswith("metrics/information-dec20/"):
            return "information-timing"
        if path.startswith(("metrics/information-dec20b/", "metrics/2026-12-20-information",
                            "metrics/2026-12-21-")):
            return "conversion-costs"
        if path.startswith("metrics/2026-12-2"):
            return "comparisons"
        if path in added:
            return period(added[path])
        if path.startswith("metrics/"):
            return "proof-costs"  # review practice and the iteration ledger
        return None

    owners = {}
    for case in meta["entries"]:
        key = "iterations" if case["origin"].startswith("Iteration ") else "branches"
        owners["case/" + case["id"]] = key
        sprints[key]["cases"].append(case["id"])

    for item in history["entries"]:
        name = item["id"]
        revision, path = item["evidence"][0].split(":", 1)
        day = commits[revision]
        if name in ("physical-open", "physical-retired", "archived-direction") or item["parent"] in (
                "physical-open", "physical-retired"):
            key = "physical-limits"
        elif name.startswith(("physical-", "early-")) and day <= "2026-11-26":
            key = "physical-models"
        elif name.startswith("j20-"):
            key = "conversion-costs"
        elif path == "PROGRAM.md" or name.startswith("i20-"):
            key = "information-timing"
        elif day == "2026-12-19" and path.startswith("branches/"):
            key = "report-comparison"
        else:
            key = source(path) if path.startswith(("metrics/", "archive/")) else None
            key = key or period(day)
        owners["decision/" + name] = key
        slug = nav["decisions"].get(name, {}).get("slug", name)
        sprints[key]["decisions"].append(slug)

    for path in [*(p for p, _ in notes), *nav["reports"]]:
        sprints[source(path)]["notes"].append(path)

    # A family can span several sprints. Prefer explicit decisions and cases,
    # then related files. Index-only references stay with the proof register.
    for index, (_, _, members) in enumerate(catalogue):
        keys = {owners[m] for m in members if m in owners}
        if not keys:
            keys = {source(m) for m in members} - {None}
        for key in keys or {"proof-costs"}:
            sprints[key]["families"].append(index)
    return programs
