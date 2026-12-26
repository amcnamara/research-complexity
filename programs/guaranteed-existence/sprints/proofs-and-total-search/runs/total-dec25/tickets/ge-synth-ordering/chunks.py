"""Exact controls for sequential ordering on disjoint blocks."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product, permutations
from math import log2
from pathlib import Path
import runpy
import sys

parent = Path(__file__).resolve().parent.parent / "ge-primal"
for name, digest in (
        ("difference.py", "84934d1282b1e012c804de99b509e6a1d0976eeaf66efce59abddfff1c285047"),
        ("verify.py", "20868823505654ec13abc924848e40afefeb5b24712d6b006d676df6133cbe20")):
    assert sha256((parent / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(parent))
rec = runpy.run_path(str(parent / "difference.py"))
total, star = rec["total"], rec["star"]


def h(m):
    return sum(rec["counts"](m)[:2])


def schedule(n):
    sizes = []
    while n >= 16:
        a = (n+1)//2 + n//(n.bit_length()-1)
        sizes.append(a)
        n -= a
    return sizes+[n]


def counts(sizes):
    n, k = sum(sizes), len(sizes)
    prefix, count = 1, 0
    for a in sizes:
        count += prefix*h(a)
        prefix *= a
    return count+prefix*(h(k)+k*(n-k+2)-n)


def expansion(sizes):
    # The block order is fixed independently of the tournament.
    parts, start = [], 0
    for a in sizes:
        parts.append(list(range(start, start+a)))
        start += a
    for j, part in enumerate(parts):
        for roots in product(*parts[:j]):
            prefix = frozenset().union(*(star(p, i) for p, i in zip(parts, roots)))
            for c, w in total(part):
                yield c, w | prefix
    for roots in product(*parts):
        prefix = frozenset().union(*(star(p, i) for p, i in zip(parts, roots)))
        for c, w in total(list(roots)):
            yield c, w | prefix
        for i in roots:
            word = prefix | star(roots, i)
            for p, j in zip(parts, roots):
                if i == j:
                    continue
                for u in p:
                    if u != j:
                        yield 1, word | {(u, i)}
                        word = word | {(i, u)}
            yield 1, word


def bitmasks(sizes):
    labels = range(sum(sizes))
    pairs = {e: 1 << i for i, e in enumerate(combinations(labels, 2))}
    for c, w in expansion(sizes):
        assert (any(star(labels, i) <= w for i in labels)
                or any((a, b) in w and (b, d) in w and (d, a) in w
                       for a, b, d in permutations(labels, 3)))
        pos = sum(pairs[a, b] for a, b in w if a < b)
        neg = sum(pairs[b, a] for a, b in w if a > b)
        assert not pos & neg
        yield c, pos, neg


def check(sizes):
    n = sum(sizes)
    terms = list(bitmasks(sizes))
    full = {(p, q) for c, p, q in terms}
    assert len(full) == len(terms) == counts(sizes)
    assert all(abs(c) == 1 for c, _, _ in terms)
    deg = max((p | q).bit_count() for p, q in full)
    assert deg <= 2*n
    if n == 6:
        assert len(terms) == 52 and deg == 8 and all(c == 1 for c, _, _ in terms)
        assert all(sum(1 for p, q in full if (x & p) == p and not x & q) == 1
                   for x in range(1 << 15))
        print("six-label widths", dict(sorted(Counter((p | q).bit_count()
                                                       for p, q in full).items())))
    # Duplicates are already checked. Sum products over compatible pairs.
    terms.append((-1, 0, 0))
    residual = sum(c*d << (2*deg-(p | r | q | s).bit_count())
                   for c, p, q in terms for d, r, s in terms if not ((p & s) or (q & r)))
    assert residual == 0
    print(sizes, len(full), "degree", deg)


if __name__ == "__main__":
    for test in ([4, 1, 1], [1, 1, 1, 1, 1, 1, 1], [4, 4], [7, 2, 3],
                 [3, 3, 2, 1], [3, 1, 2, 1, 2, 1], [5, 4, 1, 1, 1], schedule(16)):
        check(test)
    for power in (5, 8, 12, 20, 40, 80):
        n = 2**power
        sizes = schedule(n)
        count = counts(sizes)
        print("log size, blocks, log2 cost minus (L^2-L)/2",
              power, len(sizes), round(log2(count)-(power**2-power)/2, 5))
