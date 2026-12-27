"""Check the explicit square cover and its one decoder. No optimization or dependencies."""
from itertools import product
from math import prod


def ceildiv(n, d):
    return (n + d - 1) // d


def burst(h, k):
    """Binary column masks, systematic first k positions (Hollmann–Tolhuizen, §2)."""
    identity = [1 << j for j in range(k)]
    if h == k:
        return identity
    if h >= 2 * k:
        return identity + burst(h - k, k)
    # A systematic generator [I | P] of rank h-k has dual [P^T | I].
    # Rotate the latter to put its k unit columns first.
    r = h - k
    tail = burst(h, r)[r:]
    return identity + [sum(((v >> i) & 1) << j for j, v in enumerate(tail))
                       for i in range(r)]


def decode(columns, k, b):
    """Read b independent binary layers using one row number."""
    def word(number):
        return tuple(sum((((number >> (d * k)) & col).bit_count() % 2) << d
                         for d in range(b)) for col in columns)
    return [word(i) for i in range(1 << (b * k))]


def cover(h, k):
    a = ceildiv(h, k)
    m = ceildiv(h * a, k)
    grid = [m * x // h for x in range(h)]
    def interval(i):
        return tuple(x for x, u in enumerate(grid) if (u - i) % m < a)
    return [(interval(i), interval(i * a)) for i in range(m)]


def check(h, k):
    boxes = cover(h, k)
    # Independent test of the nested ceiling, including all endpoint equalities.
    needed = next(n for n in range(1, h + 1) if n * k >= h)
    assert (len(boxes) - 1) * k < h * needed <= len(boxes) * k
    assert {xy for A, B in boxes for xy in product(A, B)} == set(product(range(h), repeat=2))
    windows = [{(x + j) % h for j in range(k)} for x in range(h)]
    assert all(any(set(edge) <= w for w in windows) for box in boxes for edge in box)
    columns = burst(h, k)
    # Every nonzero seed is detected by every window exactly when the restrictions
    # are injective, hence bijective. This inspects the actual binary rows.
    rows = decode(columns, k, 1)
    assert all(len({tuple(row[j] for j in w) for row in rows}) == 1 << k for w in windows)


def protocol(h, k, b):
    boxes = cover(h, k)
    rows = decode(burst(h, k), k, b)
    # Assign the first containing box. Exercise the hidden cell label and every
    # legally queried bit using the same reader map for all cells and coordinates.
    labels = {}
    for label, (A, B) in enumerate(boxes):
        for xy in product(A, B):
            labels.setdefault(xy, label)
    assert len(labels) == h * h
    assert len(set(labels.values())) == len(boxes)
    menus = {edge: {tuple(row[i] for i in edge): n for n, row in enumerate(rows)}
             for box in boxes for edge in box}
    for table in product(range(1 << b), repeat=h):
        for xy, label in labels.items():
            for u, i in enumerate(xy):
                edge = boxes[label][u]
                number = menus[edge][tuple(table[j] for j in edge)]
                for d in range(b):
                    assert (rows[number][i] >> d) & 1 == (table[i] >> d) & 1
    return prod([1 << (b * h), h**2, 2, b])


if __name__ == "__main__":
    cases = [(h, k) for h in range(1, 14) for k in range(1, h + 1)]
    for case in cases:
        check(*case)
    print("square and all cyclic windows:", len(cases))
    for case in [(5, 2, 2), (8, 3, 1), (7, 5, 1)]:
        print("h,k,b =", case, "boxes =", len(cover(*case[:2])),
              "legal triples =", protocol(*case))
