"""Finite coefficient and multiplicity checks for the assigned output-degree bound."""

from collections import Counter
from itertools import combinations, permutations, product


def corner_test():
    """Each table entry chooses a diagonal label and two straight bits.

    Distinct incidence triples give distinct indeterminates at each site.
    The coefficient of any four entries is the parity of common boundary
    codes. Use both orientations of the same piece separately.
    """
    sites = list(product(range(4), range(2), range(2)))
    pairs = list(combinations(range(4), 2))

    def masks(first, second, col, low):
        x, a, b = first
        y, c, d = second
        if col:
            if b != d:
                return 0, 0
            outer = 2*a+c
            direct = 1 << (4*x+y)
            residual = sum(1 << i for i, pair in enumerate(pairs)
                           if {x, y} == set(pair))
            assert not residual >> 6  # two unused indices in three bits
            return direct << (16*outer), residual << (8*outer)
        if a != c:
            return 0, 0
        outer = 2*b+d
        # Row expansion of the residual. If both predicates hold, cancel.
        if low:
            residual = sum(1 << (4*u+v) for u, v in product(range(4), repeat=2)
                           if ((u == y and v == x) != (u == v and x == y)))
        else:
            residual = 1 << (4*x+y)
        return int(x == y) << outer, residual << (16*outer)

    arcs = {(a, b, col, low): masks(a, b, col, low)
            for a, b, col, low in product(sites, sites, range(2), range(2))}

    def contract(a, b, c, d, col):
        left = arcs[a, b, col, 0]
        right = arcs[c, d, col, 1]
        return tuple((x & y).bit_count() % 2 for x, y in zip(left, right))

    stats = Counter()
    for a, b, c, d in product(sites, repeat=4):
        row = contract(a, b, c, d, 0)
        col = contract(a, c, b, d, 1)
        assert row == col
        exact = (a[0] == d[0] and b[0] == c[0] and a[1] == b[1]
                 and c[1] == d[1] and a[2] == c[2] and b[2] == d[2])
        assert row[0] ^ col[1] == exact
        stats[row] += 1
    assert stats[1, 1] and stats[1, 0] and stats[0, 1]
    print("corner coefficients", sum(stats.values()), "piece pairs", dict(stats))


def subsets(bits):
    mask = bits
    while True:
        yield mask
        if not mask:
            return
        mask = (mask-1) & bits


def dense_collisions():
    """Track all squared positions explicitly, before the formal cancellation."""
    checked = 0
    for a, b in product(range(64), repeat=2):
        common = a & b
        # Keys specify the subset of the union still carrying exponent two.
        out = Counter()
        for marked in subsets(common):
            remaining = common ^ marked
            for squared in subsets(marked):
                out[remaining | squared] += 1
        assert [key for key, count in out.items() if count % 2] == [0]
        checked += 1

    assignments = 0
    for t in range(1, 6):
        for r in (2, 3):
            target = [{i for i in range(t) if i % r == c} for c in range(r)]
            for word in permutations(range(t)):
                good = 0
                for destinations in product(range(r), repeat=t):
                    groups = [set() for _ in range(r)]
                    for letter, c in zip(word, destinations):
                        groups[c].add(letter)
                    good += groups == target
                    assignments += 1
                assert good == 1
    print("monomial pairs", checked, "ordered group assignments", assignments)


def cancellation():
    """Integer multiplicities for the positive-degree parses through degree six.

    Work with supports because this check asks for the sum of coefficients
    sharing each support. Retain the degree coordinate until the very end.
    """
    n = 6
    cap = n
    dag = [('x', i, None) for i in range(n)] + [('one', None, None)]

    def op(sign, a, b):
        dag.append((sign, a, b))
        return len(dag)-1

    one = n
    u = op('+', one, op('+', 0, op('+', 1, 2)))
    v = op('+', 2, op('+', 3, 4))
    q = op('+', op('*', u, v), 5)
    sq = op('*', q, q)
    small = op('+', op('*', q, sq), op('+', sq, u))
    # Distinct branches computing (1+x)^(2^96) and x^(2^96).
    hi, lo = op('+', one, 0), 0
    for _ in range(96):
        hi = op('*', hi, hi)
        lo = op('*', lo, lo)
    root = op('+', small, op('+', hi, lo))
    # The formal output is small + 1 and has degree at most six.
    tables = []
    constants = []
    for sign, a, b in dag:
        rows = Counter()
        if sign == 'one':
            c = 1
        elif sign == 'x':
            c = 0
            rows[1, 1 << a] = 1
        elif sign == '+':
            c = constants[a] ^ constants[b]
            rows.update(tables[a])
            rows.update(tables[b])
        else:
            c = constants[a] & constants[b]
            if constants[b]:
                rows.update(tables[a])
            if constants[a]:
                rows.update(tables[b])
            for (i, left), f in tables[a].items():
                for (j, right), g in tables[b].items():
                    if i+j <= cap:
                        rows[i+j, left | right] += f*g
        tables.append(rows)
        constants.append(c)

    def collapse(gate):
        counts = Counter({0: constants[gate]})
        for (_, mask), count in tables[gate].items():
            counts[mask] += count
        return {mask for mask, count in counts.items() if count % 2}

    def invert(gate):
        vals = []
        for mask in range(1 << n):
            point = []
            for sign, a, b in dag:
                if sign == 'one':
                    point.append(1)
                elif sign == 'x':
                    point.append((mask >> a) & 1)
                elif sign == '+':
                    point.append(point[a] ^ point[b])
                else:
                    point.append(point[a] & point[b])
            vals.append(point[gate])
        return {s for s in range(1 << n) if sum(vals[t] for t in subsets(s)) % 2}

    assert collapse(root) == invert(root) == collapse(small) ^ {0}
    assert collapse(sq) == invert(q) == invert(sq)
    assert collapse(lo) == set() and invert(lo) == {1}
    print("gates", len(dag)-n-1, "support terms", len(collapse(root)),
          "largest parse count bits", max(tables[root].values()).bit_length())


if __name__ == "__main__":
    corner_test()
    dense_collisions()
    cancellation()
