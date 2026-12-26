"""Apply the published ge-check-two moment test to the new difference rules.

Run from the repository root. This is the author's replay, not a review of
the stronger theorem by the independent reviewer.
"""
from collections import Counter
from pathlib import Path
from runpy import run_path
from subprocess import check_output
from tempfile import TemporaryDirectory

from difference import change, counts, total

REV = "56464b631f16faf61c752bee85b0ce4d15356ea7"
FILE = "programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/residual.py"


def check(lib, n):
    labels = list(range(n))
    encode = lib["masks"](labels)
    residual = lib["residual"]
    stars = Counter(encode(lib["source_edges"](labels, i)) for i in labels)
    p, q, u, v = counts(n)
    full = stars.copy()
    for c, edges in total(labels):
        full[encode(edges)] += c
    assert len(full) == n+p+q
    assert residual(full, n) == (0, 0)

    # D(S,x) = sum old stars - sum new stars. Move both arrays to
    # the left and add one, since residual() itself subtracts one.
    old = labels[:-1]
    terms = Counter()
    for c, edges in change(old, labels[-1]):
        terms[encode(edges)] += c
    assert len(terms) == u+v
    terms.update(stars)
    terms.subtract(encode(lib["source_edges"](old, i)) for i in old)
    terms[(0, 0)] += 1
    assert residual(terms, n) == (0, 0)
    print(n, n+p+q, u+v, "both exact squared residuals zero")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "residual.py"
        path.write_bytes(check_output(["git", "show", f"{REV}:{FILE}"]))
        checks = run_path(str(path))
    for size in range(3, 19):
        check(checks, size)
