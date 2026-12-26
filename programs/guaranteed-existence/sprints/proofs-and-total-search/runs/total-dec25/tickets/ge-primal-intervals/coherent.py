"""Exact checks for leading sets, including the previous rational lift."""
from collections import Counter
from itertools import combinations
from math import comb, factorial
from pathlib import Path
from runpy import run_path
from subprocess import check_output
from tempfile import TemporaryDirectory

ROOT = "programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/"
PARENT = "f1a032d51733060ecfbd2f1223356a5cec79f05e"
BASE = "6b36e56d4ff6c3b8ebf5eacf6c41572b155493fe"


def pinned(rev, path):
    with TemporaryDirectory() as tmp:
        file = Path(tmp)/"check.py"
        file.write_bytes(check_output(["git", "show", rev+":"+ROOT+path]))
        return run_path(str(file))


def subsets(labels, lo, hi):
    for t in range(lo, hi+1):
        yield from combinations(labels, t)


def tournament(labels, bits):
    return frozenset((i, j) if bits >> a & 1 else (j, i)
                     for a, (i, j) in enumerate(combinations(labels, 2)))


def cycle(edges):
    return frozenset(i for i, j in edges for w, v in edges if j == w and (v, i) in edges)


def star(labels, root):
    return frozenset((root, v) for v in labels if v != root)


def pattern(subset, labels, center=max):
    for sign, edges in appendix(list(subset)):
        assert sign == 1
        c = center(cycle(edges))
        yield edges | star(set(labels)-set(subset), c)


def weight(n, k, s):
    if n == k:
        return int(s == n)
    return (-1)**(k-s)*comb(n-s-1, k-s)


def compact(table):
    return Counter({e: c for e, c in table.items() if c})


def listing(labels, k):
    table = Counter()
    for subset in subsets(labels, 3, k):
        w = weight(len(labels), k, len(subset))
        if w:
            for e in pattern(subset, labels):
                table[e] += w
    return compact(table)


def signed_counts(n, k):
    """All costs after merging equal columns. No stars."""
    positive = negative = support = 0
    for b in range(2, k):
        for j in range(b, n):
            d = k-b-1
            w = 1 if j == b else (-1)**d*comb(j-b-1, d)
            count = comb(j-1, b-1)*(n-j)*2**(b-1)
            support += count*bool(w)
            positive += count*max(w, 0)
            negative += count*max(-w, 0)
    return support, positive, negative


def costs():
    for n in range(3, 11):
        labels = tuple(range(n))
        for k in range(3, n+1):
            table = listing(labels, k)
            expected = signed_counts(n, k)
            assert expected == (len(table), sum((+table).values()), sum((-table).values()))
            assert max(map(abs, table.values())) <= 2**n
            assert sum(expected[1:]) <= comb(n, k)*3**k
            for e in table:
                assert len(e) == n and len({v for _, v in e}) == n and len(cycle(e)) == 3
        if n >= 5:
            print("n, K=5, support, positive, negative", n, *signed_counts(n, 5))


def project(edges, high, low_edges):
    lower = {v for pair in edges for v in pair}-high
    if any(i in lower and (j in high or (i, j) not in low_edges) for i, j in edges):
        return None
    return frozenset((i, j) for i, j in edges if i in high and j in high)


def coherence():
    patterns = 0
    for n in range(3, 8):
        labels = tuple(range(n))
        for top in subsets(labels, 3, n):
            high = set(top)
            low = tuple(set(labels)-high)
            for sub in subsets(labels, 3, n):
                if len(high.intersection(sub)) < 3:
                    continue
                for choose in (max, min):
                    full = list(pattern(sub, labels, choose))
                    goal = Counter(pattern(sorted(high.intersection(sub)), top, choose))
                    for bits in range(1 << comb(len(low), 2)):
                        lower = tournament(low, bits)
                        out = Counter(project(e, high, lower) for e in full)
                        out.pop(None, None)
                        assert out == goal
                        patterns += 1
    print("projected lists", patterns)


def ranked_size(labels, edges):
    """Size of the first strong component by the smallest nonempty winning cut."""
    for top in subsets(labels, 1, len(labels)):
        if all((u, v) in edges for u in top for v in labels if v not in top):
            return len(top)
    raise AssertionError


def score(table, edges):
    return sum(c for term, c in table.items() if term <= edges)


def exhaustive():
    checked = 0
    for n in range(3, 7):
        labels = tuple(range(n))
        tables = {k: listing(labels, k) for k in range(3, n+1)}
        for bits in range(1 << comb(n, 2)):
            edges = tournament(labels, bits)
            h = ranked_size(labels, edges)
            for k, table in tables.items():
                if h <= k:
                    assert score(table, edges) == int(h > 1)
                    checked += 1
    print("full-domain rows within promise", checked)


def rational():
    lib = pinned(PARENT, "ge-primal-sharing/lift.py")
    for k in (3, 4, 5):
        start = lib["seed"](appendix, k)
        table = lib["realize"](lib["formula"](start, k, 8), 8)
        for size in range(3, k+1):
            top = set(range(size))
            tail = tuple(range(size, 8))
            # Compare projected lists before assigning the leading comparisons.
            relevant = [(frozenset((i,j) for i,j in e if i in top and j in top),
                         frozenset((i,j) for i,j in e if i in tail and j in tail), c)
                        for e,c in table.items()
                        if not any(i in tail and j in top for i,j in e)]
            reference = None
            for bits in range(1 << comb(len(tail), 2)):
                lower = tournament(tail, bits)
                out = Counter()
                for p, need, c in relevant:
                    if need <= lower:
                        out[p] += c
                if reference is None:
                    reference = compact(out)
                assert compact(out) == reference
            for bits in range(1 << comb(size, 2)):
                edges = tournament(sorted(top), bits)
                expected = int(len({b for _, b in edges}) == size)
                assert score(reference, edges) == factorial(k)*expected
        print("previous lift K", k, "arbitrary tails verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    appendix = pinned(BASE, "ge-primal/verify.py")["appendix"]
    costs()
    coherence()
    exhaustive()
    rational()
