"""Check all source patterns needed in the widening argument on fixed examples."""
from itertools import combinations, product
from controls import components


def case(s, span, a):
    k = span // 3
    p = s - 4 * k - 1
    assert p >= 2 and p + 1 >= span and k >= 1
    assert 2 * s - 2 <= a <= p * (p + 1) + 8 * k - 1

    tree = {(i, 0) for i in range(p)} | {(0, j) for j in range(p + 1)}
    chords = sorted(set(product(range(p), range(p + 1))) - tree)
    filler = chords[-1]
    base = tree | set(chords[:a - 2 * s + 2])
    direct = [(p, j) for j in range(span)]
    spokes = []
    reserve = []
    for i in range(2 * k):
        v = p + 1 + 2 * i
        base.update(product((v, v + 1), repeat=2))
        spokes.append(((0, v), (p, v)))
        reserve.append(((v, v), (v, v + 1)))
    assert len(base) == a and filler not in base

    checks = 0

    def verify(edges, weight, expected):
        nonlocal checks
        assert len(edges) == weight
        assert a - 1 <= weight <= a + span
        assert all(len(c) % 2 == 0 for c in components(s, edges)) == expected
        checks += 1

    for z in range(k + 1):
        for used in combinations(range(2 * k), z):
            for signs in product((0, 1), repeat=z):
                x = base | {spokes[i][b] for i, b in zip(used, signs)}
                verify(x, a + z, False)
                verify(x | set(direct[:span - z]), a + span, True)
                for e in direct:
                    good = x | {e}
                    verify(good, a + z + 1, True)
                    # One fixed set of z+1 reserves, even when used by spokes.
                    low = good - {l for l, _ in reserve[:z + 1]}
                    verify(low, a, True)
                    for left, right in reserve[:z + 1]:
                        meet = low - {right}
                        verify(meet | {left}, a, True)
                        verify(meet, a - 1, False)
                        verify(meet | {filler}, a, False)
                if z == k:
                    continue
                free = sorted(set(range(2 * k)) - set(used))
                for fresh in combinations(free, k):
                    q = x | {spokes[i][0] for i in fresh}
                    verify(q, a + z + k, False)
                    repairs = [spokes[i][1] for i in fresh] + direct
                    for e in repairs:
                        verify(q | {e}, a + z + k + 1, True)
                    verify(q | set(repairs[:span - z - k]), a + span, True)
    return checks


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    for s, span in ((7, 3), (18, 3), (18, 4), (18, 5), (32, 6), (48, 9)):
        k = span // 3
        p = s - 4 * k - 1
        lo, hi = 2 * s - 2, p * (p + 1) + 8 * k - 1
        starts = sorted({lo, min(hi, s * s // 2), hi})
        print("side, span, starts, checks", s, span, starts,
              sum(case(s, span, a) for a in starts), flush=True)
