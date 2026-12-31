"""Exact tests for binary.md. All matrix tests run on every matrix unit."""
from itertools import product
from math import comb

TWO = range(2)
FOUR = range(4)
ID = ((1, 0), (0, 1))
P = (ID, ((2, 1), (1, 1)))
Q = (ID, ((1, 0), (2, 1)))
C = ((1, -2), (0, 1))
CI = ((1, 2), (0, 1))
G = ((1, 1), (1, 2))
GI = ((2, -1), (-1, 1))
PATHS = list(product(TWO, repeat=3))  # summand, address, output factors


def check_stage():
    for i, r, k, e in product(TWO, repeat=4):
        assert sum(C[s][i]*CI[r][s]*G[k][b]*GI[b][e]
                   for s, b in product(TWO, repeat=2)) == int(i == r and k == e)


def decompose(U):
    # Return symmetric matrices M0,M1 with sum P_l M_l Q_l^T = 3U.
    # The factor three clears a denominator in the right inverse.
    t = U[0][1]-U[1][0]
    M1 = ((t, 0), (0, 0))
    M0 = tuple(tuple(3*U[i][j]-t*P[1][i][0]*Q[1][j][0] for j in TWO) for i in TWO)
    assert M0[0][1] == M0[1][0]
    M = (M0, M1)
    for i, j in product(TWO, repeat=2):
        assert sum(P[l][i][v]*M[l][v][w]*Q[l][j][w]
                   for l, v, w in product(TWO, repeat=3)) == 3*U[i][j]
    return M


def dictionary_on_unit(row, col):
    mats = {}
    for r, k in product(TWO, repeat=2):
        U = tuple(tuple(int(2*r+i == row and 2*k+j == col) for j in TWO) for i in TWO)
        mats[r, k] = decompose(U)
    D = {}
    for l, s, b in PATHS:
        def entry(i, j):
            return sum(CI[r][s]*G[k][b]*mats[r, k][l][i][j]
                       for r, k in product(TWO, repeat=2))
        x, y, z = entry(0, 0), entry(0, 1), entry(1, 1)
        assert entry(1, 0) == y
        for label, value in enumerate((x, y, z, x-z, x+y)):
            D[l, s, b, label] = value
    return D


def binary(bit):
    # Each decoder column is a vector of weights for BOTH answers.
    return {(0, 0): {},
            (1, 0): {0: (1, 0), 1: (0, 1)},
            (0, 1): {1: (1, 0), 2: (0, 1)},
            (1, 1): {3: (0, -1), 4: (1, 1)}}[bit]


def query(a):
    active, count, signs, cases = {}, 0, set(), set()
    for l, s, b in PATHS:
        ys = [sum(C[s][r]*P[l][v][i]*a[2*r+v]
                  for r, v in product(TWO, repeat=2)) for i in TWO]
        assert all(abs(y) < 2048 for y in ys)
        signs.update((y > 0)-(y < 0) for y in ys)
        for h in range(12):
            w = 2**h if h < 11 else -2048
            bit = tuple((y % 4096 >> h) & 1 for y in ys)
            cases.add(bit)
            for label, decoder in binary(bit).items():
                count += 1
                out = active.setdefault((l, s, b, label), [0]*4)
                for e, j in product(TWO, repeat=2):
                    out[2*e+j] += GI[b][e]*w*sum(Q[l][j][f]*decoder[f] for f in TWO)
    assert len(active) <= count <= 2*12*len(PATHS)
    return active, count, signs, cases


def test_union():
    check_stage()
    units = {(i, j): dictionary_on_unit(i, j) for i, j in product(FOUR, repeat=2)}
    assert all(len(d) == 40 for d in units.values())
    # Count one extra offset reading. Every original matrix now has full support.
    offset = 1+max(abs(x) for d in units.values() for x in d.values())
    assert 40+1 <= 4**3
    queries = list(product(FOUR, repeat=4))
    queries.extend(product((0, 1, 127, 128, 254, 255), repeat=4))
    queries = sorted(set(queries))
    max_union = max_sum = 0
    shared = overlap = False
    signs, cases = set(), set()
    for a in queries:
        active, count, sig, bits = query(a)
        signs.update(sig)
        cases.update(bits)
        max_union = max(max_union, len(active))
        max_sum = max(max_sum, count)
        overlap |= count > len(active) > 0
        shared |= any(all(y for y in v) for v in active.values())
        cancel = [-sum(v[e] for v in active.values()) for e in FOUR]
        for (i, j), D in units.items():
            for e in FOUR:
                val = offset*cancel[e]+sum((D[key]+offset)*v[e] for key, v in active.items())
                assert val == 3*a[i]*(j == e)
    assert signs == {-1, 0, 1} and len(cases) == 4 and overlap and shared
    print(len(queries), "queries on all 16 units, 41 dense scalars,",
          "max union and max sum before offset", max_union, max_sum)


def test_masks():
    # Radius two test with the successful family a singleton on five signs.
    # The selected mask must depend on the query. A heavy group must split.
    words = list(product((-1, 1), repeat=5))
    masks = [words[0], words[-1]]
    good = words[-1]
    block, h = 3, 1
    labels = set()
    for start in range(0, 5, block):
        for i in range(start, min(start+block, 5)):
            for sign in (-2, 2):
                labels.add((start, i, sign))
    use = set()
    heavy = False
    for x in words:
        sigma = min(masks, key=lambda y: sum(a*b != c for a, b, c in zip(x, y, good)))
        use.add(sigma)
        approx = [a*b for a, b in zip(sigma, good)]
        need = [(i//block*block, i, a-b) for i, (a, b) in enumerate(zip(x, approx)) if a != b]
        assert len(need) <= 2 and all(z in labels for z in need)
        heavy |= any(sum(p == start for p, _, _ in need) > h for start in (0, 3))
        for _, i, value in need:
            approx[i] += value
        assert tuple(approx) == x
    assert len(use) == 2 and heavy
    # Adversarial concentration at vanishing error density. B=w^2, m=w^8,
    # k=w^4 imply b=w^3, h=w. Check the exact dictionary and probe estimates.
    for w in (8, 16, 32, 64, 128):
        B, m, k = w**2, w**8, w**4
        b, h = w*B, B//w
        patterns = sum(comb(b, i)*2**i for i in range(h+1))
        bits = (patterns-1).bit_length()
        batches = (m+b-1)//b+(k+h-1)//h
        assert batches*B*w <= 2*m
        print("mask table w, B, bits per block, batches", w, B, bits, batches)


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    test_union()
    test_masks()
