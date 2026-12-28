"""Reproduce the public sb-dec27 inventory from a full checkout, without a board."""

from collections import Counter
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import subprocess


TIP = "71dfafd4de829a96d902fc59f9016a7254531b32"
RUN = "sb-dec27"
BASE = "programs/structural-barriers/sprints/necessary-information/runs/sb-dec27"
RESULTS = BASE + "/results/"
HERE = Path(__file__).resolve().parent


def git(*args, data=None):
    return subprocess.check_output(
        ["git", "-c", "log.showSignature=false", *args], cwd=HERE, input=data
    )


def blobs(keys):
    """Read public blobs at the requested revisions without changing the index."""
    order = sorted(set(keys))
    batch = "".join(key + "\n" for key in order).encode()
    stream = BytesIO(git("cat-file", "--batch", data=batch))
    found = {}
    for key in order:
        fields = stream.readline().split()
        if len(fields) != 3 or fields[1] != b"blob":
            raise ValueError(f"Missing blob at {key}")
        found[key] = stream.read(int(fields[2]))
        if stream.read(1) != b"\n":
            raise ValueError(f"Truncated blob at {key}")
    return found


def introductions():
    history = git(
        "log", "--format=+%H", "--name-only", "--diff-filter=A", "--no-renames",
        TIP, "--", ":/" + RESULTS,
    ).decode().splitlines()
    first = {}
    for line in history:
        if line.startswith("+"):
            revision = line[1:]
        elif line:
            if line in first:
                raise ValueError(f"Multiple introductions of {line}")
            first[line] = revision
    names = git("ls-tree", "--full-tree", "-r", "--name-only", TIP, "--", ":/" + RESULTS)
    if set(names.decode().splitlines()) != set(first) or len(first) != 153:
        raise ValueError("Unexpected result inventory. Check the available Git history.")
    return first


def main():
    first = introductions()
    results = blobs(f"{TIP}:{p}" for p in first)
    outcomes = Counter()
    delivered = {}
    sources = []
    reviews = 0
    for path, revision in first.items():
        result = json.loads(results[f"{TIP}:{path}"])
        ticket = result["id"]
        if result["run"] != RUN or path != RESULTS + ticket + ".json":
            raise ValueError(path)
        outcomes[result["outcome"]] += 1
        evidence = result["evidence"]
        if not evidence or len(set(evidence)) != len(evidence):
            raise ValueError(ticket)
        for name in evidence:
            if not name.startswith(f"{BASE}/tickets/{ticket}/") or ".." in PurePosixPath(name).parts:
                raise ValueError(name)
        for name in [path, *evidence]:
            delivered[name] = revision
        if result["family"] == "CHECK":
            review = result["review"]
            pin = review["pin"]
            if review["freeze"]["at"] > pin["at"] or not pin["files"]:
                raise ValueError(ticket)
            reviews += 1
            for name, digest in pin["files"].items():
                sources.append((ticket, pin["revision"], name, digest))

    versions = [(rev, name) for name, rev in delivered.items()]
    versions.extend((rev, name) for _, rev, name, _ in sources)
    data = blobs(f"{ref}:{name}" for rev, name in versions for ref in (rev, TIP))
    for name, rev in delivered.items():
        if data[f"{rev}:{name}"] != data[f"{TIP}:{name}"]:
            raise ValueError(f"Changed since result publication: {name}")

    changed = []
    for ticket, rev, name, expected in sources:
        source = data[f"{rev}:{name}"]
        if sha256(source).hexdigest() != expected:
            raise ValueError(f"Digest mismatch at {rev}:{name}")
        if source != data[f"{TIP}:{name}"]:
            changed.append((ticket, name))
    print(f"{len(first)} results, {len(delivered) - len(first)} evidence files")
    print(dict(sorted(outcomes.items())))
    print(f"{reviews} reviews, {len(sources)} source entries verified at their own pins")
    print(f"{len(changed)} later changes at {TIP}")
    for ticket, name in sorted(changed):
        print(ticket, name)


if __name__ == "__main__":
    main()
