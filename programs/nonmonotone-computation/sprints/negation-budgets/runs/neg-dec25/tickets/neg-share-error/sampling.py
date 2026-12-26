"""Exact arithmetic replays for (3), (4), (5), (6) and mean error."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, perm, prod


def spectrum(M, t, s, D, a):
    """Landing and common-winner counts, including the left shift by a."""
    k = s - t - a
    assert 0 <= D <= M - t and 0 <= k <= M - t
    factor = F(perm(s-a, t), perm(M, t) * comb(M-t, k))
    raw = {
        a + i: factor * comb(D, i) * comb(M-t-D, k-i)
        for i in range(max(0, k-(M-t-D)), min(D, k) + 1)
    }
    assert sum(raw.values()) == F(perm(s-a, t), perm(M, t))
    return raw


def ratio(M, s, D, w, a):
    return prod(F((M-s+1+j) * (w-j), (s-j) * (D-w+1+j))
                for j in range(a))


def ratios():
    seen = one_sided = 0
    for M in range(5, 21):
        for t in range(1, 4):
            for s in range(t+1, M):
                for D in range(1, M-t+1):
                    base = spectrum(M, t, s, D, 0)
                    for a in range(1, min(3, s-t)+1):
                        moved = spectrum(M, t, s, D, a)
                        assert set(base).intersection(moved) == {
                            w for w in base.keys() | moved.keys() if a <= w <= D}
                        for w in base.keys() & moved.keys():
                            assert moved[w] == base[w] * ratio(M, s, D, w, a)
                            seen += 1
                        one_sided += len(base.keys() ^ moved.keys())
    assert seen == 43236 and one_sided > 0
    print("Ratio checks", seen, "one-sided atoms", one_sided)


def signed(nodes):
    law = {a: prod(F(b, b-a) for b in nodes if a != b) for a in nodes}
    assert sum(law.values()) == 1
    for j in range(1, len(nodes)):
        assert sum(c * a**j for a, c in law.items()) == 0
    assert sum(map(abs, law.values())) < 2
    return law


def distance(M, t, s, D, law):
    mass = spectrum(M, t, s, D, 0)
    for a, c in law.items():
        for w, v in spectrum(M, t, s, D, a).items():
            mass[w] = mass.get(w, 0) - c * v
    return sum(map(abs, mass.values()))


def interpolation():
    # Fixed small displacements, illustrative only. The asymptotic
    # hypotheses of (5) may require much larger M.
    law = signed([1, 16, 32, 48])
    print("Interpolation variation", sum(map(abs, law.values())))
    previous = None
    for M in [384, 768, 1536, 3072, 6144]:
        t, s, D = 3, M//3, M//8
        raw = distance(M, t, s, D, {1: 1})
        interp = distance(M, t, s, D, law)
        print(M, "unit shift %.6g signed %.6g" % (raw, interp))
        assert previous is None or interp < previous
        previous = interp
        # If every unmarked vertex beats the marks, the fixed endpoint
        # leaves w=s-t, and interpolation corrects the landing probability.
        assert distance(M, t, s, M-t, law) == 0
        # Keeping sample LENGTH fixed instead moves w with the block.
        # One exterior position is available for each prefix vertex.
        mass = spectrum(M, t, s, M-t, 0)
        for a, c in law.items():
            for w, v in spectrum(M, t, s+a, M-t, a).items():
                assert w == s-t+a
                mass[w] = mass.get(w, 0) - c * v
        assert sum(map(abs, mass.values())) == (
            (1 + sum(map(abs, law.values()))) * F(perm(s, t), perm(M, t)))


def other_controls():
    for m in range(4, 129, 4):
        sink = sum((-1)**j * comb(m, j+1) for j in range(m//2))
        assert sink == 1-comb(m-1, m//2)
        assert abs(sink) + abs(1-sink) == comb(m, m//2)-1
        if m == 64:
            print("Specified sink at 64", F(sink, m))
    # Mean squared error. Directly count over orientations through six.
    for n in range(3, 7):
        edges = {e: i for i, e in enumerate(combinations(range(n), 2))}
        ts = [(edges[a, b], edges[b, c], edges[a, c])
              for a, b, c in combinations(range(n), 3)]
        D = len(ts)
        total = 1 << len(edges)
        err = mse = 0
        for x in range(total):
            z = sum((x >> i & 1) == (x >> j & 1) != (x >> k & 1)
                    for i, j, k in ts)
            err += D - 4*z
            mse += (D-4*z)**2
        assert err == 0 and mse == 3*D*total
        print("Mean square", n, F(mse, D*D*total))


if __name__ == "__main__":
    ratios()
    interpolation()
    other_controls()
