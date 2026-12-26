"""One selector per stage, actual clique checks and common prefixes."""
from itertools import combinations, product
from math import comb
from random import Random


def words():
    # Binary incidence for a complete 2 by 2 host. A matching selects
    # either the two diagonal bits or the two off-diagonal bits.
    return [x for x in range(16) if x & 9 == 9 or x & 6 == 6]


def placements():
    yes = words()
    no = [x for x in range(16) if x not in yes]
    # Vertices: anchor 0, three selectors, two options on each
    # of two rows. At order 8, four vertices are needed.
    fixed = {(0, i) for i in range(4, 8)} | {(4, 7), (5, 6)}
    cliques = [set(combinations(q, 2)) for q in combinations(range(8), 4)]
    count = 0
    for xs in product(range(16), repeat=3):
        edges = fixed | {(i+1, j+4) for i, x in enumerate(xs)
                         for j in range(4) if (x >> j) & 1}
        for i in range(3):
            actual = edges | {(0, i+1)}
            assert any(q <= actual for q in cliques) == (xs[i] in yes)
            count += 1
    # Each trial has one yes/no pair, with one edge exchanged at
    # the anchor. Prefix slots belong to different cells.
    cases = 0
    for i in (1, 2):
        for xs in product(*([no]*i+[yes]*(3-i))):
            edges = fixed | {(a+1, j+4) for a, x in enumerate(xs)
                             for j in range(4) if (x >> j) & 1}
            marked = edges | {(0, i+1)}
            other = edges | {(0, i)}
            assert any(q <= marked for q in cliques)
            assert not any(q <= other for q in cliques)
            assert marked ^ other == {(0, i), (0, i+1)}
            extra = sum((8 if a < i else 4)-x.bit_count() for a, x in enumerate(xs))
            assert len(marked)+extra == len(other)+extra == len(fixed)+1+12+4*i
            cases += 1
    return count, cases


def bounds():
    n = tight = 0
    for k in range(1, 6):
        for bits in product((0, 1), repeat=2*k):
            y, z = bits[:k], bits[k:]
            lifted = sum(y)-sum(z)
            links = sum(a-b for a, b in zip(y, z[1:]))
            assert lifted == y[-1]-z[0]+links
            assert lifted <= 1+links
            tight += lifted == 1+links
            n += 1
    return n, tight


def price():
    rng = Random(872)
    sizes = prefixes = 0
    for u, k in product(range(3, 200), (2, 3, 5, 8, 32)):
        v = 4096*(k+1)*u
        m0, m, r = comb(u, 2), comb(v, 2), 40*(k+1)*u
        assert r <= v//64
        for _ in range(12):
            b = (v+1)//2-rng.randint(3, r)
            low, optional = comb(b, 2), b*(v-b-r)
            high = comb(b+r, 2)
            assert 3*(high+1) < m and 3*(low+optional) > 2*m
            d = rng.randrange(1, m0+1)
            a = rng.randrange(m0-d+1)
            assert (k+1)*(m0+2*d)+1 <= m//12
            for fixed in (low, high):
                base = m//2-fixed-1-(k+1)*(a+d)-d
                assert 0 <= base <= optional-2*(k+1)*d
                for j in (1, k):
                    assert fixed+base+1+j*(a+2*d)+(k+1-j)*(a+d) == m//2+(j-1)*d
                sizes += 1
    for d in range(1, 51):
        for y, z in product(range(d+1), repeat=2):
            assert d-y <= d <= 2*d-z
            prefixes += 1
    return sizes, prefixes


if __name__ == "__main__":
    print("clique tests, adjacent swaps", placements())
    print("telescopes, tight", bounds())
    print("host prices, prefix tests", price())
