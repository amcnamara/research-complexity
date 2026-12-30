"""Exact finite checks of the two costs and of adjoints at persistent ties."""
from fractions import Fraction as F
from itertools import product


def paths(h, k, l, t):
    # Parents in the supplied DAG, excluding raw wires and affine gates.
    parents = {}
    for i in range(h):
        parents["P", i] = [] if i == 0 else [("P", i-1)]
    for i in range(k):
        parents["W", i] = [("P", h-1)]
    for i in range(l):
        parents["R", i] = [("R", i-1)] if i else [("W", j) for j in range(k)]
    for i in range(t):
        parents["V", i] = [("R", l-1)]
    # Positive region of the control. Every displayed inter-gate
    # coefficient into the tails is one. Include all maximal paths.
    chains = {}
    for v, incoming in parents.items():
        chains[v] = [c | {v} for p in incoming for c in chains[p]] or [{v}]
    terminal = [chains["V", i] for i in range(t)]
    for family in terminal:
        assert len(family) == k
        assert all(len(path) == h+l+2 and ("R", l-1) in path for path in family)
        for j in range(k):
            assert sum(("W", j) in path for path in family) == 1
    full = set().union(*(p for family in terminal for p in family))
    assert full == set(parents)
    intersections = set.intersection(*(p for family in terminal for p in family))
    assert len(intersections) == h+l
    if t <= 4:
        best = max(len(set.union(*choice)) for choice in product(*terminal))
    else:
        # All paths have the same prefix and suffix, one chosen W and one V.
        best = len(set.union(*(family[i % k] for i, family in enumerate(terminal))))
    assert best == h+l+t+min(t, k)
    return len(full), best


def tails():
    # Price tests include ties, so L and V have the same legal masks.
    count = 0
    for R, z, b in product(range(-3, 4), repeat=3):
        T = R+z
        V, L = max(T, 0), max(R, -z)
        assert L+z-V == 0
        assert max(-V, 2*T, b+V) == max(0, 2*T, b, b+T) == max(2*V, b+V)
        assert (T > 0, T == 0) == (R > -z, R == -z)
        count += 1
    return count


def guard():
    # The original supplied piece is the tractable three-gate tail.
    # r_i = positive part of raw_i + sum_j A[i][j] r_j.
    # V=T_+, a=2T+(b+V-2T)_+, F=-V+(a+V)_+.
    A = [[], [1], [1, 1]]
    output = [-1, 0, 1]
    K = 16
    at_zero = count = 0
    for T, b in product(range(-4, 5), repeat=2):
        r, z, mask = [], [], []
        for raw, row in zip((T, b-2*T, 2*T), A):
            val = raw + sum(a*x for a, x in zip(row, r))
            z.append(val)
            r.append(max(val, 0))
            mask.append(int(val > 0))
            at_zero += val == 0
        assert r[2]-r[0] == max(0, 2*T, b, b+T)
        before, after = output.copy(), output.copy()
        for i in reversed(range(3)):
            s = mask[i]
            u, v = max(-r[i], 0), max(z[i]-r[i], 0)
            m = max(-u, F(z[i], 2)-v)
            assert (u, v, m) == (0, 0, F(r[i], 2))
            assert (1-s)*(-r[i]) == s*(z[i]-r[i]) == 0
            assert (1-s)*(-u) + s*(F(z[i], 2)-v) == m
            # Exercise the backward equations through all guards at once.
            du, dv = -K*(1-s), -K*s
            after[i] += -F(K, 2) - (1-s)*du - s*dv
            dz = F(K*s, 2) + s*dv + s*after[i]
            assert dz == s*before[i]
            assert after[i] == before[i]+F(K, 2) > 0
            for j, a in enumerate(A[i]):
                before[j] += a*s*before[i]
                after[j] += a*dz
        # Responses of all negative residuals to post-maximum injections.
        for j in range(3):
            dr = []
            for i, row in enumerate(A):
                dz = sum(a*x for a, x in zip(row, dr))
                dr.append(mask[i]*dz + int(i == j))
                assert mask[i]*dz-dr[i] == -int(i == j)
        count += 1
    return count, at_zero


if __name__ == "__main__":
    for args in [(3, 6, 2, 2), (4, 8, 5, 4), (17, 503, 18, 13)]:
        print(args, "full union, one path each:", paths(*args))
    print("tail identities:", tails())
    print("guard price pairs, tied gaps:", guard())
