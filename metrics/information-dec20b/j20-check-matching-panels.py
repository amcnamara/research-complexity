"""Exact stress test: choose the next overlapping 2 by 2 panel greedily.
The shared vertex is always included. The test uses wider panels at small n.
"""
from fractions import Fraction as F
from itertools import combinations, product

pairs = list(combinations(range(3), 2))
panels = [tuple(i*3+j for i in a for j in b) for a, b in product(pairs, repeat=2)]
signs = [tuple(u*v*w for v in (v1, v2) for w in (w1, w2))
         for u, v1, v2, w1, w2 in product((-1, 1), repeat=5)]
assert all(a*b*c*d == 1 for a,b,c,d in signs)


def visit(t, stopped, full, count):
    global cross, tv_sum, over_sum, changed, nodes, mass
    # Each candidate prior probability is 1/9. All weights have denominator 2^t.
    if t == 3:
        scale = 9 * 2**t * 32**t
        mass += F(sum(stopped), scale)
        tv_sum += F(abs(sum(stopped)-sum(full)), 2*scale)
        cross += F(sum(s for s,c in zip(stopped, count) if c >= 2), scale)
        over_sum += F(sum(abs(s-f) for s,f in zip(stopped, full)), 2*scale)
        return
    panel = max(panels, key=lambda p: sum(stopped[i] for i in p))
    changed += int(panel != panels[0])
    nodes += 1
    increments = []
    for reply in signs:
        s, f, hits = [2*i for i in stopped], [2*i for i in full], list(count)
        for idx, y in zip(panel, reply):
            f[idx] += y*full[idx]
            if count[idx] < 2:
                s[idx] += y*stopped[idx]
            hits[idx] += 1
        increments.append(sum(s)-2*sum(stopped))
        visit(t+1, s, f, hits)
    assert sum(increments) == 0
    assert sum(j*j for j in increments) == 32*sum(
        stopped[i]**2 for i in panel if count[i] < 2)


if __name__ == "__main__":
    cross = tv_sum = over_sum = mass = F(0)
    changed = nodes = 0
    visit(0, [1]*9, [1]*9, [0]*9)
    assert mass == 1 and 0 < tv_sum <= over_sum <= cross and changed > 0
    print("paths, internal histories, changed panels", 32**3, nodes, changed)
    print("marginal TV, joint TV, crossing probability", tv_sum, over_sum, cross)
