"""Adversarial predictable panel choices. Integer arithmetic after rescaling."""
from itertools import combinations
from functools import cache
from math import comb

n, k, depth = 6, 4, 4
triples = [sum(1 << i for i in s) for s in combinations(range(n), 3)]
panels = [sum(1 << i for i in s) for s in combinations(range(n), k)]


@cache
def features(s):
    active = tuple(e for e in triples if e & ~s == 0)
    pairs = tuple((e, f) for e, f in combinations(triples, 2)
                  if e & ~s and e & ~s == f & ~s)
    return active, pairs


def scores(s, m, M):
    active, pairs = features(s)
    # Predictable marginal signal and Frobenius mass on admissible entries.
    return sum(m.get(i, 0)**2 for i in active) + sum(M.get(p, 0)**2 for p in pairs)


def run():
    totals = [0]*6
    choices = [set() for _ in range(depth)]

    def visit(t, last, m, M):
        if t == depth:
            mixed = 2*sum(v*m.get(i, 0)*m.get(j, 0) for (i, j), v in M.items())
            for i, x in enumerate((1, sum(v*v for v in m.values()),
                                   sum(v*v for v in M.values()), mixed,
                                   abs(mixed), int(mixed != 0))):
                totals[i] += x
            return
        if t == 0:
            s = panels[0]
        else:
            pool = [p for p in panels if (p & last).bit_count() == k-1]
            s = max(pool, key=lambda p: (scores(p, m, M),
                    sum(m.get(i, 0) for i in features(p)[0]), p))
        choices[t].add(s)
        active, pairs = features(s)
        mixed_in = 2*sum(v*m.get(i, 0)*m.get(j, 0) for (i, j), v in M.items())
        # At each prefix verify the unnormalized harmonic identity, including
        # histories with nonzero mixed terms.
        mixed_sum = 0
        for x in range(1 << n):
            if x & ~s:
                continue
            z, Z = m.copy(), M.copy()
            for i in active:
                z[i] = m.get(i, 0) + (-1)**((i & x).bit_count())
            for i, j in pairs:
                Z[i, j] = M.get((i, j), 0) + (-1)**(((i ^ j) & x).bit_count())
            mixed_sum += 2*sum(v*z.get(i, 0)*z.get(j, 0) for (i, j), v in Z.items())
            visit(t+1, s, z, Z)
        assert mixed_sum == (1 << k)*mixed_in

    visit(0, 0, {}, {})
    count = 1 << (k*depth)
    assert totals[:4] == [count, count*depth*comb(k, 3),
                           count*depth*len(features(panels[0])[1]), 0]
    assert totals[4] and len(choices[-1]) > 1
    print("adaptive path totals", totals, "panel counts", [len(x) for x in choices])


if __name__ == "__main__":
    run()
