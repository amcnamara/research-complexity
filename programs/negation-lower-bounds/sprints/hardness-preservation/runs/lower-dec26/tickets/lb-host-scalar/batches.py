"""Finite probe checks. No lower bound for the seed is assumed by these controls."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement

from rise import monotone, subsets


def dual(f):
    return [f[-1] - x for x in reversed(f)]


def width(f):
    """Supermodular width from marginal gains, testing all proper subsets."""
    all_bits = len(f)-1
    best = 0
    for x in range(all_bits+1):
        for j in range(all_bits.bit_length()):
            v = 1 << j
            if v & x:
                continue
            jump = f[x | v] - f[x]
            if jump == 0:
                continue
            for t in subsets(x):
                if t.bit_count() > best and all(f[(x ^ q) | v]-f[x ^ q] < jump
                                               for q in subsets(t) if q):
                    best = t.bit_count()
    return best


def ranks():
    counter = Counter()
    cube = 15
    n = 3**4
    ordered = {x: sorted(subsets(x), key=int.bit_count) for x in range(16)}
    for f in monotone(4, 3):
        counter['ranks'] += 1
        up, down = 1+width(f), 1+width(dual(f))
        switches = {}
        for top in range(16):
            for bot in subsets(top):
                if f[top] <= f[bot]:
                    continue
                ls = ordered[top ^ bot]
                a = next(t for t in ls if f[bot | t] > f[bot])
                b = next(t for t in ls if f[top ^ t] < f[top])
                assert a.bit_count() <= up and b.bit_count() <= down
                counter['faces'] += 1
                if a.bit_count() < b.bit_count() or (a.bit_count() == b.bit_count() and bot % 2):
                    switches[bot, top] = (a, True)
                else:
                    switches[bot, top] = (b, False)

        for allowance in [0, 1]:
            # Stop after a batch. Under the tilted law weights are integers
            # on the space of 3^4 equally likely tapes.
            cut = 2
            e = max([1]+[t.bit_count() for (x, y), (t, _) in switches.items()
                         if f[y]-f[x] > allowance])
            cost = reached = mass = 0

            def run(x, y, weight, t=0, favor=True):
                nonlocal cost, reached, mass
                count = 4-(x ^ y).bit_count()
                if t == 0:
                    if count >= cut or f[y]-f[x] <= allowance:
                        cost += count*weight
                        mass += weight
                        reached += weight*(count >= cut)
                        counter['overshoots'] += int(count > cut)
                        return
                    t, favor = switches[x, y]
                    counter['up' if favor else 'down'] += 1
                v = t & -t
                assert weight % 3 == 0
                run(x | v, y, weight//3*(2 if favor else 1), t ^ v if favor else 0, favor)
                run(x, y ^ v, weight//3*(1 if favor else 2), 0 if favor else t ^ v, favor)

            run(0, cube, n)
            assert mass == n and cut*reached <= cost
            assert cost*2**e <= n*(f[-1]-f[0])*3**(e+1)
            counter['policies'] += 1
    return dict(counter)


def quorum():
    # Test arbitrary overlaps and repeated votes. A dual batch uses
    # exactly the same calculation with zero and one interchanged.
    counter = Counter()
    m = 5
    full = (1 << m)-1
    formulas = [(1,), (2, 12), (3, 5, 17), (6, 24), (7, 25), (7, 23), (8, 16)]
    for fs in combinations_with_replacement(formulas, 4):
        e = max(t.bit_count() for f in fs for t in f)
        for a in range(1, 5):
            @lru_cache(None)
            def check(x, y, t):
                depth = m-(x ^ y).bit_count()
                tapes = 3**(m-depth)
                low = sum(any(v & x == v for v in f) for f in fs)
                high = sum(any(v & y == v for v in f) for f in fs)
                if not t:
                    if low >= a or high < a:
                        return 0, 0
                    f = next(f for f in fs if any(v & y == v for v in f)
                             and not any(v & x == v for v in f))
                    t = next(v & ~x for v in f if v & y == v)
                    counter['attempts'] += 1
                v = t & -t
                cost1, wins1 = check(x | v, y, t ^ v)
                cost0, wins0 = check(x, y ^ v, 0)
                cost = tapes + 2*cost1 + cost0
                wins = 2*wins1 + wins0 + (2*tapes//3 if t == v else 0)
                assert wins <= tapes*a
                assert cost*2**e <= wins*3**(e+1)
                return cost, wins

            check(0, full, 0)
            counter['rounds'] += 1
    return dict(counter)


if __name__ == "__main__":
    print(ranks())
    print(quorum())
