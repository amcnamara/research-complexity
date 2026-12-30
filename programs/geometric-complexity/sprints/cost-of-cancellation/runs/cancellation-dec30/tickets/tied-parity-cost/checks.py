"""Finite checks of the projected tie transport, using integer arithmetic."""
from itertools import product, combinations


def parity(x):
    return x.bit_count() % 2


def shear(x, control):
    # Read first bit in position zero, then second and third.
    return x ^ parity((1 | (x & 6)) & control)


def row(a, b, gamma):
    return int(sum(parity(x & (1 | (g << 1))) for x, g in zip(a, gamma)) % 2 == b)


def layout(k, cycle=False):
    # Edges of a path, then optionally its closing edge. Root at vertex zero.
    edges = [(v, v+1) for v in range(k-1)]
    if cycle:
        edges.append((k-1, 0))
    inc = [[i for i, e in enumerate(edges) if v in e] for v in range(k)]
    labels = [(v, a) for v in range(k) for a in product(range(8), repeat=len(inc[v]))]
    index = {label: j for j, label in enumerate(labels)}

    def table(b, gamma):
        return tuple(row(a, b[v], [gamma[i] for i in inc[v]]) for v, a in labels)

    def winners(mask):
        full, partial = set(), set()
        for edge in product(range(8), repeat=len(edges)):
            word = tuple(index[v, tuple(edge[i] for i in inc[v])] for v in range(k))
            score = sum(mask[j] for j in word)
            assert score < k
            if score == k-1:
                full.add(word)
                partial.add(tuple(j for j in word if mask[j]))
        return full, partial

    w0 = table((1,) + (0,)*(k-1), [0]*len(edges))
    source = winners(w0)
    menus, comparisons = [], 0
    for b in product(range(2), repeat=k):
        if sum(b) % 2 == 0:
            continue
        for gamma in product(range(4), repeat=len(edges)):
            mask = table(b, gamma)
            for v in range(k):
                assert b[v] == 1-mask[index[v, (0,)*len(inc[v])]]
            for i, (v, _) in enumerate(edges):
                pos = inc[v].index(i)
                for j in range(2):
                    a = [0]*len(inc[v])
                    a[pos] = 2 << j
                    assert mask[index[v, tuple(a)]] ^ (1-b[v]) == (gamma[i] >> j) & 1
            flips = [sum(b[i+1:]) % 2 for i in range(k-1)] + ([0] if cycle else [])
            controls = [(g << 1) | f for g, f in zip(gamma, flips)]
            action = [index[v, tuple(shear(x, controls[i]) for x, i in zip(a, inc[v]))]
                      for v, a in labels]
            assert all(action[action[j]] == j and mask[action[j]] == w0[j]
                       for j in range(len(labels)))
            target = winners(mask)
            for words, actual in zip(source, target):
                assert {tuple(action[i] for i in p) for p in words} == actual
                comparisons += len(actual)
            menus.append(mask)
    assert len(set(menus)) == len(menus)
    print("layout", k, cycle, "menus and winning images", len(menus), comparisons)
    if k == 3 and not cycle:
        # With canonical root zero, the center 1 cannot be the only violation
        # when it forces first bit 0 at root 0 and first bit 1 at leaf 2.
        bad = index[1, (0, 1)]
        # At vertex 1, a first-bit sum of one violates charge zero.
        good = index[1, (0, 0)]
        assert not w0[bad] and w0[good] and all(bad not in p for p in source[0])
        assert w0[bad] + 1 + w0[good] == k-1
        print("unit-radius false tie in a single clique", bad, good)
    return menus, source


