"""Exact finite tests of lifting a triangle expansion through loser deletion."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path
from runpy import run_path
from subprocess import check_output
from tempfile import TemporaryDirectory

REV = "6b36e56d4ff6c3b8ebf5eacf6c41572b155493fe"
FILE = ("programs/guaranteed-existence/sprints/proofs-and-total-search/"
        "runs/total-dec25/tickets/ge-primal/verify.py")


def seed(appendix, k):
    """All coefficients scaled by k! for integer arithmetic."""
    terms = Counter()
    for c, edges in appendix(list(range(k))):
        centers = {u for u, v in edges for w in range(k)
                   if (v, w) in edges and (w, u) in edges}
        assert len(centers) == 3
        assert all(sum(v == y for x, y in edges) == 1 for v in range(k))
        terms[min(centers), edges] += c
    assert sum(terms.values()) == 2**k-2*k
    return terms


def delete(terms):
    out = Counter()
    for (center, edges), weight in terms.items():
        sources = {x for x, _ in edges}
        for edge in edges:
            if edge[1] not in sources:
                out[center, edges-{edge}] += weight
    return out


def formula(start, k, n):
    layer = start
    out = Counter()
    for j in range(k-2):
        factor = (-1)**j * (comb(n-k+j-1, j) if j else 1)
        for term, weight in layer.items():
            out[term] += factor*weight
        layer = delete(layer)
    assert not layer
    return out


def realize(terms, n):
    out = Counter()
    for (center, edges), weight in terms.items():
        if not weight:
            continue
        keys = sorted(b for _, b in edges)
        for image in permutations(range(n), len(keys)):
            pos = dict(zip(keys, image))
            w = frozenset((pos[u], pos[v]) for u, v in edges)
            w |= {(pos[center], v) for v in range(n) if v not in image}
            assert len(w) == n and {v for _, v in w} == set(range(n))
            out[w] += weight
    return Counter({e: c for e, c in out.items() if c})


def check_top(table, k, n):
    """For one fixed set and order, try every tournament on the top k."""
    fixed = {(x, y) for x in range(n) for y in range(k, n) if x < y}
    free = list(combinations(range(k), 2))
    for bits in range(1 << len(free)):
        x = fixed | {(u, v) if (bits >> i) & 1 else (v, u)
                     for i, (u, v) in enumerate(free)}
        no_winner = len({v for _, v in x}) == n
        assert sum(c for e, c in table.items() if e <= x) == factorial(k)*no_winner


def test(appendix, k):
    start = seed(appendix, k)
    last = None
    for n in range(k, 9):
        terms = formula(start, k, n)
        if last is not None:
            back = terms.copy()
            back.update(delete(terms))
            assert back == formula(start, k, n-1)
        table = realize(terms, n)
        if last is not None:
            projection = Counter()
            for edges, c in table.items():
                if all(u != n-1 for u, _ in edges):
                    projection[frozenset((u, v) for u, v in edges if v != n-1)] += c
            assert projection == last
        mass = sum(abs(c) for c in table.values())
        assert mass <= (2**k-2*k)*2**(k-3)*n**k
        check_top(table, k, n)
        if n % 2 and n >= 2*k-1:
            regular = {(u, (u+i) % n) for u in range(n) for i in range(1, (n+1)//2)}
            assert len({b for _, b in regular}) == n
            assert not any(e <= regular for e in table)
        print("K", k, "n", n, "support", len(table), "scaled mass", mass)
        last = table


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    with TemporaryDirectory() as tmp:
        source = Path(tmp)/"verify.py"
        source.write_bytes(check_output(["git", "show", REV+":"+FILE]))
        appendix = run_path(str(source))["appendix"]
        for k in range(3, 6):
            test(appendix, k)
