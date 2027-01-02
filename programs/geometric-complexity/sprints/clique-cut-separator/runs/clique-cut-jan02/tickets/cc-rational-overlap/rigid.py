"""Finite structural controls for the three high digits and the exact signs."""
from collections import defaultdict
from itertools import combinations
from math import factorial
from random import Random
from pathlib import Path
import sys
from directions import inverse, operators
from slice import transfer
from faces import trade, total

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cc-rational-ordered"))
from boxes import base


def tree(R, markers, fillers):
    k = 3*R
    a, b = markers[:2]
    F = fillers[:R-1]
    y, z = fillers[R-1:R+1]
    A = set(F) | {a}
    changes = [None]+[(F[0], j) for j in sorted(set(range(k))-A)]
    changes += [(u, y) for u in F[1:]]+[(a, b)]
    assert len(changes) == k

    def changed(*indices):
        C = A.copy()
        for l in indices:
            u, v = changes[l]
            assert u in C and v not in C
            C.remove(u)
            C.add(v)
        assert len(C) == R
        return C

    masks = [A]+[changed(i) for i in range(1, k)]
    partners = []
    doubles = []
    for i in range(1, k):
        u, v = changes[i]
        if u == a:
            c = F[0], y
        elif u == F[0] and v == y:
            c = a, b
        elif u == F[0]:
            c = F[1], y
        else:
            c = F[0], z
        j = changes.index(c)
        partners.append(j)
        doubles.append(changed(i, j))
    return masks, doubles, partners


def gram(weighted):
    G = defaultdict(int)
    for amount, A in weighted:
        for i in A:
            for j in A:
                if i <= j:
                    G[i, j] += amount
    return dict(G)


def check(R, m, verify_space):
    k = 3*R
    markers = [0, 1]
    F = list(range(2+2*m, k))
    sides = [({2+2*i}, {3+2*i}) for i in range(m)]
    masks, doubles, partners = tree(R, markers, F)
    for A in masks+doubles:
        lo = len(A.intersection(markers))+sum(min(len(x & A), len(y & A)) for x, y in sides)
        hi = len(A.intersection(markers))+sum(max(len(x & A), len(y & A)) for x, y in sides)
        assert 1 <= lo <= hi <= 2

    inv = inverse([[int(i in A) for A in masks] for i in range(k)])
    for i, (A, j) in enumerate(zip(doubles, partners), 1):
        v = [sum(row[u] for u in A) for row in inv]
        assert v == [int(a == i)+int(a == j)-int(a == 0) for a in range(k)]
    layers = [gram((1, A) for A in masks),
              gram(enumerate(masks, start=1)),
              gram([(2**R, masks[0])]+[(1, A) for A in doubles])]
    if verify_space:
        # Linear test directly on the three physical integer matrices.
        found = operators(k, layers)
        assert found == [[[int(i == j) for j in range(k)] for i in range(k)]]
    return layers


def trap():
    m = 11
    R = 2*m
    k = 3*R
    layers = check(R, m, False)
    F = list(range(2+2*m, k))
    sides = [({2+2*i}, {3+2*i}) for i in range(m)]
    H = base(R, set(F), {0, 1}, sides)
    # Reduced width for replay. Factorial bounds are checked against its actual bits.
    w = 65536
    L = 1 << (w//8)
    C = 1 << (w//32)
    assert C > factorial(k) and C**13 > k**3*factorial(k*(k-1)//2)
    center = {e: C**14*v+sum(L**i*G.get(e, 0) for i, G in enumerate(layers, 4))
              for e, v in H.items()}
    Y = {e: int(max(e) < 3) for e in combinations(range(9), 2)}
    zero = dict.fromkeys(Y, 0)
    neg = zero | {(1, 4): -1}
    bad = zero | {(0, 1): 1}
    selected = [2+2*i for i in range(m)]
    all_pairs = list(combinations(range(k), 2))
    seen = 0
    for small in (Y, zero, neg, bad):
        P, _ = transfer(3, small)
        changes = []
        for idx, val in P.items():
            endpoints = [0, 1] if not idx else [selected[j] for j in idx]
            if len(idx) == 1:
                endpoints.append(0)
            changes.append((val, trade(*endpoints, *F[:2])))
        delta = total(*changes)
        image = total((1, center), (1, delta))
        assert set(image) == set(all_pairs) and min(image.values()) > 0
        assert max(image.values()).bit_length() < w
        assert all(sum(v for e, v in delta.items() if i in e) == 0 for i in range(k))
        for mask in range(1 << m):
            S = {0, 1} | {selected[i]+1-((mask >> i) & 1) for i in range(m)}
            val = sum(v for (i, j), v in delta.items() if i in S and j in S)
            assert val == sum(v for e, v in P.items() if all((mask >> j) & 1 for j in e))
            seen += 1
    low_bound = C**14*2**k+C**9
    assert 2*k*C*low_bound < L**4
    assert all(2*k*C*max(G.values()) < L for G in layers)
    return seen


def digits():
    rng = Random(947)
    count = 0
    for i in range(5, 100):
        L = 1 << i
        for _ in range(100):
            low = rng.randrange(-L**4+1, L**4)
            high = [rng.randrange(-L+1, L) for _ in range(3)]
            carry = low+sum(v*L**j for j, v in enumerate(high, 4))
            assert (carry == 0) == (low == 0 and not any(high))
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for r in (4, 5, 6):
        check(r, r-2, True)
        print("Scalar operators at size", r, flush=True)
    print("Preserved designated losses", trap())
    print("Signed digit checks", digits())
