"""Finite exact controls for unary.md, including selector feedback."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def address_rows(b):
    # Greedy rows as in the second construction in unary.md.
    r = 8 * b
    span = {0}
    rows = []
    for _ in range(b):
        v = next(v for v in range(1 << r)
                 if all((v ^ w).bit_count() > b for w in span))
        rows.append(v)
        span |= {v ^ w for w in span}
    assert len(span) == 2**b
    return rows


def test_addresses():
    tested = 0
    for b in range(1, 4):
        rows = address_rows(b)
        r = 8*b
        # The image of remaining columns equals the conditional support up to
        # translation. Every image point has equally many preimages.
        columns = [sum(((v >> i) & 1) << k for k, v in enumerate(rows))
                   for i in range(r)]
        for count in range(b+1):
            for fixed in combinations(range(r), count):
                image = {0}
                for i, col in enumerate(columns):
                    if i not in fixed:
                        image |= {v ^ col for v in image}
                assert len(image) == 1 << b
                tested += 1
    print("conditional address supports", tested)


def test_unary():
    # The all-positive example witnesses failure of a support-only charge.
    for b in range(4, 12):
        delta = Q(1, 2*b*b)
        mean = (1 - delta/2)**b
        assert mean > Q(2*b, 2**b)
        assert (1-delta)**b >= 1-b*delta > 0
    trials = 0
    for bias in product((-1, Q(-1, 3), 0, Q(1, 2), 1), repeat=4):
        mean = Q(1) / prod(1+abs(x) for x in bias)
        def value(z):
            return mean * prod(1+x*y for x, y in zip(bias, z))
        for live in combinations(range(4), 2):
            marginals = Counter()
            for word in product((-1, 1), repeat=4):
                marginals[tuple(word[i] for i in live)] += value(word)/4
            assert max(marginals.values()) == mean*prod(1+abs(bias[i]) for i in live)
            trials += 1
    print("averaged unary maxima", trials)


def test_feedback():
    # Two roles. Factor j owns the raw selector of the other role and data
    # locations 2j, 2j+1. It selects a single-bit indicator by the low bit
    # of that selector. A non-dummy label has probability 1/2 (the data mean).
    # This tiny test probes the identities, not asymptotic hypothesis (3).
    trials = 0
    mean_hits = mean_hits_inj = 0
    for a in product(range(4), repeat=2):
        inj = a[0] != a[1]
        target = (a[1] % 2, 2+a[0] % 2)
        live = set(a)
        if inj:
            # Average both indicator factors on the unused inputs directly.
            by_word = Counter()
            for data in product(range(2), repeat=4):
                by_word[data[a[0]], data[a[1]]] += Q(data[target[0]]*data[target[1]], 4)
            maximum = max(by_word.values())
            expected = prod(1 if t in live else Q(1, 2) for t in target)
            assert maximum == expected
        h = sum(a[e] // 2 != e for e in range(2))
        cost = 0
        for chosen in product(range(2), repeat=2):
            # Uncharged by H only when a role hits the factor with none
            # of its own selector bits.
            hits = [e for e in range(2) if a[e] == target[e] and chosen[e]]
            x = len(hits)
            mean_hits += x
            mean_hits_inj += x * inj
            cost += Q(2**(h+x), 4)
            first = moment = 0
            for keep in product(range(2), repeat=2):
                prob = prod(Q(1, 32) if k else Q(31, 32) for k in keep)
                # Retaining the other factor exposes all bits of this role.
                xj = sum(keep[e] and not keep[1-e] for e in hits)
                first += prob*xj
                moment += prob * 2**(192*xj)
            assert 64*first >= x
            assert moment >= 8**x
            trials += 1
        if inj:
            assert maximum <= cost
    # Conditioning really changes the law of a hit in this example.
    unconditional, conditional = Q(mean_hits, 16*4), Q(mean_hits_inj, 12*4)
    assert unconditional != conditional
    print("feedback cases", trials, "mean light hits", unconditional,
          "given injection", conditional)


def test_private():
    # Paired equality, an obstruction to small charge after private selection.
    # Each row of the flattening has a single 1. Nonzero nonnegative rank-one
    # summands are supported at a single diagonal entry.
    m, q = 4, 3
    trials = 0
    for a in product(range(q), repeat=m):
        diagonal = set()
        for x in product(range(2), repeat=m):
            data = {(i, a[i]): x[i] for i in range(m)}
            acc = prod(sum(data[i, a[i]] == c == data[i+2, a[i+2]] for c in range(2))
                       for i in range(2))
            if acc:
                diagonal.add((x[:2], x[2:]))
        assert diagonal == {(x, x) for x in product(range(2), repeat=2)}
        trials += 1
    print("private table slices", trials, "diagonal entries", len(diagonal))


if __name__ == "__main__":
    test_addresses()
    test_unary()
    test_feedback()
    test_private()
