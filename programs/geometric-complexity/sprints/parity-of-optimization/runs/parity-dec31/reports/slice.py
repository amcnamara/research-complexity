"""Check fixed face and fold certificates from the slice argument."""
from fractions import Fraction
from itertools import product
from math import lcm


def faces(t, m, b):
    # One common nonmixed perturbation, kept integral with a large scale.
    d = (t+m)*(t+m+1)//2
    scale = 100*(t+m+1)**4*lcm(*range(1, m+1))
    H = 4*m*m+4
    words = list(product(range(1 << t), range(1 << m)))
    Y = [[i for i in range(t) if y >> i & 1] for y in range(1 << t)]
    Z = [[j for j in range(m) if z >> j & 1] for z in range(1 << m)]
    fixed = {}
    for y, z in words:
        u = len(Y[y])
        base = H*(1-(u-1)**2)+len(Z[z])**2-len([i for i in Y[y] if i])
        support = Y[y] + [t+j for j in Z[z]]
        # Linear and within-bank terms only.
        skew = sum((3*i+1) % 7-3 for i in support)
        skew += sum((i+2*j) % 5-2 for i in support for j in support
                    if i < j and (i < t) == (j < t))
        assert abs(skew) <= 3*d
        fixed[y, z] = scale*base, skew
    root = (1, 0)
    spans = set()
    for tail in product(range(b), repeat=t*(m-b)):
        C = []
        target = {root}
        for i in range(t):
            assignment = list(range(b))+list(tail[i*(m-b):(i+1)*(m-b)])
            prev = root
            count = z = 0
            prices = [0]*m
            for j in range(b):
                block = [u for u, a in enumerate(assignment) if a == j]
                after = count+len(block)
                cost = -(count+after)*scale
                if i != 0 and j == 0:
                    cost += scale//len(block)
                for u in block:
                    prices[u] = cost
                    z |= 1 << u
                now = (1 << i, z)
                prices[j] += fixed[prev][1]-fixed[now][1]
                target.add(now)
                prev, count = now, after
            C.append(prices)
        assert len(target) == 1+t*b
        for y, z in words:
            val = sum(fixed[y, z])+sum(C[i][j] for i in Y[y] for j in Z[z])
            assert val <= sum(fixed[root])
            assert (val == sum(fixed[root])) == ((y, z) in target)
        # Prefix differences are a basis, with an invertible change of rows.
        basis = [z << (m*Y[y][0]) for y, z in sorted(target-{root})]
        rows = basis[:1]+[a ^ b0 for a, b0 in zip(basis, basis[1:])]
        columns = [tuple(r >> j & 1 for r in rows) for j in range(t*m)]
        anchors = [columns[i*m+j] for i in range(t) for j in range(b)]
        assert len(set(anchors)) == t*b
        decoded = tuple(anchors.index(columns[i*m+j])-i*b
                        for i in range(t) for j in range(b, m))
        assert decoded == tail
        spans.add(decoded)
    assert len(spans) == b**(t*(m-b))
    print((t, m, b), len(spans), "faces,", len(spans)*len(words), "score checks")


def folds(k):
    # Triples give the value and two slope coordinates, variable and threshold.
    def plus(a, b):
        return tuple(x+y for x, y in zip(a, b))

    H = 1 << (k+4)
    h = (-H, 0, 1)
    records = set()
    for j in range(1 << (k-1)):
        f = Fraction(H, 4)+Fraction(H*(2*j+1), 1 << (k+2))
        assert H//4 < f < H//2 and f.denominator == 1
        L, R = (0, 0, 0), (-int(f), 1, 0)
        bits = []
        for _ in range(k):
            u, v = plus(L, L), plus(R, R)
            a, b = plus(v, v), plus(plus(u, u), h)
            assert a[0] != b[0]
            L, R = plus(u, v), max(a, b)
            f = min(2*f, H-2*f)
            assert L[0]-R[0] == f
            assert R[1] % 2 == 0 and R[2] % 2 == (a[0] < b[0])
            bits.append(R[2] % 2)
        records.add(tuple(bits))
    assert len(records) == 1 << (k-1)
    return len(records)


def grouped(k=3, c=2):
    # Every row uses c variables and kc threshold fields, repeated across k rows.
    H = 1 << (k+4)
    rows = set()
    for config in product(range(1 << (k-1)), repeat=c):
        residue, value = 0, 0
        for j, z in enumerate(config):
            L, R = 0, -(H//4+(2*z+1)*H//(1 << (k+2)))
            for q in range(k):
                a, b = 4*R, 4*L-H
                assert a != b
                L, R = 2*(L+R), max(a, b)
                value += R
                if a < b:
                    residue ^= 1 << (j*k+q)
        assert value <= -H
        rows.add(residue)
    assert len(rows) == 1 << (c*(k-1))
    seen = set()
    for config in product(rows, repeat=k):
        span = {0}
        for j, r in enumerate(config):
            v = (r << k) | (1 << j)
            span |= {u ^ v for u in span}
        assert len(span) == 1 << k
        for j, r in enumerate(config):
            assert {v >> k for v in span if v % (1 << k) == 1 << j} == {r}
        seen.add(frozenset(span))
    assert len(seen) == 1 << (c*k*(k-1))
    print("distinct spans on", k, "fixed ties", len(seen))


if __name__ == "__main__":
    faces(2, 5, 2)
    faces(3, 5, 3)
    print("strict fold records by depth", [folds(k) for k in range(1, 13)])
    grouped()
