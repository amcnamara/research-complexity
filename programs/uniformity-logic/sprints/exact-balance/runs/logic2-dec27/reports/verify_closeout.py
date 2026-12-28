"""Recheck the public files at the review boundary with a full Git checkout.

Run from the repository root. Reads only Git objects, including the one historical
file designated by the sprint. No board, working files or network required.
"""
import hashlib
import json
import subprocess
from collections import Counter
from pathlib import PurePosixPath

HEAD = "7ca39a94c558ca2fe5128e74e48008c1b80ebe53"
BASE = "programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27"
ASSEMBLY = f"{BASE}/tickets/l2-realize"
EXPECTED_EDITS = {f"{ASSEMBLY}/cycles.py", f"{ASSEMBLY}/obstructions.md"}


def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data)


def read_files(requests):
    names = list(dict.fromkeys(requests))
    stream = git("cat-file", "--batch", data=("\n".join(names) + "\n").encode())
    pos = 0
    for name in names:
        stop = stream.index(b"\n", pos)
        header = stream[pos:stop].split()
        if len(header) != 3 or header[1] != b"blob":
            raise ValueError(name)
        end = stop + 1 + int(header[2])
        yield name, stream[stop + 1:end]
        pos = end + 1


def main():
    # Every result in this run was added once. Use its delivery commit even
    # when individual proof files were published earlier.
    history = git("log", "--no-show-signature", "--format=@%H", "--name-only",
                  HEAD, "--", f"{BASE}/results").decode().splitlines()
    deliveries = {}
    for line in history:
        if line.startswith("@"):
            commit = line[1:]
        elif line:
            if line in deliveries:
                raise ValueError(f"Changed result record {line}")
            deliveries[line] = commit
    status = json.loads(git("show", f"{HEAD}:{BASE}/status.json"))
    finished = {t["id"] for t in status["tickets"] if t["state"] == "done"}
    if set(deliveries) != {f"{BASE}/results/{t}.json" for t in finished}:
        raise ValueError("Result set differs from the snapshot")
    records = dict(read_files(f"{HEAD}:{p}" for p in deliveries))
    evidence, pins, outcomes = {}, {}, Counter()
    for path, delivery in deliveries.items():
        r = json.loads(records[f"{HEAD}:{path}"])
        if r["id"] != PurePosixPath(path).stem or r["run"] != status["run"]:
            raise ValueError(path)
        outcomes[r["outcome"]] += 1
        for f in [path, *r["evidence"]]:
            if f in evidence or not f.startswith(BASE + "/"):
                raise ValueError(f)
            evidence[f] = delivery
        if r["family"] == "CHECK":
            pin = r["review"]["pin"]
            if not r["review"]["freeze"]["at"] <= pin["at"] <= r["published"]:
                raise ValueError(path)
            git("merge-base", "--is-ancestor", pin["revision"], delivery)
            for f, digest in pin["files"].items():
                if f in pins:
                    raise ValueError(f)
                pins[f] = (pin["revision"], digest)
    refs = [f"{HEAD}:{f}" for f in set(evidence) | set(pins)]
    refs.extend(f"{sha}:{f}" for f, sha in evidence.items())
    refs.extend(f"{sha}:{f}" for f, (sha, _) in pins.items())
    blobs = dict(read_files(refs))
    for f, sha in evidence.items():
        if blobs[f"{sha}:{f}"] != blobs[f"{HEAD}:{f}"]:
            raise ValueError(f"Delivery changed {f}")
    edits = set()
    for f, (sha, digest) in pins.items():
        old = blobs[f"{sha}:{f}"]
        if hashlib.sha256(old).hexdigest() != digest:
            raise ValueError(f"Review digest mismatch {f}")
        if blobs[f"{HEAD}:{f}"] != old:
            edits.add(f)
    if edits != EXPECTED_EDITS:
        raise ValueError(sorted(edits))
    print("Results", len(deliveries), dict(sorted(outcomes.items())))
    print("Evidence files matching delivery", len(evidence) - len(deliveries))
    print("Review digests at pin", len(pins), "unchanged", len(pins) - len(edits))
    print("Changed since review", *sorted(edits), sep="\n")


if __name__ == "__main__":
    main()
