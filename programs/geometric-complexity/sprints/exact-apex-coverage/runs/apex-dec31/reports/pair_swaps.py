"""Exact finite checks of the two arrays, signs and marked exchanges in pair-swaps.md."""
from itertools import combinations
from random import Random

n, k, r = 8, 9, 2
c = 2*r-1
pairs = list(zip(range(0, n, 2), range(1, n, 2)))
keys = [(i,) for i in range(k)] + list(combinations(range(k), 2))


def switched(y, selected):
    perm = list(range(k))
    for h in selected:
        i, j = pairs[h]
        perm[i], perm[j] = perm[j], perm[i]
    return {ij: y[tuple(sorted(perm[i] for i in ij))] for ij in keys}


def arrays(a, y):
    signs = []

    def positive(x, tag=None):
        signs.append((tag, (x > 0) - (x < 0)))
        return max(x, 0)

    def cap(x, b, tag):
        # min(x,b) = -max(-x,-b). Record the comparison on its negated inputs.
        signs.append((tag, (x < b) - (x > b)))
        return min(x, b)

    A = positive(a)
    widths = []
    loss = 0
    for h, (i, j) in enumerate(pairs):
        z = r*r*(y[j,]-y[i,])
        widths.append(16*cap(positive(4*z-2*A, h), A, h))
        loss += positive(cap(4*z-A, 4*A-4*z, h), h)
        for l in (i, j):
            positive(2*r*r*y[l,]-c*A, h)
    loss += sum(positive(v-2*A) + positive(-v-2*A) for v in y.values())
    Q = positive(A-loss)

    def transform(second):
        out = y.copy()
        for h, (i, j) in enumerate(pairs):
            M = cap(widths[h], 32*Q, h) if second else widths[h]
            offset = cap(8*A, M, h)

            def step(d):
                return cap(positive(d+8*A, h), M, h)-offset

            for l in [None] + [l for l in range(k) if l not in (i, j)]:
                u = (i,) if l is None else tuple(sorted((i, l)))
                v = (j,) if l is None else tuple(sorted((j, l)))
                diff = out[v]-out[u]
                out[u], out[v] = out[u]+step(diff), out[v]+step(-diff)
        return out

    first, second = transform(False), transform(True)
    if Q == 0:
        assert second == y
    else:
        assert all(m in (0, 16*A) for m in widths)
        assert first == switched(y, [h for h, m in enumerate(widths) if m])
    return first, second, signs, Q


def canonical(B):
    return {ij: ((-1 if ij[0] >= n else c*int(ij[0] in B)) if len(ij) == 1
                 else -2*int(B.issuperset(ij))) for ij in keys}


def main():
    rng = Random(2354)
    positive_guard = 0
    for sample in range(4096):
        a = (64, 0, -8, 64)[sample % 4]
        bound = (64, 16, 16, 256)[sample % 4]
        y = {ij: rng.randint(-bound, bound) for ij in keys}
        if sample % 8 == 0:
            # Force a fractional first width with a zero guard.
            y[0,], y[1,] = 0, 10
        positive_guard += arrays(a, y)[3] > 0
    assert 0 < positive_guard < 4096
    print("arbitrary integer prices", 4096, "positive guard", positive_guard)
    center = {ij: int(ij == (0,)) for ij in keys}
    u, v, signs, Q = arrays(1, center)
    assert center == u == v and Q == 1 and all(sign for _, sign in signs)
    for ij in keys:
        for delta in (-1, 1):
            nearby = {key: 10000*value + delta*(key == ij) for key, value in center.items()}
            p, q, sn, _ = arrays(10000, nearby)
            assert p == q == nearby and sn == signs
    print("single-bit center and signed coordinate perturbations", 1+2*len(keys))

    rows = [frozenset(b) for b in combinations(range(n), 2*r)]
    by_tag, exact, perturb = {}, {}, {}
    for B in rows:
        y = canonical(B)
        swaps = [h for h, (i, j) in enumerate(pairs) if i not in B and j in B]
        u, v, signs, Q = arrays(r*r, y)
        assert u == v == switched(y, swaps) and Q == r*r
        for m, (tag, sign) in enumerate(signs):
            key = m, None if tag is None else B.intersection(pairs[tag])
            assert sign and by_tag.setdefault(key, sign) == sign
        exact[B] = u, signs
        yn = {ij: 10000*y[ij]+m+1 for m, ij in enumerate(keys)}
        p, q, sn, _ = arrays(10000*r*r+1, yn)
        assert sn == signs and p == q == switched(yn, swaps)
        perturb[B] = yn, p
    print("balanced rows", len(rows), "strict auxiliary comparisons per row", len(signs))

    sep = tested = transported = 0
    for B in rows:
        for X in rows:
            if len(B & X) != r-1:
                continue
            sep += 1
            useful = [h for h, pair in enumerate(pairs)
                      if B.difference(X).intersection(pair) and X.difference(B).intersection(pair)]
            u, signs = exact[B]
            yn, p = perturb[B]
            for m in range(len(useful)):
                for protected in combinations(range(len(pairs)), m):
                    free = set(useful).difference(protected)
                    assert free
                    tested += 1
                    for h in free:
                        B1 = B.symmetric_difference(pairs[h])
                        assert len(B1 & X) == r
                        u1, signs1 = exact[B1]
                        assert u1 == u
                        assert all(t == h or s == s1 for (t, s), (_, s1) in zip(signs, signs1))
                        p1, q1, sn1, _ = arrays(10000*r*r+1, switched(yn, [h]))
                        assert sn1 == signs1 and p == p1 == q1
                        transported += 1
    print("separated pairs", sep, "protected sets", tested, "transports", transported)


if __name__ == "__main__":
    main()
