"""Positive selectors built only from thresholds and conjunctions."""
from math import comb
from random import Random

from fixture import Graph, bits


def selectors(rows, s, H, d):
    n = len(rows)
    high = bits(i for i in range(n) if rows[i].bit_count() >= s + 6*d + 5)
    M = s + H + 4*(d + 1) + 2*d
    # Actual thresholds on the other outputs, even off the promise.
    low = bits(i for i in range(n)
               if high.bit_count() - (high >> i & 1) >= M)
    out = bits(i for i in range(n) if high >> i & 1 and
               (rows[i] & low).bit_count() >= 4*d)
    picked = bits(i for i in range(n) if high >> i & 1 and
                  out.bit_count() - (out >> i & 1) >= M - H)
    count = sum((rows[i] & picked).bit_count() for i in range(n)
                if picked >> i & 1) // 2
    return high, out, picked, count


def on_promise(g, deleted):
    h, out, C, count = selectors(g.rows, g.s, g.H, g.d)
    expected = bits(g.pad + g.core + g.X[0] + g.X[1] + g.P + g.Q)
    assert h == expected and C == bits(g.core) and out == expected ^ C
    assert count == comb(g.H, 2) - deleted


def trial(v, unions):
    g = Graph(v, unions)
    rng = Random(v + unions)
    checks = 0
    for r in range(g.d):
        g.begin(r)
        # Independent partial advances to check that the selector
        # works even for graphs off the equal-step schedule.
        for _ in range(5):
            on_promise(g, 0)
            i, j = rng.sample(g.core, 2)
            g.rows[i] ^= 1 << j
            g.rows[j] ^= 1 << i
            on_promise(g, 1)
            g.rows[i] ^= 1 << j
            g.rows[j] ^= 1 << i
            checks += 2
            for a in (0, 1):
                for comp, pool in enumerate((g.main, g.comp)):
                    for i in rng.sample(pool[a], len(pool[a]) // 3):
                        g.core_step(a, i, comp)
            for pair in rng.sample(g.match, len(g.match) // 3):
                g.outside_step(pair)
        g.finish()
    on_promise(g, 0)
    isolated = [((1 << g.h) - 1) ^ (1 << i) if i < g.h else 0 for i in range(v)]
    assert selectors(isolated, g.s, g.H, g.d)[-1] == 0 < comb(g.H, 2)
    return checks + 1


if __name__ == "__main__":
    assert __debug__
    for variant in (False, True):
        print("union repair", variant, sum(trial(v, variant) for v in (640, 705, 960, 1025)),
              "promise checks and four isolated clique failures")
