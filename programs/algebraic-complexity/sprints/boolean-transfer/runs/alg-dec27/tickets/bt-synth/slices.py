"""Finite checks of the exact-one to at-most-one transfer in grid.md."""
from itertools import product


def live_patterns(q):
    # A four-cycle, local tuple order (incoming, outgoing).
    rows = [None, *product(range(q), repeat=2)]
    return product(rows, repeat=4)


def state_sum(rows, q):
    # Use the full sum rather than the edge-consistency test as reference.
    return sum(all(rows[i] == (a[i - 1], a[i]) for i in range(4))
               for a in product(range(q), repeat=4))


def exact(rows):
    assert all(row is not None for row in rows)
    return int(all(rows[i][0] == rows[i - 1][1] for i in range(4)))


def masked(rows, colors):
    result = []
    for i, row in enumerate(rows):
        pair = colors[i - 1], colors[i]
        # Partition the alphabet into {0} and the nonzero elements.
        keep = row is not None and tuple(int(x != 0) for x in row) == pair
        dummy = (colors[i - 1], 1 - colors[i])
        result.append(row if keep else dummy)
    return result


def cycle(q):
    count = accepted = 0
    for rows in live_patterns(q):
        count += 1
        z = state_sum(rows, q)
        accepted += z
        # Single spare label q, only used on a dummy's outgoing edge.
        assert exact([row if row is not None else (0, q) for row in rows]) == z
        # No spare label. There must be exactly one surviving copy or none.
        assert sum(exact(masked(rows, c)) for c in product(range(2), repeat=4)) == z
    assert accepted == q**4
    print(f"four-cycle q={q}: {count} partial inputs, {accepted} consistent tuples")


def one_edge():
    # In characteristic two the equality bit is affine on exact inputs.
    for a, b, c, d in product(range(2), repeat=4):
        z = (a*c + b*d) % 2
        for t in (1, 2, 3):
            assert (a**(2**t)*c + b**(2**t)*d) % 2 == z
            assert ((a*c + b*d)**(2**t)) % 2 == z
        # Exact-one agreement alone allows 1+a+c, degree one.
        if a+b == c+d == 1:
            assert (1 + a + c) % 2 == z
    assert (1 + 0 + 0) % 2 != 0  # empty rows
    assert (1*1 + 1*1) % 2 == 0  # two consistent labels, parity zero
    print("one edge q=2: 16 Boolean inputs, exact-only degree drop, powers")


def cover_edge(q):
    # A single edge picked by both endpoints. Its colors are the nonempty
    # residue classes modulo k. Each complement has at least two elements.
    k = 3 if q == 3 else 2
    for left, right in product(range(-1, q), repeat=2):
        value = 0
        for a in range(k):
            outside = [x for x in range(q) if x % k != a]
            u = left if left >= 0 and left % k == a else outside[0]
            v = right if right >= 0 and right % k == a else outside[1]
            value += u == v
        assert value == (left >= 0 and left == right)


def binary_tree(n):
    # A path. Choose the first edge at both ends, all later vertices point
    # toward that edge. z_i=1 means that vertex i keeps the all-zero tuple.
    edges = [(i, i + 1) for i in range(n - 1)]
    chosen = [0] + list(range(n - 1))
    values = []
    for word in range(1 << n):
        value = 1
        for j, (u, v) in enumerate(edges):
            x = int(chosen[u] == j and not (word >> u & 1))
            y = int(chosen[v] == j and not (word >> v & 1))
            value *= (x == y)
            assert int(x == y) == (1 + x + y) % 2
        values.append(value)
    # Boolean finite differences give integer multilinear coefficients.
    for i in range(n):
        for word in range(1 << n):
            if word >> i & 1:
                values[word] -= values[word ^ (1 << i)]
    assert values[-1] == 2
    assert max(w.bit_count() for w, a in enumerate(values) if a % 2) == n - 1
    assert max(w.bit_count() for w, a in enumerate(values) if a % 3) == n


def pair_correction(n):
    # x_0 and x_1 choose the same edge. Mixed differences on these two
    # row-retention bits remove the unwanted double dummy, at a factor 2.
    incident = [tuple(j for j in range(n - 1) if v in (j, j + 1)) for v in range(n)]
    choices = [[None, *product(range(2), repeat=len(I))] for I in incident]
    for rows in product(*choices):
        expected = None not in rows and all(
            rows[i][-1] == rows[i + 1][0] for i in range(n - 1))
        total = 0
        for a in product(range(2), repeat=n-1):
            active = [tuple(a[j] for j in I) for I in incident]
            dummy = [tuple(a[j] ^ (j == max(0, i-1)) for j in I)
                     for i, I in enumerate(incident)]
            for zero in range(4):
                out = [pat if rows[i] == pat and not (zero >> i & 1) else dummy[i]
                       for i, pat in enumerate(active)]
                consistent = all(out[i][-1] == out[i + 1][0] for i in range(n-1))
                total += (-1)**zero.bit_count() * consistent
        assert total == 2 * expected


if __name__ == "__main__":
    one_edge()
    for size in (2, 3):
        cycle(size)
    for alphabet in (3, 4, 5, 8):
        cover_edge(alphabet)
    for length in range(2, 10):
        binary_tree(length)
    for length in range(2, 6):
        pair_correction(length)
    print("binary reciprocal-pair correction on paths of order 2..5 checked")
    print("covers q=3,4,5,8 and binary paths on 2..9 vertices checked")
