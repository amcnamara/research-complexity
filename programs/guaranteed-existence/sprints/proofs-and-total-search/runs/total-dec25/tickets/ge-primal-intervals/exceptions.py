"""Check actual signed lists for split and low-indegree extensions."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys
from subprocess import check_output
from tempfile import TemporaryDirectory

import coherent as co


def add(table, c, edges):
    if all((v, u) not in edges for u, v in edges):
        table[frozenset(edges)] += c


def fixed(v, b, k, large=None):
    a = tuple(i for i in v if i not in b)
    g = co.listing(v, k) if large is None else large
    h = co.listing(a, k)
    out = g.copy()
    out.update(h)
    for e, c in h.items():
        for x in b:
            add(out, -c, e | co.star(v, x))
    for e, c in g.items():
        for f, z in h.items():
            add(out, -c*z, e | f)
        for i in a:
            add(out, -c, e | co.star(a, i))
    for i in a:
        prefix = co.star(a, i)
        for z, f in total(list(b)+[i]):
            add(out, z, prefix | f)
        for x in b:
            win = prefix | co.star(b+(i,), x)
            for u in a:
                if u != i:
                    add(out, 1, win | {(u, x)})
                    win |= {(x, u)}
    return co.compact(out)


def low(v, h):
    """For every consistent intersection use the first vertex's row."""
    out = Counter()
    for roots in co.subsets(v, 1, min(2*h+1, len(v))):
        sign = (-1)**(len(roots)+1)
        rest = set(v)-set(roots)
        for bits in range(1 << comb(len(roots), 2)):
            internal = co.tournament(roots, bits)
            budget = [h-sum(b == i for _, b in internal) for i in roots]
            if min(budget) < 0:
                continue
            options = [list(co.subsets(sorted(rest), 0, t)) for t in budget]
            for preds in product(*options):
                rows = set(internal)
                for i, group in zip(roots, preds):
                    rows.update((b, i) if b in group else (i, b) for b in rest)
                x = roots[0]
                before = sorted(u for u, w in rows if w == x)
                after = sorted(w for u, w in rows if u == x)
                if not before:
                    continue
                for z, f in total(before):
                    add(out, sign*z, rows | f)
                for i in before:
                    win = rows | co.star(before, i)
                    for u in after:
                        add(out, sign, win | {(u, i)})
                        win |= {(i, u)}
    return co.compact(out)


def array(labels, table, cap):
    bits = {pair: 1 << j for j, pair in enumerate(combinations(labels, 2))}
    size = 1 << len(bits)
    result = [0]*size
    for e, c in table.items():
        assert len(e) <= cap and co.cycle(e)
        fixed = sum(bits[i, j] for i, j in e if i < j)
        free = size-1-fixed-sum(bits[j, i] for i, j in e if j < i)
        mask = free
        while True:
            result[fixed | mask] += c
            if not mask:
                break
            mask = (mask-1) & free
    return result


def audit():
    n, k = 6, 3
    v = tuple(range(n))
    a, b = v[:4], v[4:]
    p = fixed(v, b, k)
    f = array(v, p, n+len(a))
    g = array(v, co.listing(v, k), n)
    h = array(v, co.listing(a, k), len(a))
    u = [low(v, t) for t in (1, 2)]
    z = [array(v, table, comb(n, 2)) for table in u]
    wider = exact = 0
    for bits, val in enumerate(f):
        edges = co.tournament(v, bits)
        dv = min(sum(b == i for _, b in edges) for i in v)
        target = int(dv > 0)
        ta = int(all(any((j, i) in edges for j in a) for i in a))
        assert target-val == (target-g[bits])*(ta-h[bits])
        top = co.ranked_size(v, edges)
        small = co.ranked_size(a, edges) <= k
        if top <= k or small:
            exact += 1
            wider += int(small and top > k)
            assert val == target
        for t in (1, 2):
            assert z[t-1][bits] == target*int(dv <= t)
    print("checked", len(f), "fixed union", exact, "added", wider)
    for name, table in zip(("split", "h=1", "h=2"), (p, *u)):
        print(name, "support", len(table), "mass", sum(map(abs, table.values())),
              "degree", max(map(len, table)), "peak", max(map(abs, table.values())))


def joint_control():
    from joint import at_center
    from regular import regular
    n, k = 9, 3
    v = tuple(range(n))
    numerator, den = at_center(v, k, n)
    g = Counter({e: Fraction(c, den) for e, c in numerator.items()})
    b = (0, 1)
    a = v[2:]
    j = fixed(v, b, k, g)
    ell = low(v, 1)
    assert all(len(e) <= n+len(a) and co.cycle(e) for e in j)
    cases = []
    first = next(regular(7))
    witness = {(i+2, x+2) for i, x in first} | {(i, x) for i in a for x in b} | {(0, 1)}
    cases.append(("miss", witness, 0))
    cases.append(("regular", next(regular(9)), 1))
    for index in range(7):
        # Top of A is a cycle. The two fixed exceptional rows need not respect this cut.
        top = a[:3]
        x = {(2, 3), (3, 4), (4, 2)} | {(i, z) for i in top for z in a[3:]}
        x |= co.tournament(a[3:], 13*index)
        x |= {(i, z) if (i+z+index)%3 else (z, i) for i in b for z in a}
        x |= {(0, 1)}
        cases.append(("split", x, 1))
    for name, x, expected in cases:
        assert len(x) == comb(n, 2)
        first_sum = co.score(j, x)
        second_sum = co.score(ell, x)
        assert first_sum + (1-first_sum)*second_sum == expected, name
    print("joint cases", len(cases), "including failure on a regular seven above two")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        for name in ("verify.py", "difference.py"):
            src = check_output(["git", "show", co.BASE+":"+co.ROOT+"ge-primal/"+name])
            (Path(tmp)/name).write_bytes(src)
        sys.path.insert(0, tmp)
        from difference import total
        from verify import appendix
        co.appendix = appendix
        audit()
        joint_control()
