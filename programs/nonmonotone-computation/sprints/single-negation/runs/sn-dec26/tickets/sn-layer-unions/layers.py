"""Small structural controls for the two substitutions and the forced miss."""
from itertools import combinations, product
from math import comb
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sn-pairs"))
from checks import Positive, decide, profile, threshold
from compiler import Table, supports


def layer(m, k):
    return [sum(1 << j for j in t) for t in combinations(range(m), k)]


def graphs(n, Q):
    """Two-point interpolation in a small prime field, by enumerating all lines."""
    assert 2*n <= Q and Q in (5, 7)

    def word(start, a, b):
        return sum(1 << (i*Q + ((start+i)*a+b) % Q) for i in range(n))

    return [(word(0, a, b), word(n, a, b)) for a, b in product(range(Q), repeat=2)]


def data(n, Q):
    m = n * Q
    sets = layer(m, 2)
    code = graphs(n, Q)
    owner = []
    for side in (0, 1):
        d = {}
        for serial, row in enumerate(code):
            for s in sets:
                if not s & ~row[side]:
                    assert s not in d
                    d[s] = serial
        owner.append(d)
    return m, sets, code, owner


def forced():
    m, sets, code, (left, right) = data(2, 5)
    c = Positive(4*m+1)
    mask = (1 << m) - 1
    x = threshold(c, list(range(2, 2+m)), 2)
    y = threshold(c, list(range(2+m, 2+2*m)), 2)
    w = c.add("&", x, y)
    base = c.fold("|", [c.add("&", w, 2+4*m)] +
                  [c.add("&", x if i < m else y, 2+2*m+i) for i in range(2*m)])
    root = c.add("&", base, 1)

    def keep(word):
        # Direct positive rejection DNF in this tiny instance. Every graph
        # has two observations per side. The private rejected branch is omitted.
        a, b = word & mask, word >> m & mask
        if word >> (4*m) and any(not (p & ~a or q & ~b) for p, q in code):
            return False
        for i in range(2*m):
            if word >> (2*m+i) & 1 and ((word & (mask << (m*(i//m))))
                                        & ~(1 << i)).bit_count() >= 2:
                return False
        return True

    counts = profile(c, root, keep)
    assert counts[x] == counts[y] == (comb(m, 2), m, 0)
    assert counts[w] == (1, 1, 1)
    assert decide(c, counts, m-1) is None
    assert decide(c, counts, m)[0] == 1
    inside, outside = supports(c, root)
    for side, gate in enumerate((x, y)):
        tab = Table(inside[gate], outside[gate], keep, True)
        assert {tab.cols[d] for d in tab.c} == {
            frozenset(p << (side*m) for p in sets if p >> i & 1) for i in range(m)}
    tag = 1 << (4*m)
    assert all(keep(tag | p | q << m) == (left.get(p, -1) != right.get(q, -2))
               for p, q in product(sets, repeat=2))
    print("width", m, "child profiles", counts[x], counts[y], "join", counts[w])


def union_test(n, Q):
    m, sets, code, (left, right) = data(n, Q)
    mask = (1 << m) - 1
    rows = []
    for p in sets:
        row = 0
        permitted = mask if p not in left else mask ^ code[left[p]][1]
        for j, q in enumerate(sets):
            good = left.get(p, -1) != right.get(q, -2)
            reverse = mask if q not in right else mask ^ code[right[q]][0]
            assert good == bool(q & permitted) == bool(p & reverse)
            row |= int(good) << j
        rows.append(row)

    def summarize(ids):
        word = probes = accepts = 0
        for i in ids:
            word |= sets[i]
            probes |= 1 << i
            accepts |= rows[i]
        return word, probes, accepts

    def contained(x):
        return summarize(i for i, p in enumerate(sets) if not p & ~x)

    def direct(x, y):
        return x.bit_count() >= 2 and y.bit_count() >= 2 and all(
            x & ~a or y & ~b for a, b in code)

    rng = Random(261227)
    arbitrary = 0
    for i in range(2400):
        if i % 2:
            a, b = rng.choice(code)
            u, v = [summarize(j for j, s in enumerate(sets)
                              if not s & ~z and rng.randrange(3)) for z in (a, b)]
        else:
            u, v = [summarize(rng.sample(range(len(sets)), rng.randrange(6)))
                    for _ in range(2)]
        px, qy = contained(u[0]), contained(v[0])
        # Arbitrary subfamilies, including ones with different proof choices.
        assert bool(u[2] & v[1]) == bool(px[2] & qy[1]) == direct(u[0], v[0])
        arbitrary += 1
    print("points", n, "size of layer", len(sets), "arbitrary family pairs", arbitrary)
    if n != 2:
        # Exhaust all above-threshold subwords of these graph rectangles.
        for a, b in code:
            for x, y in product(*[[s for s in sets if not s & ~z] + [z] for z in (a, b)]):
                assert not direct(x, y) and not (contained(x)[2] & contained(y)[1])
        return

    summary = [contained(x) for x in range(1 << m)]
    # The sample uses the high threshold branch plus the two positive
    # classifiers obtained as DNFs of all exact accepting or rejecting pairs.
    for x, (_, enabled, accepts) in enumerate(summary):
        gx = x.bit_count() >= 2
        assert summary[x][0] == (x if gx else 0)
        for j in range(m):
            guard = (x & ~(1 << j)).bit_count() >= 2
            clipped = x.bit_count() > 2
            old = (gx and not guard) or (guard and clipped)
            assert old == (clipped or (gx and bool(x >> j & 1)))
        reject = 0
        for i, row in enumerate(rows):
            if enabled >> i & 1:
                reject |= ~row
        for y, (_, other, _) in enumerate(summary):
            d = bool(enabled and other)
            ok = bool(accepts & other)
            g = bool(reject & other)
            a = d and x.bit_count() + y.bit_count() > 4
            assert ok == (d and (x, y) not in code)
            assert ((d and not g) or (g and a)) == (a or (d and ok))
            # With at least two tags, A = D regardless of the guard.
    print("full data cube", 1 << (2*m), "individual probe words", m << m)


def unequal():
    for k in range(2, 7):
        m = 2*k
        rows = layer(m, k)
        # Fix the named position by symmetry. Complement slices are symmetric.
        family = [q for q in rows if not (q & 1)]
        choices = [p for p in rows if p & 1]
        for q in family:
            assert all(q & ~p for p in choices)
            for i in range(1, m):
                if q >> i & 1:
                    assert ((q ^ (1 << i)) | 1) in choices
        assert {(q & ~family[0]).bit_count() for q in family} == set(range(k))
        if k <= 4:
            sub = [[p for p in rows if not p & ~x] for x in range(1 << m)]
            for x, y in product(range(1 << m), repeat=2):
                expected = any(p != q for p in sub[x] for q in sub[y])
                assert expected == (min(x.bit_count(), y.bit_count()) >= k
                                    and (x | y).bit_count() >= k+1)
    print("forced projections and deficits up to k=6, full inequality cubes up to k=4")


if __name__ == "__main__":
    unequal()
    forced()
    union_test(2, 5)
    union_test(3, 7)
