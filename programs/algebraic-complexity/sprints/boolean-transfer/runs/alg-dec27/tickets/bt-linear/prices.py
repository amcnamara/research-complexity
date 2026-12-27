"""Check the structural restrictions on independent and grouped scores.

No numerical rank computation. All scores and all supports are exact.
"""

from itertools import combinations, product
from math import comb


def bit(a, x):
    return (a & x).bit_count() % 2


def scalar():
    # Traces include dependent, repeated and complemented predecessors.
    families = ((1, 2, 4, 8), (1, 2, 3, 4), (3, 5, 6, 9),
                (3, 5, 6, 3), (0, 7, 11, 15), (5, 9, 12, 3))
    tests = nontrivial = tight = 0
    for masks in families:
        lengths = {0: 0}
        for k in range(1, 5):
            for support in combinations(masks, k):
                z = 0
                for a in support:
                    z ^= a
                lengths.setdefault(z, k)
        for coef in product(range(-2, 3), repeat=len(masks)):
            vals = [sum(w*(bit(a, x) ^ (i % 2))
                        for i, (a, w) in enumerate(zip(masks, coef))) for x in range(16)]
            q = len(set(vals))
            # Every parity that any function on the attained scores could return.
            for b in range(16):
                table = {(z, bit(b, x)) for x, z in enumerate(vals)}
                if len(table) > q:
                    continue
                tests += 1
                assert lengths[b] < q
                if lengths[b] >= 2:
                    nontrivial += 1
                    assert q >= 3
                    tight += (lengths[b] == q-1)
                    # One representative per score suffices. Same-bit loss
                    # is strictly positive on every off-diagonal pair in a class.
                    for side in (0, 1):
                        scores = [z for z, flag in table if flag == side]
                        assert all((x-y)**2 > 0 for x, y in combinations(scores, 2))
    print(f"scalar readouts={tests}, new masks={nontrivial}, tight={tight}")
    assert tight > 0


def grouped():
    # A 2-by-4 matrix. The two ranks are counted by minors over the reals
    # and over the binary field. Column positions are labeled.
    count = exact = gap = controls = 0
    choices = tuple(product((-1, 0, 1), repeat=2))
    for cols in product(choices, repeat=4):
        count += 1
        base = 1 + sum((x, y) != (0, 0) for x, y in cols)
        minor = [a*d-b*c for (a, b), (c, d) in combinations(cols, 2)]
        independent = base + sum(v != 0 for v in minor)
        binary = base + sum(v % 2 for v in minor)
        scores = [tuple(sum(v[k] for j, v in enumerate(cols) if (x >> j) & 1)
                        for k in (0, 1)) for x in range(16)]
        q = len(set(scores))
        assert q >= independent >= binary
        exact += (q == independent)
        gap += (independent > binary)
        for mask in (0, 5, 15):
            controls += 1
            classes = {}
            for x, (a, b) in enumerate(scores):
                label = (a % 2, b % 2, bit(mask, x))
                classes.setdefault(label, set()).add((a, b))
            assert max(map(len, classes.values())) * len(classes) >= q
            for group in classes.values():
                for (a, b), (c, d) in combinations(group, 2):
                    loss = (a-c)**2 + (b-d)**2 - (a-c) % 2 - (b-d) % 2
                    assert loss > 0
    assert count == 3**8
    print(f"lifts={count}, sharp subset counts={exact}, strict real gains={gap}, "
          f"control partitions={controls}")


def binary_bases():
    # All 3-by-4 matrices. A positive minimum over nonzero combinations
    # implies at least distance^3/3! bases, counted with column labels.
    checks = 0
    for columns in product(range(8), repeat=4):
        distance = min(sum(bit(a, c) for c in columns) for a in range(1, 8))
        if not distance:
            continue
        bases = sum(0 not in (u, v, w, u ^ v, u ^ w, v ^ w, u ^ v ^ w)
                    for u, v, w in combinations(columns, 3))
        assert distance**3 <= 6*bases <= 6*comb(4, 3)
        checks += 1
    print(f"positive-distance examples={checks}")


if __name__ == "__main__":
    scalar()
    grouped()
    binary_bases()
