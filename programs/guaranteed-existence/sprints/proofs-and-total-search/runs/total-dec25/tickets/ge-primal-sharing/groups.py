"""Direct shared-order tests for the fixed 31-label input to the grouping lemma."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
from math import comb, prod
from pathlib import Path
from runpy import run_path
from subprocess import check_output
from tempfile import TemporaryDirectory

REV = "acb5817c2d2818bc8bedafd2ea5b4e2fceb60efb"
FILE = ("programs/guaranteed-existence/sprints/proofs-and-total-search/"
        "runs/total-dec25/reports/row_covers.py")


def check(rows, k, cap):
    """Compare the row law on A to the common one on C, cell by cell.

    Fix the order on A and which of its positions are C. Put each ordered
    member of B minus C in a gap of A. Sum the placements for each tuple of
    ranks of C. The unmarked labels have a common factorial factor.
    """
    patterns = cells = 0
    for t in range(cap+1):
        data = []
        for ranks in combinations(range(k), t):
            bounds = (-1,) + ranks + (k,)
            gaps = [b-a-1 for a, b in zip(bounds, bounds[1:])]
            data.append((ranks, gaps, rows[t].get(ranks, 0)))
        assert sum(w for _, _, w in data) == comb(k, t)
        if t:
            assert all(w == 0 for ranks, _, w in data if ranks[0] == 0)
        for c in range(t+1):
            for common in combinations(range(t), c):
                moves = []
                for ranks, gaps, w in data:
                    key = tuple(ranks[i] for i in common)
                    diff = w-rows[c].get(key, 0)
                    if diff:
                        moves.append((key, gaps, diff))
                for u in range(cap-c+1):
                    for slots in combinations_with_replacement(range(t+1), u):
                        active = [(i, slots.count(i)) for i in set(slots)]
                        error = defaultdict(int)
                        for key, gaps, diff in moves:
                            error[key] += diff * prod(comb(gaps[i], n) for i, n in active)
                        assert not any(error.values()), (t, common, slots)
                        patterns += 1
                        cells += comb(k, c)  # Includes impossible cells and tautologies.
    print(k, "labels", patterns, "interleavings", cells, "rank cells")


def grouping():
    """Check the projection of every single-triangle orientation on six labels."""
    k = 3
    tested = hits = 0
    for i, j, z in combinations(range(2*k), 3):
        for forward in (True, False):
            edges = [(i, j), (j, z), (z, i)]
            if not forward:
                edges = [(b, a) for a, b in edges]
            groups = {v//2 for v in (i, j, z)}
            proj = {(a//2, b//2) for a, b in edges if a//2 != b//2}
            possible = (all(a < b or a//2 != b//2 for a, b in edges)
                        and all((b, a) not in proj for a, b in proj))
            assert possible == (len(groups) == 3)
            tested += 1
            hits += possible
    print(tested, "triangles", hits, "project to cycles")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    grouping()
    with TemporaryDirectory() as tmp:
        source = Path(tmp)/"row_covers.py"
        source.write_bytes(check_output(["git", "show", REV+":"+FILE]))
        layer = run_path(str(source))["layer"]
        cap = 4
        k = 2**(cap+1)-1
        rows = [{(): 1}]
        for t in range(1, cap+1):
            rows.append(layer(rows[-1], k, t, 2**(cap-t+1)-1))
        check(rows, k, cap)
