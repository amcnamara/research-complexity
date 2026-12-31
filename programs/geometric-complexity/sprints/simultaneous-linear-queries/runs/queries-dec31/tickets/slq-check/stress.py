"""Exact adverse tests. Two bits per bank, three register bits, one spare.
All prices in the score sweep have been multiplied by four.
"""
from itertools import combinations, product

BANK = range(2)
PAIRS = list(product(BANK, range(2, 4)))
WORDS = range(256)  # x, y, spare, U (least significant bit first)
BASE = 1
ORDER = [w for w in WORDS if w != BASE]
ZERO = (0,) * 4


def bit(w, i):
    return (w >> i) & 1


def plus(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def mul(c, x):
    return tuple(c * a for a in x)


# Mixed finite differences applied to each word indicator. They kill constants.
def atom(w):
    return tuple(int(w == 0) + int(w == (1 << i) + (1 << j))
                 - int(w == 1 << i) - int(w == 1 << j) for i, j in PAIRS)


# Start at the score of BASE. Every later gap is its word's score less
# that baseline and all earlier positive gaps. The two columns after XJ
# are the indicator atom and the suffix sum, respectively.
NEG = {w: atom(w) for w in WORDS}
POS = {}
suffix = ZERO
for word in reversed(ORDER):
    suffix = POS[word] = plus(NEG[word], suffix)
assert suffix == mul(-1, NEG[BASE])


def score_table(a, v):
    def score(w):
        d = sum(a[i] * bit(w, i) for i in BANK) - (w >> 5)
        return d * (sum(v[j] * bit(w, j+2) for j in BANK) - 4*d)

    # Reconstruct the price using just singles and distinct unordered pairs.
    c = [score(1 << i) for i in range(8)]
    p = {(i, j): score((1 << i) + (1 << j)) - c[i] - c[j]
         for i, j in combinations(range(8), 2)}
    mixed = tuple(p[ij] for ij in PAIRS)
    assert mixed == tuple(x*y for x in a for y in v)
    values = [score(w) for w in WORDS]
    for w in WORDS:
        assert values[w] == (sum(c[i]*bit(w, i) for i in range(8))
                             + sum(t*bit(w, i)*bit(w, j) for (i, j), t in p.items()))
    assert max(values) == 0
    assert sorted(w % 32 for w in WORDS if values[w] == 0) == list(range(32))
    return values, mixed


def hinge(x, dx):
    return dx if x > 0 else 0 if x < 0 else max(0, dx)


def check(values, mixed, child, dm):
    # One physical max shared by all later gates. Both inputs receive
    # a signed shift, which a bypass removes after the comparison.
    h, dh = max(0, mixed[0]), hinge(mixed[0], dm)
    best, dbest = values[BASE], child[BASE]
    decoded = ZERO  # XJ ignores the extra hinge
    tied = int(mixed[0] == 0)
    for w in ORDER:
        k = w % 7 - 3
        skip, dskip = k*h + values[4], k*dh + child[4]
        gap = (values[w] + skip) - (best + skip)
        if gap:
            decoded = plus(decoded, mul(gap, POS[w] if gap > 0 else NEG[w]))
        else:
            tied += 1
        best = max(values[w] + skip, best + skip) - skip
        dbest = dbest + dskip + hinge(gap, child[w % 32] - dbest) - dskip
    assert best == 0 and dbest == max(child) and decoded == mixed
    assert tied == 31 + int(mixed[0] == 0)

    # A translated box has one permanently tied y direction and a
    # switching mixed direction. The positive lift adds simplex weights
    # for the words. Free lines in both lifts never enter the score.
    tight = [w for w in WORDS if values[w] < 0]
    decoded = ZERO
    for w in tight:
        decoded = plus(decoded, mul(-values[w], mul(-1, NEG[w])))
    assert decoded == mixed and len(tight) == 224
    ends = list(product(range(2), repeat=2))
    opts = [(s, t) for s, t in ends if t*mixed[0] == h]
    offset = child[8]  # fixed translation by the second y basis vector
    q = max(offset + s*child[4] + t*dm for s, t in opts)
    r = max(offset + s*child[4] + t*dm + child[w % 32]
            for s, t in opts for w in WORDS if values[w] == 0)
    assert r - q == max(child)
    return len(opts)


def main():
    # Two mixed readings. Each output needs both, and their union costs two.
    atoms = [(1, 1), (1, -1)]
    for x, y in ((1, 0), (0, 1)):
        assert all(x*b != y*a for a, b in atoms)
        assert plus(mul(x+y, atoms[0]), mul(x-y, atoms[1])) == (2*x, 2*y)

    count = 0
    for n in range(640, 5001):
        u = n // 5
        r = (u**5 - 1).bit_length()
        b = n // (2*r)
        assert 2**(r-1) < u**5 <= 2**r and u*(u**4-1) < 2**r
        assert 2*b <= u and 2*(n - b*r) >= n and 2*u+r <= n - b*r
        count += 1
    print("lengths:", count)

    probes = [(0, 0), (1, 0), (-1, 0), (1, 2), (-1, -2)]
    cases = 0
    opt_counts = set()
    for a in product(range(4), repeat=2):
        for v in probes:
            values, mixed = score_table(a, v)
            for k in range(5):
                # Arbitrary signed child price on all retained singles and pairs.
                child = [sum(((i+2)*(j+1)+k*3) % 11 - 5
                             for i in range(5) for j in range(i, 5)
                             if bit(w, i) and bit(w, j)) for w in range(32)]
                dm = child[5] - child[1] - child[4]
                opt_counts.add(check(values, mixed, child, dm))
                cases += 1
    assert opt_counts == {2, 4}
    print("price tables:", cases//5, "word scores:", cases//5*256,
          "child checks per model:", cases, "optimal box corners:", sorted(opt_counts))


if __name__ == "__main__":
    main()
