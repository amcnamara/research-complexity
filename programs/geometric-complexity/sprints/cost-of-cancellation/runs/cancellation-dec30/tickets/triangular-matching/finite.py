"""Integer arithmetic for the finite-price argument on a small matching graph.

This tests the local estimates. The asymptotic rectangle lemma does not
apply to eight labels. The experiment uses t=3 and two stages there.
"""

from itertools import combinations
from random import Random

from exposure import choices
from penalty import matchings

V = tuple(range(8))
E = tuple(combinations(V, 2))
D = len(E)
COLUMNS = list(matchings(V))
BIAS = {m: i % 3 - 1 for i, m in enumerate(COLUMNS)}
# Maximum of the 105 biased matching scores, plus two equal physical hinges.
B = len(COLUMNS)-1+2
INV_TAU = 1024 * B * (2*B*len(V)).bit_length()
A = 256 * (D+1) * INV_TAU
R = 4 * D * A * 2**3
SCALES = [R*A**i for i in (5, 4, 3, 2, 1)]


def price(first, second, noise):
    u, fixed, _ = first
    v, more, _ = second
    target = fixed | more
    digits = (u, fixed, v, more, target)
    w = {e: noise[e]+sum(a*(e in d) for a, d in zip(SCALES, digits, strict=True))
         for e in E}
    values = {m: sum(w[e] for e in m) + BIAS[m] for m in COLUMNS}
    assert all(values[m] + 2 < values[target] for m in COLUMNS if m != target)
    assert max(abs(x) for x in w.values()) <= 2*R*A**5
    return target, w, values[target]


def main():
    rng = Random(1001)
    firsts = list(choices(V))
    e, h = (0, 1), (2, 3)
    tied = [(j, k) for j in firsts for k in choices(j[-1])
            if all((e in d) == (h in d) for d in (j[0], j[1], k[0], k[1]))]
    hits = ties = gaps = 0
    for test in range(400):
        f, f2 = rng.choice(tied)
        g = rng.choice(firsts) if test % 2 else f
        g2 = rng.choice(list(choices(g[-1])))
        zero = {e: 0 for e in E}
        m, w, fw = price(f, f2, zero)
        n, u, fu = price(g, g2, {e: rng.randint(-R, R) for e in E})
        row, scale = (g[0], SCALES[0]) if test % 2 else (g2[0], SCALES[2])
        distance = max(abs(u[e]-w[e]) for e in E)
        assert distance <= 2*scale
        slack = 1 - len(m & row)
        raw = fu - fw - sum(u[e]-w[e] for e in m)
        assert raw >= 0
        assert abs(raw-scale*slack)*INV_TAU <= scale
        gaps += slack > 0
        assert n in COLUMNS
        # Add -(w[e]-w[h])_+ and +(w[e]-w[h])_+ on equal inputs.
        # On a tie every binary resolution is formally compatible.
        assert w[e] == w[h]
        for s1, s2 in ((0, 1), (1, 0), (0, 0), (1, 1)):
            du = u[e]-u[h]
            neg = max(0, du)-s1*du
            pos = max(0, du)-s2*du
            apparent = raw - (s2-s1)*du
            assert apparent == raw + pos - neg
            if neg * 2*B*A > distance:
                hits += 1
            if s1 != s2:
                ties += 1
                # A false slope at the source always has a same-box
                # neighbor detecting a large opposing contribution.
                direction = s2 - s1
                near = dict(zero)
                near[e] = A*direction
                _, q, fq = price(f, f2, near)
                change = q[e]-q[h]
                assert (max(0, change)-s1*change) * 2*B*A > A
                assert fq-fw == A*direction*(e in m)
    assert hits > 0 and gaps > 0
    print(f"400 row-column probes, {gaps} positive target slacks, "
          f"{ties} false slopes detected, {hits} large cross-price contributions")


if __name__ == "__main__":
    main()
