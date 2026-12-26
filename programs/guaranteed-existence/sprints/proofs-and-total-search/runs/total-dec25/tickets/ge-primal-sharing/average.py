"""Exact controls for a symmetrized chain of winner restrictions."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def low_high(fan, block, rest):
    """Cut edges and edges internal to the discarded, ordered block."""
    pivot = block[0]
    incident = frozenset((i, j) for i, j in fan if i in block or j in block)
    fixed = set(combinations(block, 2)) | {(u, v) for u in rest for v in block[1:]}
    low = fixed | {(u, pivot) for u in rest}
    high = fixed | {(pivot, u) for u in rest}
    return int(incident <= low) - int(incident <= high), fan - incident


def chain(fan, order, d, b):
    sign = 1
    for _ in range(d):
        block, order = order[:b], order[b:]
        factor, fan = low_high(fan, block, order)
        if not factor:
            return 0
        sign *= factor
    return Fraction(sign, 2**len(fan))


def prefix_sum(fan, m, d, s):
    """Place a random fair block in positions j through j+s-1."""
    result = 0
    for j in range(d+1):
        count = 0
        for ranks in permutations(range(m)):
            inside = 0
            for u, v in fan:
                if j <= ranks[u] < j+s and j <= ranks[v] < j+s:
                    inside += 1
                elif ranks[u] > ranks[v]:
                    break
            else:
                count += 1 << (len(fan) - inside)
        result += (-1)**j * comb(d, j) * count
    return Fraction(result, factorial(m) * 2**len(fan))


def examples():
    m, d, b = 8, 2, 2
    s = m - b*d
    tri = frozenset({(0, 1), (1, 2), (2, 0)})
    fan = tri | {(0, i) for i in range(3, m)}
    source = tri | {(3, 0)} | {(3, i) for i in range(4, m)}
    q = Fraction(comb(s, 3), 8*comb(m, 3))
    assert len(fan) == len(source) == m
    controls = [
        ("triangle", tri, 0),
        ("outward", fan, q / 2**(s-3)),
        ("source", source, q * (Fraction(s-3, 2**(s-3)) - 1) / (m-3)),
        ("extra", fan | {(1, 3), (2, 4)}, None),
        ("path", source - {(3, 0)} | {(0, 3)}, None),
    ]
    for name, edges, predicted in controls:
        direct = sum((chain(edges, p, d, b) for p in permutations(range(m))), Fraction()) / factorial(m)
        averaged = prefix_sum(edges, m, d, s)
        assert direct == averaged and (predicted is None or predicted == direct)
        print(name, direct)


def test_pivots():
    """No assumptions on the outside literals. Exhaust a three-by-two cut."""
    block = (0, 1, 2)
    rest = (3, 4)
    outside = list(combinations(block, 2)) + list(product(block, rest))
    checks = maximum = 0
    for states in product((-1, 0, 1), repeat=len(outside)):
        w = frozenset((u, v) if state == 1 else (v, u)
                      for (u, v), state in zip(outside, states) if state)
        order = [(i,) + tuple(v for v in block if v != i) for i in block]
        signs = [low_high(w, perm, rest)[0] for perm in order]
        possible = {i for j, i in w if j in rest and i in block}
        assert all(sign != 1 or i in possible for i, sign in enumerate(signs))
        assert signs.count(-1) <= 1
        maximum = max(maximum, sum(map(abs, signs)))
        checks += 1
    print("cut patterns", checks, "maximum choices", maximum)


def constants():
    for d in (1, 2, 4, 10, 100):
        m = (100*d)**2
        b = m // (2*d)
        t = 8*d
        bounds = [Fraction(2**d, 2**t), 2**d * Fraction(3, 4)**t,
                  Fraction(2*t*t+d, b*d)**d]
        assert max(bounds) <= Fraction(1, 4**d)
    # Check the exact escaping source formula well beyond the small example.
    for m in (10_000, 40_000):
        s = m//2
        q = Fraction(prod(range(s-2, s+1)), 8*prod(range(m-2, m+1)))
        response = q * (1-Fraction(s-3, 2**(s-3))) / (m-3)
        assert response > Fraction(1, 100*m)
        print("source", m, "m times absolute response", float(m*response))


if __name__ == "__main__":
    test_pivots()
    examples()
    constants()
