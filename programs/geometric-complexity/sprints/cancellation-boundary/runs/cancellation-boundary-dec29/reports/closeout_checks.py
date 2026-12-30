"""Check the public handbacks at the closeout evidence revision, from the repo root."""

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from subprocess import check_output

REV = "3fd99ebb189017c28d3c74b81a08be85f2eaead3"
RUN = "cancellation-boundary-dec29"
BASE = Path(__file__).resolve().parents[1].relative_to(Path.cwd())


def git(*args):
    return check_output(["git", *args])


def blobs(rev, folder):
    rows = git("ls-tree", "-r", rev, "--", str(folder)).decode().splitlines()
    return {path: oid for _, kind, oid, path in (s.split(maxsplit=3) for s in rows)
            if kind == "blob"}


def audit():
    snapshot = json.loads(git("show", f"{REV}:{BASE}/status.json"))
    assert snapshot["run"] == BASE.name == RUN
    assert snapshot["cutoff"] == "2026-12-30T03:06:16Z"
    assert snapshot["review"] == "2026-12-30T04:06:16Z"
    tickets = {t["id"]: t for t in snapshot["tickets"]}
    assert len(tickets) == len(snapshot["tickets"]) == 33
    assert {t["family"] for t in tickets.values()} == set(snapshot["roles"])
    all_files = blobs(REV, BASE / "tickets")
    records = blobs(REV, BASE / "results")
    assert set(records) == {str(BASE / "results" / f"{k}.json") for k in tickets}
    outcomes, listed = Counter(), set()
    pins = handbacks = 0
    for key, t in sorted(tickets.items()):
        name = BASE / "results" / f"{key}.json"
        result = json.loads(git("show", f"{REV}:{name}"))
        assert result["run"] == RUN and t["state"] == "done"
        assert all(t[k] == result[k] for k in ("id", "family", "question", "verifies"))
        assert t["claimed_at"] <= snapshot["cutoff"]
        assert t["claimed_at"] <= result["published"] <= snapshot["review"]
        handbacks += result["published"] > snapshot["cutoff"]
        outcomes[result["outcome"]] += 1
        first = git("log", "--no-show-signature", "-1", "--diff-filter=A",
                    "--format=%H", REV, "--", str(name)).decode().strip()
        assert first and blobs(first, name)[str(name)] == records[str(name)]
        evidence = blobs(first, BASE / "tickets" / key)
        assert set(result["evidence"]) == set(evidence) and evidence
        assert all(all_files[path] == oid for path, oid in evidence.items())
        listed.update(evidence)
        if not t["verifies"]:
            assert "review" not in result and result["outcome"] == "candidate"
            continue
        assert result["outcome"] == "confirmed" and t["family"] == "CHECK"
        freeze, pin = result["review"]["freeze"], result["review"]["pin"]
        assert t["claimed_at"] <= freeze["at"] < pin["at"] <= snapshot["cutoff"]
        assert freeze["test"] and freeze["exposure"] and pin["files"]
        parent = BASE / "tickets" / t["verifies"]
        for path, digest in pin["files"].items():
            if key == "check-boundary":
                assert Path(path) == BASE.parents[1] / "EXPERIMENT.md"
            else:
                assert Path(path).parent == parent or Path(path) == BASE / "results" / (t["verifies"] + ".json")
            for revision in (pin["revision"], REV):
                assert sha256(git("show", f"{revision}:{path}")).hexdigest() == digest
            pins += 1
        print(key, pin["revision"], len(pin["files"]), "entries unchanged")
    assert listed == set(all_files)
    print(dict(outcomes), len(listed), "evidence files,", pins, "pin entries")
    print(handbacks, "result records published between cutoff and soft review")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    audit()
