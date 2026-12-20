"""Exact controls for transitive logarithmic blocks. Use python3.13 -B."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product


def select(a, h):
    return sum(1 << i for i, role in enumerate(a)
               if role == 2 and a[i & ~1:(i & ~1)+2].count(1) <= h)


def permute(word, order):
    return sum(((word >> j) & 1) << i for i, j in enumerate(order))


def laws():
    orders = [tuple(2*(i ^ s) + (j ^ (t if i else u))
                    for i, j in product(range(2), repeat=2))
              for s, t, u in product(range(2), repeat=3)]
    assert len(set(orders)) == 8 and {order[0] for order in orders} == set(range(4))
    moves = {o: [permute(w, o) for w in range(16)] for o in orders}
    tested = pairs = 0
    for a, h in product(product(range(3), repeat=4), (0, 1)):
        v = select(a, h)
        for o in orders:
            assert select(tuple(a[i] for i in o), h) == moves[o][v]
        for d in range(16):
            def weights(v, d, c):
                return 1 if ((d & v).bit_count() + c.bit_count()) % 2 else 3
            # Denominator 32 conditional on each main report.
            w = [weights(v, d, c) for c in range(16)]
            assert sum(w) == 32 and sum(abs(t-2) for t in w) == 16
            for c in range(16):
                for o, transform in moves.items():
                    assert w[c] == weights(transform[v], transform[d], transform[c])
                    tested += 1
                for i in range(4):
                    if c >> i & 1 == 0:
                        assert w[c] + w[c ^ (1 << i)] == 4
                        pairs += 1
    return tested, pairs


def adversary():
    # Low two bits T, high two X. Crossover 1/8. One message with a
    # randomized encoder. The decoder can report the OTHER field.
    post, detailed = defaultdict(Counter), defaultdict(Counter)
    moments = defaultdict(lambda: [0, F()])
    both = other = 0
    for x, d, r, w in product(range(16), range(4), range(2), range(16)):
        m = (x + r + (x >> 2)*d + d) % 3
        weight = 7**(4 - (x ^ w).bit_count())
        post[w, m][x, d] += weight
        for a, b in product(range(3), repeat=2):
            seen = sum(1 << (i + 2*(v-1)) for i, v in enumerate((a, b)) if v)
            y = seen & w
            detailed[w, m, seen, y][x, d] += weight
            for tape in range(2):
                choice = (m + y + tape + seen) % 4
                reported = (choice << 2) | (3 ^ choice)
                picked = reported & ~seen
                if not picked:
                    continue
                both += int(picked == reported)
                other += int(((picked << 2) | (picked >> 2)) & seen != 0)
                guess = (3*y + 5*m + tape + (seen >> 1)) % 16
                bad = (guess ^ w) & picked
                wrong = ((guess ^ x) & picked) & ~bad
                moment = 2**wrong.bit_count() * F(3,4)**bad.bit_count()
                stats = moments[m, seen, y, tape, x]
                stats[0] += weight
                stats[1] += weight * moment
    assert both and other
    for (w, m, seen, y), counter in detailed.items():
        assert counter == post[w, m]
    for mass, weighted in moments.values():
        assert weighted <= mass
    return len(detailed), len(moments), other


def constants():
    p, q = F(1, 2**266), F(1, 2**256)
    assert F(3, 4)**12 >= F(1, 2**5)
    assert F(5,3)*p < 2*p < 7*p/2
    assert 256//32 - 1 == 7 and 256//128 - 1 == 1
    assert (4**4)**2 < 2**7 * (3**3)**2
    assert 2*p + F(1,64) < F(1,32)
    assert 2*p < q/128 == 8*p


if __name__ == "__main__":
    constants()
    print("permutation scores and projection pairs", laws())
    print("posterior fibers, adaptive moments, switched fields", adversary())
