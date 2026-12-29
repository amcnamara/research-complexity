"""Arithmetic controls for dense labels and the separated replacement tests."""
from faults import answer, choices, decoded


def dense(p, largest):
    v = p // 16
    possible = {b << j for b in range(1, largest + 1) for j in range(p.bit_length() + 1)}
    bonus = 16 if p in possible else 0
    n = p + bonus
    # One or two positive units per port. Count ordinary choices, doubled
    # choices and an optional coherent base. One bonus vertex when needed.
    ones = p - bonus
    assert ones >= 16
    assert max((z for z in possible if z <= n)) <= n - 16
    # Every count from zero is attainable provided a unit remains.
    assert ones - 16 >= 1 and ones - (v - bool(bonus)) >= 1
    count = 0
    for b in range(1, largest + 1):
        k = (n // b).bit_length()
        m = 1 << (k - 1)
        assert m * b <= n - 16 and (m // 2) * b >= v + bool(bonus)
        for j in range(k):
            h = 1 << j
            plus = m // 2 if h == m else m
            minus = m if h == m else m - 1
            assert not plus & h and minus & h
            assert v + bool(bonus) <= plus * b <= n
            assert minus * b <= n - 16
            count += 2
    # The least larger or equal power of two gives a dense leading obstruction.
    top = 1 << (p - 1).bit_length()
    assert p - (top - p) >= 1
    assert decoded(top, top.bit_length(), {top: 1}) == top - 1
    return count


def erase(p, g, b):
    assert p % 16 == 0 and g % b == 0
    v, d = p // 16, g // b
    delta = int((p // g).bit_count() == 1)
    # Order the raw bits with a coherent row first, one of its vertices
    # represented at bit zero and its other 15 ports at the very end.
    yes = [(1 << w) - 1 for w in range(v, p + 1)]
    no = [(1 << (w + 1)) - 2 for w in range(p - 16 + 1)]

    def label(w, f):
        return 4 * d * (w // g + delta * (w > 0)) + 3 * d * f + w % g // b

    q = {x: label(x.bit_count(), 1) for x in yes}
    q.update({y: label(y.bit_count(), 0) for y in no})
    k = max(q.values()).bit_length()
    high, low, witnessed = choices(q, k, yes, no)
    assert set(high) == set(low) == {d, 2 * d}
    assert len(witnessed) == 2 * k
    for j in range(k):
        h = 1 << j
        for val in (0, 1):
            table = high if val else low
            if h in table:
                x = table[h][1]
            else:
                x = next(z for z in (no if val else yes) if bool(q[z] & h) == val)
            a = decoded(q[x], k, {h: val})
            assert answer(q[x], x, a, bool(x & 1), high, low) != bool(x & 1)
    # Control for *all* legal weights and signs, including untested gaps.
    fixed = {1 << j: int(not ((d + 1) >> j & 1)) for j in range((4 * d - 1).bit_length())}
    for w in range(p + 1):
        for sign in (0, 1):
            a = decoded(label(w, sign), k, fixed)
            assert a % (4 * d) == d + 1
            # Give each cone its most favorable possible raw input.
            assert not any(t & a == t for t, _ in high.values())
            assert not any(a & s == a for s, _ in low.values())
            assert (a < label(w, sign)) == bool(sign)
    return 2 * k, 2 * (p + 1)


if __name__ == "__main__":
    votes = sum(dense(p, p.bit_length()) for p in range(256, 8193, 16))
    print("dense witness inequalities", votes)
    results = [erase(p, g, b) for p in range(512, 1313, 16)
               for g in (16, 32, 64) for b in (1, 2, 4) if g // b >= 4]
    print("scales, single clamps, simultaneous label tests", len(results),
          *(sum(z) for z in zip(*results)))
