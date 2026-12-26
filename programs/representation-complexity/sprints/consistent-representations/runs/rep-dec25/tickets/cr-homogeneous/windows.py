"""Deterministic finite tests for the stationary purification construction."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from random import Random
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cr-width"))
from forest import decompose, hull, paths, trees
from slots import coalesce, exits, min_cut


def selected(tree, m, b):
    # m slots, b bits each, one output leaf
    g = [list(range(b*j, b*j+b)) for j in range(m)]
    pos = paths(tree)
    hs = [hull([pos[i] for i in group]) for group in g]
    high = 0
    for e in set().union(*hs):
        if not e:
            continue
        z = [pos[i].startswith(e) for i in range(m*b)]
        high = max(high, sum(s != t for s, t in zip(z, z[1:])))
    picked = decompose(pos, g)[0]
    assert 2*m <= 3*high*len(picked)
    eligible = []
    for i in picked:
        others = [pos[b*j] for j in picked if j != i] + [pos[m*b]]
        if exits(hs[i], others) <= 2:
            eligible.append(i)
    assert 2*len(eligible) >= len(picked)+1
    active = {m*b}.union(*(g[i] for i in eligible))
    cnt = 0
    for n in range(1, min(3, len(eligible))+1):
        for mask in combinations(eligible, n):
            left = set().union(*(g[i] for i in mask))
            assert min(min_cut(tree, left, active-left)) <= 2*n
            cnt += 1
    return cnt, len(picked)-len(eligible)


def packing():
    cuts = bad = 0
    for tree in trees(tuple(range(7))):
        c, n = selected(tree, 3, 2)
        cuts += c
        bad += n
    assert bad > 0
    rng = Random(8217)
    for j in range(60):
        slots = [coalesce(range(3*i, 3*i+3), rng) for i in range(10)]
        a = j % 11
        tree = (coalesce(slots[:a]+list(range(3*a, 30)), rng), 30)
        c, n = selected(tree, 10, 3)
        cuts += c
        bad += n
    print("trees, subset cuts, excluded high-degree slots", 10395+60, cuts, bad)


# Three controls and one payload bit per symbol. Inactive slots are H's.
PAIRS = ("HY", "+-", "AB", "XR", "SF", "Z_")
CODE = {c: (j, i) for j, pair in enumerate(PAIRS) for i, c in enumerate(pair)
        if c != "_"}


def controls(word):
    return [CODE[c][0] for c in word]


def load(M, depth, label):
    out = "".join("HY"[int(x)] for x in label)
    for j in range(depth):
        out += "H"
        for row in M:
            for a in row:
                digit = (abs(a) >> j) & 1
                out += ("+-" if not digit else "++" if a > 0 else "--") + "X"
            out += "Y"
    return out + "R"


def run(word, x, flags=2):
    y = [F(0)]*(flags*len(x))
    for c in word[:-1]:
        if c == "H":
            y = [z/2 for z in y]
        elif c == "X":
            x = x[1:] + x[:1]
        elif c == "Y":
            y = y[1:] + y[:1]
        elif c in "+-":
            y[0] += x[0]*F(1 if c == "+" else -1, 4)
        else:
            raise ValueError(c)
    assert word[-1] == "R"
    return [y[i:i+len(x)] for i in range(0, len(y), len(x))]


def loader():
    rng = Random(3312)
    for d in (3, 4):
        for depth in (1, 2, 5, 9):
            n = 2**depth
            ms = [[[rng.randrange(1-n, n) for _ in range(d)] for _ in range(2*d)]
                  for _ in range(8)]
            ms[0] = ms[1]
            words = [load(m, depth, format(i, "03b")) for i, m in enumerate(ms)]
            assert len(set(words)) == 8 and all(controls(w) == controls(words[0]) for w in words)
            for m, w in zip(ms, words):
                assert len(w) == 4+depth*(1+2*d*(3*d+1))
                for i in range(d):
                    x = [F(i == j) for j in range(d)]
                    f = run("H"*len(w)+w, x)
                    assert f[0]+f[1] == [F(row[i], n) for row in m]
    # The old Frobenius sum included two full idles and half-size additions.
    h, d = 216, 72
    total = (h+1+2*d + d + F(2*d, 4) + 2*h + 2*h + F(2, 16) + 4)
    assert 2*h*total < 1024**2
    print("basis tests and scaled trace criterion", 224, 2*h*total)


def checks():
    count = 0
    for n in range(4, 11, 2):
        for offset in (0, 1):
            for bits in product(range(2), repeat=n):
                state = 0
                for i in range(offset, n-offset):
                    # Raw partial swaps on the initial three coordinates.
                    t = 1+bits[i]
                    state = t if state == 0 else 0 if state == t else -1
                assert (state == 0) == all(bits[i] == bits[i+1]
                                           for i in range(offset, n-offset, 2))
                count += 1
        for side in product(range(2), repeat=n):
            if len(set(side)) < 2:
                continue
            x = [i for i in range(n-1) if side[i] != side[i+1]]
            assert max(sum(i % 2 == j for i in x) for j in (0, 1)) >= len(x)/2
    print("pair words", count)


def success():
    # Miniature depolarizing instrument on two classical coordinates.
    # S, F have strength 1/4, Z is the positive remainder, all scaled by 4.
    S, T, Z = (1, 1, 0, 0), (1, 0, 0, 0), (0, 1, 2, 2)
    ops = (S, T, Z)
    w = F(1, 4)**2 / 2
    cells = {}
    for word in product(range(3), repeat=7):
        x, y = 1, 1
        for i in word:
            a, b, c, d = ops[i]
            x, y = a*x+b*y, c*x+d*y
        prob = F(x+y, 2*4**len(word))
        z = list(word)
        factors = []
        for i in (0, 3):
            if word[i] == 0 and word[i+2] == 1:
                z[i+1] = -1
                factors.append(F(ops[word[i+1]][0], 2))
        cells.setdefault(tuple(z), []).append((prob, factors))
    p = [F(0)]*3
    for z, items in cells.items():
        total = sum(m for m, _ in items)
        p[z.count(-1)] += total
        for m, f in items:
            mass = total
            for a in f:
                mass *= a
            assert m == mass
    assert p == [(1-w)**2, 2*w*(1-w), w**2]
    print("two trial count law", p)


def clock_and_compression():
    for n in range(1, 57):
        for phase in range(5):
            t = [i for i in range(n) if (phase+i) % 5 == 4]
            starts = [i for i in range(n-3) if (phase+i) % 5 == 0]
            assert len(t) >= n//5 and len(starts) >= n//5-1
    # Disjoint point masses as phases. The factor five in the squared
    # affinity bound is necessary if the proposal is their mixture.
    assert 5*F(1, 5) == 1 > F(1, 5)
    rng = np.random.default_rng(912)
    count = 0
    for d in (2, 3):
        for b in range(1, 5):
            a = rng.normal(size=(b, 2, 3, d, d)) + 1j*rng.normal(size=(b, 2, 3, d, d))
            tables = []
            for word in product(range(2), repeat=b):
                M = np.eye(d)[None]
                for i, bit in enumerate(word):
                    M = (a[i, bit, :, None] @ M[None]).reshape(-1, d, d)
                M = M.reshape(-1, d*d)
                _, s, V = np.linalg.svd(M, full_matrices=False)
                R = np.zeros((d*d, d*d), dtype=complex)
                R[:len(s)] = s[:, None]*V
                assert np.allclose(M.conj().T @ M, R.conj().T @ R)
                tables.append(R.reshape(d*d, d, d))
                count += 1
            for tensor in np.stack(tables, axis=1):
                for j in range(b+1):
                    A = tensor.transpose(2, 0, 1).reshape(d*2**j, -1)
                    assert np.linalg.matrix_rank(A) <= d*2**(b//2)
    print("phase checks and Kraus tables", 280, count)


if __name__ == "__main__":
    packing()
    loader()
    checks()
    success()
    clock_and_compression()
