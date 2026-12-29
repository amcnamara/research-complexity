"""Small-set audit of the image recurrence before label compression.

Use only three real bits, one auxiliary bit, six stages. The oracle sets W
are used for assertions and to check the good-projection premise.
"""
from collections import Counter
from functools import lru_cache
from itertools import product


def join(left, right):
    return frozenset(x ^ y for x in left for y in right)


N = 6
REAL = 8
NAMES = (0,) + tuple(1 << k for k in range(N))
EXTRAS = (0, 1, 2, 4, 8)
ZERO = frozenset((0, REAL))
stats = Counter()


def test(cols, C, bits, a, g):
    states = {(0, 0): {(j, R): ZERO for j in EXTRAS for R in NAMES}}
    W = {0}
    p = 0
    total = bits.bit_count()
    assert a <= total < a+g
    for h, A in enumerate(cols):
        enabled = (bits >> h) & 1
        prev, W = W, W | {y ^ A for y in W} if enabled else W
        p += enabled
        rho = len(W).bit_length()-1

        @lru_cache(None)
        def fiber(r, j, R):
            return frozenset(Y + REAL*z for Y in W for z in (0, 1)
                             if (C[Y] ^ (j*z) ^ R) % (1 << r) == 0)

        if not any(all(fiber(rho, j, R) for R in NAMES) for j in EXTRAS):
            stats['failed trial hypothesis'] += 1
            return
        dest, residues = {}, {}
        for (w, r), tab in states.items():
            def request(k, Q):
                out = tab[k, 0]
                for U in NAMES[1:]:
                    if U & Q:
                        out = join(out, tab[k, U])
                return out

            def member(V):
                return any(V in request(k, C[V]) for k in EXTRAS)

            hit = member(A)
            assert not hit or A in prev
            if w == p-enabled and r == len(prev).bit_length()-1:
                assert hit == (A in prev)
                stats['incoming hit' if hit else 'incoming miss'] += enabled
            for used, inc in ((0, 0), (1, 0), (1, 1)):
                x, t = w+used, r+inc
                if used > enabled or x > p or total-p < a-x:
                    continue
                if used and not inc and not hit:
                    if rho + x > t + p:
                        stats['would lose lower rank bound without hit'] += 1
                    continue
                assert rho + x <= t + p and rho-g <= t <= rho+2
                key = (x % (g+1), t % (g+3))
                assert residues.setdefault(key, (x, t)) == (x, t)
                out = dest.setdefault((x, t), {z: set() for z in tab})
                if not inc:
                    for z in tab:
                        out[z].update(tab[z])
                    continue
                for k, j, lam, c in product(EXTRAS, EXTRAS, range(2), range(2)):
                    delta = lam * A
                    shared = request(k, C[delta] ^ (j*c))
                    for R in NAMES:
                        for row in join(shared, tab[k, R]):
                            if row >= REAL:
                                continue
                            y = row ^ delta
                            if not ((C[y] ^ (j*c) ^ R) & (1 << r)):
                                out[j, R].add(y+REAL*c)
        states = {}
        for (w, r), table in dest.items():
            for (j, R), row in table.items():
                actual = fiber(r, j, R)
                assert row <= actual
                stats['tested tables'] += 1
                stats['underfilled'] += row != actual
                if (w, r) == (p, rho):
                    assert row == actual
                    stats['exact true tables'] += 1
            if not any(all(table[j, R] for R in NAMES) for j in EXTRAS):
                stats['removed by unit guard'] += 1
                stats['would lose upper rank bound without guard'] += r > rho+1
                continue
            assert w <= p < w+g and rho+w <= p+r and r <= rho+1
            states[w, r] = table
            stats['off-rank retained'] += r != rho
        assert (p, rho) in states
    answers = set()
    for table in states.values():
        for V in range(REAL):
            for j in EXTRAS:
                req = table[j, 0]
                for U in NAMES[1:]:
                    if U & C[V]:
                        req = join(req, table[j, U])
                if V in req:
                    answers.add(V)
    assert answers == W
    stats['good masks with interval and trial'] += 1
    stats['final positive'] += len(answers)
    stats['final negative'] += REAL-len(answers)


if __name__ == '__main__':
    for cols, rows, (a, g) in product(
            [(0, 0, 0, 0, 0, 0), (1, 2, 4, 3, 5, 7), (7, 7, 7, 1, 1, 7),
             (1, 1, 2, 2, 4, 4), (0, 3, 5, 6, 7, 0)],
            [(1, 2, 4), (2, 4, 1), (3, 1, 3), (0, 5, 2), (0, 0, 0)],
            [(0, 2), (2, 3), (4, 3), (6, 1)]):
        C = tuple(sum(((x & w).bit_count() % 2) << i for i, w in enumerate(rows))
                  for x in range(REAL))
        for bits in range(1 << N):
            if a <= bits.bit_count() < a+g:
                test(cols, C, bits, a, g)
    for label, count in sorted(stats.items()):
        print(label, count)
        assert count > 0
