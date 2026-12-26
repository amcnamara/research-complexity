"""Deterministic structural controls for the graph and tree comparisons."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, isqrt


def bits(word, m):
    return [t for t in range(m) if (word >> t) & 1]


def minimal(terms):
    return {x for x in terms if not any(y < x for y in terms)}


def groups(m, count, panels):
    """Project the slot and tag constraints to required sets of variable edges.

    The display relation in this fixture is at least two of m, implemented by
    one local relation on the whole small display. Enumerating required sets
    checks equality on the full product cube by comparing upward closures.
    """
    slots = list(product(range(count), range(m)))
    tags = [(a, b, s) for a, b in combinations(range(count), 2) for s in range(m)]
    active = range(1, panels + 1)
    edges = {}
    for (a, s), (b, t) in combinations(slots, 2):
        if a != b:
            for u, v in product(active, repeat=2):
                edges[a, s, u, b, t, v] = (a, b, s, u, v, t)
    assert len(set(edges.values())) == len(edges) == comb(count, 2) * (m * panels) ** 2
    need = {
        frozenset((a, b, s, u, v, t) for t in pair)
        for a, b, s in tags
        for u, v in product(active, repeat=2)
        for pair in combinations(range(m), 2)
    }
    valid, relaxed = set(), set()
    for a, b, s in tags:
        # These are exactly the choices adjacent to the tag vertex.
        choices = [active if (g, h) == (a, s) else range(panels + 1)
                   if g == b else [0] for g, h in slots]
        for config in product(*choices):
            used = [(g, h, z) for (g, h), z in zip(slots, config) if z]
            # Consistency with the display constraint for this same tag.
            if sum(g == b for g, _, _ in used) < 2:
                continue
            term = set()
            compatible = True
            for first, second in combinations(used, 2):
                if first[0] == second[0]:
                    compatible &= first[2] == second[2]
                else:
                    term.add(edges[first + second])
            relaxed.add(frozenset(term))
            if compatible:
                valid.add(frozenset(term))
    assert minimal(valid) == need
    false_positives = minimal(relaxed) - need
    assert false_positives and all(len(s) == 2 for s in false_positives)
    for term in false_positives:
        assert len({edge[:-1] for edge in term}) == 2
    print("slots", (m, count, panels), "edges", len(edges),
          "minterms", len(need), "mixed-panel errors", len(false_positives))


def compare():
    """All images of affine polynomials at four distinct arguments over F_7."""
    m, k = 7, 4
    words = range(1 << m)
    images = {sum(1 << t for t in {(a * s + b) % m for s in range(1, k + 1)})
              for a, b in product(range(m), repeat=2)}
    supports = [s for s in images if 2 * s.bit_count() >= k]
    passes = [any((w & s) == s for s in supports) for w in words]
    maps = [[sum(1 << ((a * s + b) % m) for s in bits(w, m)) for w in words]
            for a in range(1, m) for b in range(m)]
    total, incomparable, different = 0, 0, 0
    for r in words:
        if passes[r]:
            continue
        for y in supports:
            contained = [s for s in supports if s & ~(r | y) == 0]
            fewest = min((s & ~r).bit_count() for s in contained)
            for s in contained:
                if (s & ~r).bit_count() != fewest:
                    continue
                different += s != y
                for a in bits(s & ~r, m):
                    for phi in maps:
                        p = phi[s]
                        n = phi[(r | s) ^ (1 << a)]
                        assert passes[p] and not passes[n]
                        assert p & ~n == phi[1 << a] and n & ~p == phi[r] & ~p
                        incomparable += bool(n & ~p)
                        total += 1
    assert different and incomparable
    print("affine comparisons", total, "incomparable", incomparable,
          "other minimizing supports", different)


def order_checks():
    m, k, L = 6, 2, 3
    words = range(1 << m)
    marked = (1 << L) - 1
    # Smallest earlier position is the most desirable.
    tables = [[sum(w[t] for t in bits(x, m)) for x in words]
              for w in combinations_with_replacement(range(3, -1, -1), m)]
    game = [int((x & 3) == 3 or x.bit_count() >= 4) for x in words]
    assert game[3] and game[60] and not game[13] and not game[50]
    # An order between positions zero and two fails in either direction.
    bad = [int((x & 3) == 3 or (x & 12) == 12) for x in words]
    assert bad[3] and not bad[6] and bad[12] and not bad[9]
    gains, tails = 0, 0
    for p, n in product(words, repeat=2):
        lost = p & ~n
        if lost.bit_count() == 1 and n & ~p & (lost - 1):
            gains += 1
        elif not p & marked and p.bit_count() <= k and (n & marked).bit_count() >= k:
            tails += 1
        else:
            continue
        # Comparing scores covers every quota simultaneously.
        assert all(row[p] <= row[n] for row in tables) and game[p] <= game[n]
    print("ordered weight lists", len(tables), "gains", gains, "extra tail cases", tails)


def rank():
    cases = 0
    for D in (32, 64, 128, 256):
        U = 1 + isqrt(D - 1)
        f = D // 2 - 1
        assert f + 2 * U <= D
        for Q in (3, 10, 45, 171):
            scale = Q * (D // 2 + U)
            for live, edges in product(range(f + 1), range(Q + 1)):
                W = Q * (D + 2 * U + live) + U * edges
                z = not (W >= 2 * scale)
                zp = not (W >= 3 * scale or (z and W >= scale))
                assert (z, zp) == (False, True)
                cases += 1
    print("legal transcript cases", cases)


def thinning():
    m = 64
    p = Fraction(1, 128)
    prob = sum(comb(m - 1, i) * p**i * (1 - p)**(m - 1 - i)
               for i in range(m // 4, m))
    assert prob < Fraction(1, 10**19)
    print("invisible probability", format(float(prob), ".6g"))


if __name__ == "__main__":
    groups(2, 2, 2)
    groups(3, 3, 2)
    compare()
    order_checks()
    rank()
    thinning()
