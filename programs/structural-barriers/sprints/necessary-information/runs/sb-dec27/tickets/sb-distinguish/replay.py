"""Exact two-column checks for the grouped witness. Use python3 -B."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def subsets(n, size=None):
    sizes = range(n+1) if size is None else [size]
    return [frozenset(v) for k in sizes for v in combinations(range(n), k)]


def collision(d):
    # All bucket choices on the d distinct marks and one different query.
    marks = list(product(range(8), repeat=d))
    failures = 0
    for v in marks:
        mask = 0
        for x in v:
            mask |= 1 << x
        assert all((mask >> x) & 1 for x in v)
        failures += sum((mask >> x) & 1 for x in range(8))
    return F(failures, 8**(d+1))


def protocols():
    # K=2, n=4, s=t=2. Every ordered pair of marks is counted. Given
    # selections and a query, only membership and distinct count matter.
    sets = subsets(4)
    selections = list(product(subsets(4, 2), repeat=2))
    positions = list(product(range(2), range(4)))
    max_mass = max(F(len(R)*sum(all(i in S[j] for j, i in R) for S in selections),
                     len(selections)*4)
                   for k in range(9) for R in combinations(positions, k))
    assert max_mass == F(1, 8)
    fp = {d: collision(d) for d in [1, 2]}
    assert fp == {1: F(1, 8), 2: F(15, 64)}
    # Represent the 16 binary tables in parallel as bits in an integer.
    tables = list(product([0, 1], repeat=4))
    entry = [sum(V[i] << u for u, V in enumerate(tables)) for i in range(4)]
    renamed = []
    for i in range(4):
        def swap(V):
            a = list(V)
            a[0], a[i] = a[i], a[0]
            return tuple(a)
        assert all(swap(swap(V)) == V for V in tables)
        renamed.append(sum(swap(V)[0] << u for u, V in enumerate(tables)))
    assert renamed == entry
    worst = [F(0)]*4
    legal = total = 0
    for S in selections:
        allowed = {G for G in product(sets, repeat=2)
                   if all(len(S[j] & G[j]) == 1 for j in range(2))}
        a = len(allowed)
        assert a == 64
        for G in product(sets, repeat=2):
            ok = int(G in allowed)
            # Repeated and distinct ordered marks with/without a hit.
            b = a-ok
            counts = {(True, 1): ok, (True, 2): 2*ok*(a-1),
                      (False, 1): b, (False, 2): b*(b-1)}
            assert sum(counts.values()) == a*a
            for j in range(2):
                common = S[j] & G[j]
                row = next(iter(common)) if len(common) == 1 else 0
                guarded = entry[row] if len(common) == 1 else 0
                for (marked, d), count in counts.items():
                    if not count:
                        continue
                    exact = entry[row] if marked else 0
                    for jp, i in positions:
                        total += 16*count
                        if jp != j or i not in common:
                            # Neither table permutation changes legality.
                            continue
                        legal += 16*count
                        answer = entry[i] if marked else 0
                        assert answer == exact
                        assert answer == marked * renamed[i] == marked * renamed[row]
                        if marked:
                            assert answer == guarded == entry[i]
                        else:
                            for k, hit in enumerate((entry[i], exact, guarded, entry[0])):
                                if hit:
                                    worst[k] = max(worst[k], fp[d])
    assert legal*8 == total == len(selections)*64**2*256*2*16*8
    assert worst == [fp[2], 0, fp[2], fp[2]]
    print("protocols", total, legal, max_mass, *(str(e) for e in worst))


def dependence():
    # Both columns use both observed components. Choose the better of
    # two complementary rules after seeing all the original target pairs.
    observed = fresh = trials = 0
    for S in product(subsets(4, 2), repeat=2):
        choices = [[(i, frozenset([i, z])) for i in sorted(s) for z in range(4)
                    if z not in s] for s in S]
        scores = []
        for pair in product(*choices):
            i, G = zip(*pair)
            scores.append(tuple(sum(i[j] == sorted(G[j])[(sum(G[1-j])+u) % 2]
                                    for j in range(2)) for u in range(2)))
        totals = [sum(v[u] for v in scores) for u in range(2)]
        for v, w in product(scores, repeat=2):
            u = int(v[1]+w[1] > v[0]+w[0])
            observed += v[u]+w[u]
            fresh += 2*totals[u]
            trials += 4
    original = F(observed, trials)
    resampled = F(fresh, trials*len(scores))
    assert original > resampled
    print("original and fresh column hits", original, resampled)


def simultaneous():
    # n=8, s=2, ell=2, |J|=2, threshold=1/4. The two selected sets
    # are correlated after conditioning. The weight is left unnormalized.
    pairs = subsets(8, 2)
    larger = subsets(8, 3)
    avoid = {Z: [S for S in pairs if not Z & S] for Z in pairs + larger}

    def weight(A, B):
        return 1 + 60*(A == B) + 32*(0 in A and 1 in B)

    def W(U, V):
        return sum(weight(A, B) for A in avoid[U] for B in avoid[V])

    total = sum(weight(A, B) for A, B in product(pairs, repeat=2))
    charge, direct, fibers, kind = Counter(), Counter(), Counter(), Counter()
    mass = 0
    for U, V in product(pairs, repeat=2):
        w = W(U, V)
        joint = Counter()
        left, right = Counter(), Counter()
        for A, B in product(avoid[U], avoid[V]):
            a = weight(A, B)
            for i in A:
                left[i] += a
                for j in B:
                    joint[i, j] += a
            for j in B:
                right[j] += a
        assert sum(joint.values()) == 4*w
        for (i, j), value in joint.items():
            # First column has no earlier targets. In the second
            # column the conditional denominator is left[i].
            mass += value
            marginal = 4*right[j] > w
            successive = 4*value > left[i]
            kind[marginal, successive] += 1
            heavy = (4*left[i] > w, marginal or successive)
            d = sum(heavy)
            G = (U | {i}, V | {j})
            Y = (U if heavy[0] else G[0], V if heavy[1] else G[1])
            assert 4**(2-d)*value <= w <= 2*W(*Y)
            # One listed symbol per column, chosen using the other set.
            guess = tuple(sorted(G[k])[sum(G[1-k]) % 3] for k in range(2))
            if guess != (i, j):
                continue
            fibers[heavy, Y] += 1
            direct[heavy] += value
            charge[heavy] += F(2*W(*Y), 4**(2-d))
    assert mass == total * (comb(6, 2)*2)**2
    assert len(kind) == 4 and len(direct) == 4
    for (heavy, _), count in fibers.items():
        assert count <= 8**sum(heavy)
    for heavy in product((False, True), repeat=2):
        d = sum(heavy)
        space = [pairs if x else larger for x in heavy]
        normalization = sum(W(*Y) for Y in product(*space))
        assert normalization == total * comb(6, 2)**d * comb(6, 3)**(2-d)
        assert direct[heavy] <= charge[heavy] <= F(2*8**d*normalization, 4**(2-d))
    print("posterior pairs, hits, fibers", sum(kind.values()), sum(fibers.values()),
          len(fibers))
    print("second target (marginal heavy, successive heavy)", sorted(kind.items()))
    print("weighted simultaneous hit probability", F(sum(direct.values()), mass))


def omissions():
    # Two singleton selections in {0,1} and a fixed background {2}
    # in each column. Enlarge at target vector (1,1). Order of weights
    # is (00,01,10,11). The threshold is 1/4 and all weights total 16.
    for w, drop in [((12, 0, 0, 4), "successive"), ((1, 11, 3, 1), "marginal")]:
        none, right, left, both = w
        assert sum(w) == 16 and left + both == 4
        if drop == "successive":
            # Both marginals pass. The joint probability exceeds tau^2.
            assert right + both == 4 and F(both, 16) > F(1, 4)**2
        else:
            # Both successive probabilities pass. Enlargement retains
            # strictly less than half the mass.
            assert F(both, left+both) == F(1, 4) and F(none, 16) < F(1, 2)
    print("omitted posterior tests", "both counterexamples passed")


def arithmetic():
    # Symbolic upper bounds at the weakest allowed endpoints of the
    # estimates. No construction of the asymptotically large alphabets.
    eps = F(1, 2**256)
    m0 = 2**264
    assert eps*m0 == 256
    # (9) exponent / (rs), and tilt exponent / r.
    assert 2 - F(3, 16)*eps*m0 <= -14
    assert 2 - F(256, 16) == -14
    # (11) exponent / (r log K), including exceptional slots.
    light = 3*F(1, 16) - F(15, 16)/4
    assert light == -F(3, 64) and 2+light*m0 <= -14
    assert 3*2**6 <= 2**(14-4)
    # Weaken K to at least 512 and t to at least 4 after the fresh bound.
    assert F(1, 2**264) + F(1, 512) - F(1, 128) <= -F(1, 256)
    upper = F(1, 8) + F(1, 2**64) + F(1, 2**8)
    assert upper < F(1, 5)
    print("relaxed bound in (6)", upper)


if __name__ == "__main__":
    protocols()
    dependence()
    simultaneous()
    omissions()
    arithmetic()
