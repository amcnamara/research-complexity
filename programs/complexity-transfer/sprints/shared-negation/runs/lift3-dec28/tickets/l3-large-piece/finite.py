"""Finite truth tables for a triangle with binary active labels."""

from itertools import product


def par(x):
    return x.bit_count() % 2


def crosses():
    # Two shares, two addresses and four strings per letter.
    letters = list(product(range(2), range(2), range(4)))
    tables = [tuple(((u >> j) if a == b else (v >> i)) & 1
                    for a, i, u in letters) for b, j, v in letters]
    sizes = {sum(t) for t in tables}
    assert sizes == {4, 8, 12}
    # The three incident pairs are (0,1), (1,2), (2,0).
    runs = 0
    for cols in product(tables, repeat=3):
        defects = set()
        for bits in product(range(2), repeat=3):
            row = [t.index(b) for t, b in zip(cols, bits)]
            got = [t[i] for t, i in zip(cols, row)]
            bad = sum(1 << u for u in range(3)
                      if got[u] ^ got[(u + 1) % 3] ^ (u == 0))
            defects.add(bad)
        assert defects == {1, 2, 4, 7}
        runs += 1
    print("crossed tables", len(tables), "one counts", sorted(sizes),
          "triple choices", runs)


def nibble(mask, u):
    return (mask >> (4 * u)) & 15


def marginals(t):
    # At a socket the four permission positions have active labels
    # (1,1), (2,1), (1,2), (2,2), in that order.
    return (par(t & 5), par(t & 10)), (par(t & 3), par(t & 12))


def upward(supports):
    ans = set(supports)
    for i in range(12):
        ans.update({x | (1 << i) for x in ans})
    return ans


def permissions():
    # Inner supported coefficients. Only socket 0 starts with an odd equation.
    inner = set()
    for mask in range(1 << 12):
        if not par(nibble(mask, 0)):
            continue
        pairs = [marginals(nibble(mask, i)) for i in range(3)]
        if all(pairs[i][1] == pairs[(i + 1) % 3][0] for i in range(3)):
            inner.add(mask)

    # Each path site has coefficients for 00,11. A forced 1 at the source
    # leaves just the three copies of 11 under matching and odd total.
    paths = []
    for path in product(range(4), repeat=3):
        if all(par(s) for s in path) and all(p == q for p, q in zip((2,) + path, path)):
            paths.append(path)
    assert paths == [(2, 2, 2)]
    # In the outer triangle each of the three sockets has 5 possible
    # coefficients including inactive. Check all triples without presuming
    # the inactive coefficients vanish.
    outer = set()
    for c in product(range(32), repeat=3):
        if not all(par(t) for t in c):
            continue
        if (c[0] >> 4, par(c[0] & 15)) != (0, 1):
            continue
        left, right = [], []
        for t in c:
            pairs = marginals(t & 15)
            left.append((t >> 4,) + pairs[0])
            right.append((t >> 4,) + pairs[1])
        if all(right[i] == left[(i + 1) % 3] for i in range(3)):
            assert all(t < 16 for t in c)
            outer.add(sum(t << (4 * i) for i, t in enumerate(c)))
    assert outer == inner
    accepted = upward(outer)
    assert accepted == upward(inner)
    coherent = {sum(1 << (4 * i + b[i] + 2 * b[(i + 1) % 3]) for i in range(3))
                for b in product(range(2), repeat=3)}
    assert coherent <= inner
    for i in range(12):
        bit = 1 << i
        assert any(w & bit and w in accepted and (w ^ bit) not in accepted for w in coherent)
    print("active supports", len(inner), "allowed words", len(accepted), "out of 4096",
          "without a coherent row", len(accepted - upward(coherent)))

    # Even when the entire active triangle is seen, every proper subset
    # of the path interiors can be respected at the all-disabled word.
    for observed in range(7):
        hole = next(i for i in range(3) if not observed & (1 << i))
        edge = [int(j <= hole) for j in range(4)]
        assert edge[0] == 1 and edge[3] == 0
        assert all(edge[i] == edge[i + 1] for i in range(3) if observed & (1 << i))
    assert not any(b[0] and not b[-1] and len(set(b)) == 1
                   for b in product(range(2), repeat=4))
    print("repairs for all 7 proper path observations, all 12 free permissions essential")


def padding():
    # Exhaust capacity inequalities even when one position per exterior
    # socket is all that the exterior contains. Offset D cancels.
    cases = 0
    for total in range(1, 20):
        for reserved in range(1, total + 1):
            for occupied in range(1, reserved + 1):
                for forced in range(total - reserved + 1):
                    for a in range(occupied + forced, total - reserved + occupied + 1):
                        p = a - occupied
                        assert forced <= p <= total - reserved
                        assert p + occupied == a and p + reserved <= total
                        cases += 1
    print("exterior counts", cases)


if __name__ == "__main__":
    crosses()
    permissions()
    padding()
