"""Finite controls for the synthetic two-edge family and physical charges."""

from collections import Counter
from itertools import product


def words(n):
    return product((0, 1), repeat=n)


def anti(rows, flips):
    """Set unobserved parity inputs last, including with cyclic dependencies."""
    free = set(range(len(rows)))
    order = []
    while free:
        seen = {rows[i][0] for i in free}
        i, b = next((i, b) for i in free for b in (2*i, 2*i+1) if b not in seen)
        order.append((i, b))
        free.remove(i)
    # Position -1 is a fixed zero. The literal can have either sign.
    x = [0]*(2*len(rows)+1)
    for i, b in reversed(order):
        j, neg = rows[i]
        x[b] = flips[i] ^ neg ^ x[j] ^ x[b ^ 1]
    for i, (j, neg) in enumerate(rows):
        assert x[2*i] ^ x[2*i+1] == x[j] ^ neg ^ flips[i]
    return x[:-1]


def literal_controls():
    count = 0
    for q in (1, 2, 3):
        for rows in product(product(range(-1, 2*q), (0, 1)), repeat=q):
            for flips in words(q):
                anti(rows, flips)
                count += 1
    # Without slack, a unary parity can be read by its own literal.
    assert not any(sum(bits) % 2 != bits[0] for bits in words(1))
    print("signed literal lists with specified flips", count)


def two_edges():
    # Suppress the fixed zero colour. Use flags first, then data and queries.
    n, q = 4, 3
    z = (0,)*(2+n+q)
    total = 0
    for array in words(n):
        for addresses in product(range(n), repeat=q):
            def forward(x):
                return (1, x[0]) + array + tuple(x[2+j] for j in addresses)

            def backward(y):
                return (y[1], 0) + tuple(y[1]*b for b in array) + (0,)*q

            middle = (1, 0) + array + (0,)*q
            end = (1, 1) + array + tuple(array[j] for j in addresses)
            assert backward(z) == z and forward(z) == middle
            # Both possible composed outputs depend only on the first flag.
            for a in (0, 1):
                assert backward(forward((a,) + z[1:])) == (middle if a else z)
            assert forward(middle) == end and backward(end) == middle
            total += 1
    print("two-edge arrays and address lists", total)


def tight():
    # One read backward can sustain three changed positions forward.
    z = (0, 0, 0, 0)
    f = lambda x: (1, x[0], x[0], x[0])
    g = lambda y: (y[1], 0, 0, 0)
    mid, end = f(z), f(f(z))
    assert g(z) == z
    assert {(v, f(v)) for v in words(4) if g(f(v)) == v} == {(z, mid), (mid, end)}
    assert sum(a != b for a, b in zip(end, mid)) == 3 and sum(g(end)) == 1
    print("forward and backward reads at distance three", 3, 1)


def signed_pruning():
    # Only coordinates 0,1,2 are ever read. Coordinates 3,4,5 can vary.
    # In some settings the zero successor projects to the zero word.
    z = (0,)*6
    checked = bad_omit = 0
    for j, a, b, c in words(4):
        def f(x):
            return (a, 0, x[j], x[2] ^ b, c, 1)

        def g(y):
            return (y[2], y[1], 0, 0, y[1], 0)

        assert g(z) == g(f(z)) == z and f(z) != z
        assert max(Counter((j, 2, 2, 1, 1)).values()) <= 3
        for labels in product(range(6), repeat=2):
            read = lambda x: tuple(x[k] for k in labels)
            core = sorted(set(labels) | {0, 1, 2})
            keep = lambda x: tuple(x[k] for k in core)
            full, small, wrong = Counter(), Counter(), Counter()
            for x in words(6):
                if x != z:
                    full[read(x)] += int(f(g(x)) == x) - int(g(f(x)) == x)
            for w in words(len(core)):
                x = [0]*6
                for k, v in zip(core, w):
                    x[k] = v
                x = tuple(x)
                wt = int(keep(f(g(x))) == w) - int(keep(g(f(x))) == w)
                small[read(x)] += wt + int(x == z)
                wrong[read(x)] += wt*int(x != z)
            assert all(full[y] == small[y] for y in words(2))
            assert sum(full.values()) == 1
            bad_omit += any(full[y] != wrong[y] for y in words(2))
            checked += 1
    assert bad_omit > 0
    print("signed projections", checked, "failures when dropping reduced zero", bad_omit)


if __name__ == "__main__":
    literal_controls()
    two_edges()
    tight()
    signed_pruning()
