"""Finite checks for insertion, ties, off-contact payments and order counts."""

from itertools import product

from checks import loss


def comparisons():
    # r=6, 3 core labels, one pin, one filler and two banks of four.
    core, pin, filler = 7, 8, 16
    x = [[1 << (5 + i*2+s) for s in range(2)] for i in range(2)]
    y = [[1 << (9 + i*2+s) for s in range(2)] for i in range(2)]
    digit = [1 << (13+l) for l in range(3)]
    pairs = list(product(range(2), repeat=2))

    def weights(vals, unit):
        masses = {}
        for (i, j), z in zip(pairs, vals):
            for s, t in pairs:
                a = core + pin + x[i][s] + y[j][t]
                masses[a] = z if s == t else unit - z
        for i, l in product(range(2), range(3)):
            masses[core + filler + x[i][0] + digit[l]] = unit >> (l+1)
        assert len(masses) == 22 and min(masses.values()) > 0
        assert all(a.bit_count() == 6 for a in masses)
        return masses

    fixed = None
    patterns = set()
    for vector in product(range(8), repeat=4):
        masses = weights([2*a+1 for a in vector], 16)
        singles = [sum(w for a, w in masses.items() if a & (1 << j)) for j in range(18)]
        if fixed is None:
            fixed = singles
        assert fixed == singles
        signs = []
        for (i, j), val in zip(pairs, vector):
            for test in range(8):
                v = pin + y[j][0] + sum(digit[l] for l in range(3) if not test & (4 >> l))
                delta = sum(w * (loss(a, (0, 1, v+x[i][0])) - loss(a, (0, 1, v)))
                            for a, w in masses.items())
                assert delta == 2*(val-test)+1
                signs.append(delta > 0)
        patterns.add(tuple(signs))
    assert len(patterns) == 4096
    print(len(patterns), "adjacent sign lists,", len(patterns)*len(signs), "comparisons")

    for base in (2, 3, 5, 7):
        lists = set()
        for i, j in product(range(base**2), repeat=2):
            scale = 8*base**2
            masses = weights([scale//base, scale//base**2, 8*i+4, 8*j+4], scale)
            edges = [sum(w for a, w in masses.items() if a & x[s][0] and a & y[t][0])
                     for s, t in pairs]
            signs = [e > b*edges[0]+c*edges[1] for e in edges[2:]
                     for b, c in product(range(base), repeat=2)]
            lists.add(tuple(signs))
        assert len(lists) == base**4
        print(f"base {base}: {len(lists)} bounded coefficient sign lists")


def inserted():
    # Sorted and deduplicated pure-loss vectors on the four-mask simplex.
    masks = [3 + (1 << i) for i in range(2, 6)]
    profiles = sorted({tuple(loss(a, z) for a in masks)
                       for z in product(range(2), range(2), range(1 << 9))})
    level = 32
    assert all(sum(z) <= level for z in profiles)
    ties = strict = outside = entries = 0
    for w in product(range(5), repeat=4):
        if not sum(w):
            continue
        # The old translated segment has readings 0 and 16*(w0-w1).
        q = (0, 16*(w[0]-w[1]))
        old, phi = max(q), -level*min(w)
        now = max(0, old+phi)
        slack = now-old-phi
        ties += old+phi == 0
        strict += old+phi < 0
        outside += now > 0
        r = [phi+level*v for v in w]
        assert min(r) >= 0 and slack >= 0
        for profile in profiles:
            m = sum(a*b for a, b in zip(w, profile))
            inserted_numerator = (level-sum(profile))*now + sum(
                b*(slack + old + s) for b, s in zip(profile, r))
            assert inserted_numerator == level*(now+m)
            entries += 1
            for j, v in product(range(4), q):
                deficit = now - (v-level*w[j])
                assert m+deficit == m+old-v+r[j]+slack
                assert deficit or (old == v and not r[j] and not slack)
                entries += 1
    assert min(ties, strict, outside) > 0
    print(entries, "entries,", ties, "tie rows,", strict, "strict new wins,", outside, "loss rows")


if __name__ == "__main__":
    comparisons()
    inserted()