def local_separation():
    counts = []
    for degree in (1, 2, 3):
        tables = [sum(row(a, b, g) << j for j, a in
                      enumerate(product(range(8), repeat=degree)))
                  for b in range(2) for g in product(range(4), repeat=degree)]
        assert all(t.bit_count() == 8**degree//2 for t in tables)
        distances = [(x ^ y).bit_count() for x, y in combinations(tables, 2)]
        assert min(distances) == 8**degree//2
        counts.append((len(distances), min(distances)))
    print("pairs and minimum distances", counts)


def fractional(menus, source):
    # One edge, two endpoints. The switch product allows inconsistent local
    # charges and different coefficients on its two ends.
    denom = 5
    tables = sorted({s[:8] for s in menus})
    switches = [a+b for a in tables for b in tables]
    assert len(switches) == 64
    words = [()] + [(i,) for i in range(16)] + [(i, i+8) for i in range(8)]
    anchor = next(iter(sorted(source[0])))
    w0 = next(w for w in menus if w[0] == 0 and all(w[i] == i % 2 for i in range(8)))
    yb = tuple((j % 3)-1 if w0[j] == 0 else 0 for j in range(16))
    H, A = 3, 18
    assert len(yb) == 16 and A == 6*H

    def apply(y, l):
        return tuple(y[(j//8)*8 + shear(j % 8, l)] for j in range(16))

    count = wrong = corrected = 0
    for z0 in switches:
        for z1 in switches:
            # All entries measured in fifths. Nearest rounding gives z0.
            s = tuple(3*a + 2*b for a, b in zip(z0, z1))
            m = sum(min(x, denom-x) for x in s)
            flip = denom-s[8]
            # Opposite endpoints of the XOR interval for the two coefficients.
            controls = (flip, abs(s[0]-s[2]), min(s[0]+s[4], 2*denom-s[0]-s[4]))
            ideal = (1-z0[8]) | ((z0[0]^z0[2]) << 1) | ((z0[0]^z0[4]) << 2)
            sample = [sum((x > k) << i for i, x in enumerate(controls))
                      for k in range(denom)]

            def transport(y):
                return tuple(map(sum, zip(*(apply(y, l) for l in sample))))

            YB = transport(yb)
            for l in range(8):
                delta = sum(abs(x-denom*((l >> i) & 1)) for i, x in enumerate(controls))
                assert max(abs(a-denom*b) for a, b in zip(YB, apply(yb, l))) <= 2*H*delta
            for mask in menus:
                diff = [denom*x-y for x, y in zip(mask, s)]
                E = sum(map(abs, diff))
                assert 4*max(map(abs, diff)) <= E == 2*sum(x*z for x, z in zip(mask, diff))
            for word in words:
                p = tuple(int(i in word) for i in range(16))
                X = apply(p, ideal)
                active = tuple(i for i, x in enumerate(X) if x)
                if sum(a*b for a, b in zip(X, w0)) == 1:
                    assert active in source[0] or active in source[1]
                else:
                    assert sum(a*b for a, b in zip(X, w0)) == 0
                    assert sum(w0[j] for j in anchor) == 1
                y = tuple(a+b for a, b in zip(yb, X))
                Y = transport(y)
                residual = [a+denom*bit-b for a, bit, b in zip(YB, p, Y)]
                assert max(map(abs, residual)) <= 2*A*m
                count += 1
                wrong += z0 not in menus
                corrected += any(residual)
    print("repairs, inconsistent roundings, nonzero corrections", count, wrong, corrected)


def varying_ties(menus):
    # Use B = [0,1]^d directly on the projected primary dictionary.
    # Multiplying prices by two gives the two half-unit perturbations.
    checked = 0
    for mask in menus:
        for j, bit in enumerate(mask):
            if bit:
                continue
            other = (j+8) % 16
            assert mask[other] == 1
            for direction in (-1, 1):
                price = [2*x for x in mask]
                price[j] += direction
                words = [()] + [(i,) for i in range(16)] + [(i, i+8) for i in range(8)]
                scores = [sum(price[i] for i in p) for p in words]
                winners = [p for p, v in zip(words, scores) if v == max(scores)]
                assert all((j in p) == (direction == 1) for p in winners)
                assert price.count(0) == 7 and (price[j] > 0) == (direction == 1)
                checked += 1
    print("varying cube and word ties", checked)


if __name__ == "__main__":
    local_separation()
    rows, full_partial = layout(2)
    layout(3)
    layout(3, cycle=True)
    fractional(rows, full_partial)
    varying_ties(rows)
