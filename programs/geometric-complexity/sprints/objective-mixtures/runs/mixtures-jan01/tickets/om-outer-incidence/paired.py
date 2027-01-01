"""Exact contact fixtures for paired.md and toggles.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations

counts = Counter()


def subsets(S):
    for i in range(len(S)+1):
        for t in combinations(S, i):
            yield frozenset(t)


def fixture(r):
    k = 3*r
    A = set(range(r))
    b = {i: r+2*(i-1) for i in range(1, r+1)}
    c = {i: j+1 for i, j in b.items()}
    data = set(range(1, r))
    allbits = tuple(subsets(sorted(data)))
    pairs = tuple(combinations(range(k), 2))
    star = (0, b[r])
    mu_diff = F(2*r*(k-r), k*(k-1))
    C = 100*len(pairs)+F(r, 3)
    # Tilt by the star unit. Only its own normalized reading decreases.
    def rate(pair):
        return (F(len(set(star) & set(pair)), r-1) - 2*(pair == star)) / mu_diff
    assert rate(star) < 0 and all(rate(e) >= 0 for e in pairs if e != star)

    def f(mask):
        return int({0, 1} <= mask) - int({0, c[1]} <= mask)
    assert f(A) == 1 and f(set(star)) == 0

    y, s, x, masks = {}, {}, {}, {}
    for B in allbits:
        mask = {c[r]} | {b[i] if i in B else i for i in data}
        masks[B] = mask
        assert f(mask) == 0 and len(mask) == r and not mask & set(star)
        dual, primal = {}, {}

        def generator(branch, name, value, choice):
            for u in (1, -1):
                t = (branch, name, u)
                dual[t] = max(u*value, 0)
                primal[t] = int(branch == 'Q') - u*choice

        for branch in ('P', 'Q'):
            dual[branch, 'weight'] = 0
            primal[branch, 'weight'] = int(branch == 'Q')
            for i, j in pairs:
                e = i, j
                primal[branch, 'lambda', e] = C*int(e == star and branch == 'Q')
                dual[branch, 'lambda', e] = int((i in mask) != (j in mask)) / mu_diff
                if branch == 'P':
                    v = int(i in mask and j in mask)
                    generator(branch, ('pair', e), v, 0)
                    generator(branch, ('complement', e), 1-v, 0)
        for i in range(k):
            v = int(i in mask)
            generator('P', ('single', i), 2*v, 0)
            generator('P', ('absence', i), 2*(1-v), 0)
            generator('Q', ('single', i), 2*v-1, 2*v-1)
        assert all(v >= 0 for v in primal.values())
        assert all(primal[t]*a == 0 for t, a in dual.items())
        assert C == 100*len(pairs) - F(sum(2*(i in mask)-1 for i in range(k)), 3)
        y[B], s[B] = dual, primal
        # Omit the repeated indicator lift box and simplex slacks,
        # since they are already among the Q branch outer slacks.
        slacks = tuple(primal.values())
        binary = tuple(int(v > 0) for v in slacks)
        lo = tuple(v-u for v, u in zip(slacks, binary))
        hi = tuple(C*u-v for v, u in zip(slacks, binary))
        x[B] = slacks + lo + hi + (1,)
        assert min(x[B]) == 0
        counts['preimage_coordinates'] += len(x[B])
        counts['certificate_coordinates'] += len(dual)

    for B in allbits:
        changes = [B ^ {i} for i in sorted(data)]
        # Count dependence on observed bits at each vertex and coordinate,
        # which also checks unchanged values on every retained-toggle list.
        for a in zip(tuple(y[B].values()), *(tuple(y[R].values()) for R in changes)):
            assert sum(x != a[0] for x in a[1:]) <= 2
        for a in zip(x[B], *(x[R] for R in changes)):
            assert sum(x != a[0] for x in a[1:]) <= 1
        for R in allbits:
            # Only box inequalities on Q can contribute at these chosen points.
            actual = sum(y[B]['Q', ('single', i), u] * s[R]['Q', ('single', i), u]
                         for i in range(k) for u in (1, -1))
            assert y[B]['Q', 'lambda', star] == 0
            assert actual == 2*len(masks[B] ^ masks[R])
            counts['ordered_slacks'] += 1
        for V in subsets(sorted(data-B)):
            if len(V) < 4:
                continue
            W = {0, b[r]} | {b[i] if i in V else c[i] for i in data}
            assert len(A & W) == 1 and not masks[B] & W
            toggles = {i: B | {i} for i in V}
            for i, R in toggles.items():
                assert len(masks[R] & W) == 1
                for T in (B, *toggles.values()):
                    assert y[T]['P', ('single', b[i]), 1] == 2*(T == R)
                    assert s[T]['Q', ('single', b[i]), -1] == 2*(T == R)
                    counts['independence_pivots'] += 1
            for J in subsets(sorted(V)):
                if len(J) >= 4:
                    # For each coordinate count which single toggles preserve its value.
                    # Each pair of the resulting sets must have a common toggle.
                    def types(vals):
                        return {sum(1 << i for i, z in enumerate(v[1:]) if z == v[0])
                                for v in zip(vals(B), *(vals(toggles[j]) for j in J))
                                if v[0] > 0}

                    Y = types(lambda T: y[T].values())
                    X = types(lambda T: x[T])
                    assert all(a & b for a in Y for b in X)
                    counts['supported_cells'] += 1
                if len(J) == 3:
                    i, j, l = sorted(J)
                    def active(R):
                        return y[R]['P', ('pair', (i, j)), 1] * s[R]['Q', ('single', b[l]), 1]
                    assert active(B) > 0
                    for R in allbits:
                        if len(R & V) == 1 and not (R & (V-J)):
                            assert active(R) == 0
                            counts['failure_entries'] += 1
                    counts['failed_cells'] += 1


for size in (5, 6, 7):
    fixture(size)
print(dict(counts))
