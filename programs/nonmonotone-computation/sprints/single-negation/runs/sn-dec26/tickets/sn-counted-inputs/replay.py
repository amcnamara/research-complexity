"""Small-dimension replay of (1)–(6) on the actual raw coordinates.

N = 13**4. Labels have size two and squares have side three.
These choices exercise the logical properties, not the asymptotic rho bound.
"""
from itertools import combinations, product
from random import Random


Q, H = 13, 3
N = Q**4
FULL = (1 << N) - 1
SYMBOL_PAIRS = list(combinations(range(Q), 2))
T = Q * len(SYMBOL_PAIRS)
MARKERS = (1 << T) - 1
BLOCKS = 2 + 2*T
assert BLOCKS * H**2 <= N


def mask(indices):
    out = 0
    for i in indices:
        out |= 1 << i
    return out


def polynomial(i):
    # Coefficients are the base-13 digits. Different cubics agree at
    # at most three evaluation points. Two pairs have four cross
    # comparisons, so some point separates both pairs (13 > 4*3).
    coefs = [(i // Q**j) % Q for j in range(4)]
    return tuple(sum(a * r**j for j, a in enumerate(coefs)) % Q for r in range(Q))


VALUES = [polynomial(i) for i in range(N)]
assert len(set(VALUES)) == N
CLASSES = [[0]*Q for _ in range(Q)]
for pos, signature in enumerate(VALUES):
    for r, symbol in enumerate(signature):
        CLASSES[r][symbol] |= 1 << pos
# Each separating set is the union of two symbol classes at one point.
SETS = [table[a] | table[b] for table in CLASSES for a, b in SYMBOL_PAIRS]


def contain(e):
    pair = mask(e)
    return mask(r for r, group in enumerate(SETS) if group & pair == pair)


def touch(label):
    fixed = mask(label)
    return mask(r for r, group in enumerate(SETS) if group & fixed)


def active_pair(word, flags):
    """Evaluate K by intersecting bit sets of eligible partners.

    At each evaluation point with symbol a at i, remove every position
    in a disabled set containing i. The intersection leaves exactly
    partners j for which all flags of E_{i,j} are set.
    """
    permitted = []
    for r in range(Q):
        allowed = [FULL]*Q
        for idx, (a, b) in enumerate(SYMBOL_PAIRS, r * len(SYMBOL_PAIRS)):
            if not (flags >> idx) & 1:
                keep = FULL ^ SETS[idx]
                allowed[a] &= keep
                allowed[b] &= keep
        permitted.append(allowed)
    for i, symbols in enumerate(VALUES):
        if not (word >> i) & 1:
            continue
        candidates = word ^ (1 << i)
        for r, a in enumerate(symbols):
            candidates &= permitted[r][a]
            if not candidates:
                break
        if candidates:
            return True
    return False


def row(block, r):
    start = H*H*block + H*r
    return set(range(start, start+H))


def decode(v):
    return mask(b for b in range(BLOCKS)
                if any(v & mask(row(b, r)) == mask(row(b, r)) for r in range(H)))


def project(e, label, positive, rng):
    assert len(e) == len(label) == 2 and not (e & label)
    if positive:
        p, q = contain(e), MARKERS ^ touch(label)
    else:
        p, q = touch(label), MARKERS ^ contain(e)
    fixed = p << 2 | q << (2+T)
    # Sample the same choices for all four seeds before seeing the seed.
    choices = []
    for block in range(BLOCKS):
        rows = [row(block, r) for r in range(H)]
        if positive:
            chosen = rng.choice([z for z in rows if not (z & e)])
        else:
            chosen = {rng.choice(sorted(z-e)) for z in rows}
        choices.append(mask(chosen))
    by_seed = {}
    for seed in range(4):
        desired = fixed | seed
        word = mask(label)
        for b, cells in enumerate(choices):
            if bool((desired >> b) & 1) == positive:
                word |= cells
        if not positive:
            word ^= FULL
        assert word & mask(e) == (0 if positive else mask(e))
        assert decode(word) == desired
        by_seed[seed] = word
    assert by_seed[0] == by_seed[1] & by_seed[2]
    assert by_seed[3] == by_seed[1] | by_seed[2]
    return by_seed


def evaluate(v):
    decoded = decode(v)
    x, y = bool(decoded & 1), bool(decoded & 2)
    p = decoded >> 2 & MARKERS
    q = decoded >> (2+T)
    k = active_pair(v, p)
    l = not active_pair(FULL ^ v, MARKERS ^ q)
    # Seed guard y, continuation xy OR ((x OR y) AND z), answer x.
    guard = k or (y and l)
    a = (x and y) or k
    d = a or ((x or y) and l)
    answer = a or (d and not guard)
    assert answer == ((x and y) or k or (x and l))
    return k, l, guard, d and not a, decoded


def marker_pair(start, positive):
    for r in range(T):
        b = start+r
        a, j, k = sorted(row(b, 0))
        e = {a, j} if positive else {a, min(row(b, 1))}
        if (contain(e) >> r) & 1 == 0:
            return e, {k, min(row(b, 2))}, b
    raise AssertionError("missing marker example")


def replay():
    rng = Random(4717)
    tests = 0
    changes = []
    for positive in (True, False):
        seed = 1 if positive else 2
        data = ({9, 10}, {11, 15}, 1) if positive else ({9, 12}, {15, 17}, 1)
        marker = marker_pair(2 if positive else 2+T, positive)
        for e, label, target in (data, marker, ({0, 18}, {3, 4}, None),
                                 ({H*H*(2+T), N-1}, {10, 30}, None),
                                 ({N-1, N-2}, {0, 20}, None)):
            v = project(e, label, positive, rng)[seed]
            k, l, g, pivot, initial = evaluate(v)
            assert (k, l, g, pivot) == (False, True, not positive, True)
            for z in product((False, True), repeat=2):
                new = (v & ~mask(e)) | mask(i for i, b in zip(sorted(e), z) if not b)
                k1, l1, g1, _, after = evaluate(new)
                if all(bit != positive for bit in z):
                    assert g1 != g
                    assert k1 if positive else not (k1 or l1)
                    if target is not None:
                        assert (initial ^ after) & (1 << target)
                        changes.append((positive, target))
                tests += 1
    assert len(changes) == 4
    print("inputs, sets, squares, image tests", N, T, BLOCKS, tests)
    print("forced changes (positive sign, decoded block index)", changes)


if __name__ == "__main__":
    replay()
