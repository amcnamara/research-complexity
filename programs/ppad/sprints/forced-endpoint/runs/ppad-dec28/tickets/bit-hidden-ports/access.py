"""Finite checks for the signed-pair control, the triple test and symmetric switches.
Run under python3 -B with assertions on. Graph queries are simulated locally.
"""

from collections import Counter
from itertools import combinations, permutations, product
from math import factorial
from random import Random

from seam import S, tiles, answer


def insert(slot, tag):
    """Left and right boxes on the bottom seam. At side 36 the exterior
    endpoint lies at the right end of the left bottom wall."""
    left = tiles["ordinary"](S, (0, 0, 0, 0))
    right = left.copy()
    left[S-1, 0], left[S, 0], right[0, 0] = 0, 1, 1
    left.update(answer(S))
    if slot is not None:
        for j in (8*slot+2, 8*slot+6):
            left[S, j], left[S, j+1] = tag, 1-tag
            right[0, j], right[0, j+1] = tag, 1-tag
    assert all(left[S, y] == right[0, y] for y in range(S+1))
    lf, lp = tiles["inspect"](left)
    rf, rp = tiles["inspect"](right)
    d = (2*tag-1)*2*int(slot is not None)
    assert len(lp) == 1+abs(d) and len(rp) == abs(d)
    assert sum(lf) == 1-d and sum(rf) == d
    assert len(lf) == 3+abs(d) and len(rf) == abs(d)
    assert dict(lp)[S-1] == 1
    return left


def prices():
    base = insert(None, 0)
    supports = []
    for j in range(4):
        for z in (0, 1):
            changed = {p for p, c in insert(j, z).items() if c != base[p]}
            assert len(changed) == 4
            if z:
                assert changed == supports[-1]
            else:
                assert not any(changed & earlier for earlier in supports)
                supports.append(changed)
    return len(supports)


def majority():
    """Check the conditional conversion to unanimous tags. Simulate the
    zero-versus-one output with either permitted number of accepting names."""
    counts = 0
    for length in (1, 3):
        for votes in product((0, 1), repeat=length):
            triples = list(combinations(range(length), 3))
            truth = int(sum(votes)*2 > length)
            for multiplicity in (1, 3):
                replies = [int(bool(triples))]*multiplicity
                active = [int(sum(votes[i] for i in t) >= 2) for t in triples]
                active += [z for z in votes for flag in replies if not flag]
                assert len(active) in (1, 3) and set(active) == {truth}
                counts += 1
    return counts


def check_graph(m, inverse, erased):
    """F and P come from a map of columns to rows. Test all nonzero vertices."""
    n = 4*m
    f = [0]*n
    for j, row in enumerate(inverse):
        if j not in erased:
            f[row] = j
    color = lambda i: int(i >= 2*m)
    col_color = lambda j: int(m < j <= 2*m)
    # Use integer names in a power-of-two graph with colour as high bit.
    half = 1 << (2*n).bit_length()
    a = lambda i: color(i)*half+1+i
    b = lambda j: col_color(j)*half+1+n+j
    assert len({0} | {a(i) for i in range(n)} | {b(j) for j in range(1, n)}) == 2*n
    pred, succ = list(range(2*half)), list(range(2*half))
    succ[0] = a(0)
    for i, j in enumerate(f):
        pred[a(i)] = b(i) if i else 0
        if j:
            succ[a(i)] = b(j)
    for j in range(1, n):
        succ[b(j)] = a(j)
        if j not in erased:
            pred[b(j)] = a(inverse[j])
    assert pred[0] == 0 and succ[0] and not pred[succ[0]]
    ends = {v for v in range(1, 2*half) if (pred[succ[v]] == v) != (succ[pred[v]] == v)}
    assert len(ends) == 1+2*len(erased)
    assert {v//half for v in ends} == {color(inverse[0])}
    return tuple(f), tuple(None if j in erased else i for j, i in enumerate(inverse) if j)


def swap(f, j):
    g = list(f)
    g[0], g[j] = g[j], g[0]
    return tuple(g)


def audit(m, f, h, check_all):
    color = f[0]//(2*m)
    base = check_graph(m, f, set())
    changes = [j for j in range(2*m+1, 4*m) if f[j]//(2*m) != color]
    assert len(changes) == m
    for j in changes:
        other = swap(f, j)
        assert swap(other, j) == f
        alt = check_graph(m, other, set())
        assert {i for i in range(4*m) if base[0][i] != alt[0][i]} == {f[0], f[j]}
        assert {i+1 for i in range(4*m-1) if base[1][i] != alt[1][i]} == {j}
    times = Counter()
    for start in range(m):
        chosen = [m*color+1+(start+k) % m for k in range(h)]
        times.update(chosen)
        expected = check_graph(m, f, set(chosen))
        roots = {f[j] for j in [0]+chosen}
        assert len(roots) == h+1
        for j in [0]+chosen:
            control = swap(f, j)
            assert control[0]//(2*m) == color and swap(control, j) == f
            assert check_graph(m, control, set(chosen)) == expected
            if check_all:
                for sub in combinations(range(4*m), 2):
                    # Marked forward reads include the root. Charge all
                    # possible second and third forward reads in this test.
                    touched = {control[0], *sub}
                    if not any(control[k] in touched for k in chosen):
                        assert (touched & roots) == {f[j]}
    assert sorted(times.values()) == [h]*m
    return len(changes), m*(h+1)


def controls(m):
    for f in permutations(range(4*m)):
        if (all(i < 2*m for i in f[1:m+1]) and
                all(i >= 2*m for i in f[m+1:2*m+1])):
            yield f


def switches():
    n = pair = replay = 0
    for m in (1, 2):
        domain = tuple(controls(m))
        assert len(domain) == (factorial(2*m)//factorial(m))**2*factorial(2*m)
        n += len(domain)
        for f in domain:
            for h in range(1, m+1):
                s, d = audit(m, f, h, True)
                pair += s
                replay += d
    print("controls, directed switches (with repetitions), deletion trials", n, pair, replay)
    m = 13
    rng = Random(0)
    for _ in range(32):
        a = list(range(2*m))
        b = list(range(2*m, 4*m))
        rng.shuffle(a)
        rng.shuffle(b)
        pool = a[m:]+b[m:]
        rng.shuffle(pool)
        f = tuple([pool[0]]+a[:m]+b[:m]+pool[1:])
        assert audit(m, f, 11, False) == (13, 156)
    print("large controls, deletion trials", 32, 32*156)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    print("disjoint slots", prices(), "majority conversions", majority())
    switches()
