"""Finite checks of ordered single-hit windows, using integer weights."""
from itertools import permutations


def hit(a, b):
    return (a & b).bit_count() == 1


def check_windows(order, n):
    # Payment units of 1/7. Include a fictitious free start in only one table.
    cells = [[(b, 1 + (3*a + 5*b) % 7) for b in range(n) if not a & b]
             for a in order]
    end, real, levels = [], [], {}
    for v, line in enumerate(cells):
        with_start = [max(p for _, p in line), end[-1] if end else 0]
        ordinary = [real[-1] if real else 0]
        for u in range(v):
            weight = max((p for b, p in line if hit(order[u], b)), default=0)
            with_start.append(end[u] + weight)
            ordinary.append(real[u] + weight)
        end.append(max(with_start))
        real.append(max(ordinary))
        assert end[v] <= real[v] + 7
        for b, p in line:
            for z in range(end[v] - p + 1, end[v] + 1):
                seen = levels.setdefault(z, set())
                assert all(not hit(a, b) for a in seen)
                seen.add(order[v])


def check(d):
    n, rows = 2**d, range(2**d)
    subsets = [tuple(i for i in rows if j >> i & 1) for j in range(2**n)]
    weights = [sum(2**(d-i.bit_count()) for i in e) for e in subsets]
    for e, a in zip(subsets, weights):
        for f, b in zip(subsets, weights):
            count = sum(not x & y for x in e for y in f)
            assert count**4 * 3**d <= a**3 * b**2
            if all(not hit(x, y) for x in e for y in f):
                assert count <= 2**d
    # Every allowed endpoint can be included until its first earlier hit.
    largest = 0
    for j, order in enumerate(permutations(rows), start=1):
        count = sum(1 for v, a in enumerate(order) for b in rows
                    if not a & b and not any(hit(u, b) for u in order[:v]))
        largest = max(largest, count)
        if j % 61 == 1:
            check_windows(order, n)
    assert largest**5 * 3**d <= (3**(d+1))**5 * 2**d
    print(d, "bits,", len(subsets)**2, "rectangles,", j, "orders,",
          "largest forward-free count with every row present", largest)


if __name__ == "__main__":
    for dimension in (1, 2, 3):
        check(dimension)
