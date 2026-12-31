"""Exact one-stage terms, true cumulative losses and two selections. No optimizer."""

from fractions import Fraction as F
from itertools import product
from math import ceil, log2

HALF = F(1, 2)


def value(label, m, z, y):
    j = min(label, m-1)
    t = z*(z+1)//2 - z*((y >> j) & 1)
    return t if label < m else z*z + 2*t


def data(d, m, A, V, X, u, y, label):
    """Return nonzero entries of one dual row and one column in common coordinates."""
    M = 32*(d+1)
    k = (X & V).bit_count()
    close = label == m
    j = min(m-1, label)
    a, g = (2, 2) if close else (HALF, 1)
    column = {("loss", p): value(p, m, k-u, y) for p in range(m+1)}
    row = {("loss", label): 1}
    for i in range(d):
        x = (X >> i) & 1
        for sign in (-1, 1):
            tag = i, sign
            if ((V >> i) & 1) == (sign == -1):
                for p, (aa, cc, gg) in enumerate(((HALF, HALF, 1), (2, 1, 2))):
                    noise = (2-sign)*M if p else M//2
                    column[tag, "base", p] = noise + sign*x*(aa*k-2*aa*u+cc)-aa*d-gg
                for l in range(d):
                    column[tag, "one", l] = 1 + sign*x*((X >> l) & 1)
                    column[tag, "zero", l] = 1
                for l in range(m):
                    column[tag, "payload", l] = 1 - sign*x*((y >> l) & 1)
            if ((A >> i) & 1) == (sign == 1):
                row[tag, "base", int(close)] = 1
                for l in range(d):
                    row[tag, "one" if (A >> l) & 1 else "zero", l] = a
                row[tag, "payload", j] = g
    assert min(column.values()) >= 0 and min(row.values()) >= 0
    return row, column


def phases():
    d = m = 2
    M = 32*(d+1)
    n = 0
    for A, V, X, u, y in product(range(4), repeat=5):
        prev = None
        for label in range(m+1):
            row, z = data(d, m, A, V, X, u, y, label)
            # Verify the two sides truly separate at a single stage.
            assert row == data(d, m, A, 0, 0, 0, 0, label)[0]
            assert z == data(d, m, 0, V, X, u, y, 0)[1]
            if prev is not None:
                assert prev == z
            prev = z
            loss = value(label, m, (A & X).bit_count()-u, y)
            box = sum(M * (HALF - ((A >> i) & 1)) *
                      (((V >> i) & 1) - ((A >> i) & 1)) for i in range(d))
            if label == m:
                box = 2*box + 2*M*(V & ~A).bit_count()
            assert sum(v*z.get(k, 0) for k, v in row.items()) == loss + box
            n += 1
    return n


def segment(a, i, label, m):
    # Evaluate the displayed coefficients by second differences on bits.
    def f(u, x):
        return value(label, m, ((a >> i) & x)-u, 0)

    return HALF*(f(2, 0)-f(0, 0)) + f(1, 1)-f(0, 1)-f(1, 0)+f(0, 0)


def cumulative():
    d = m = 2
    M = 32*(d+1)
    n = 0
    leaves = list(product(range(4), repeat=2))
    for history in leaves:
        coeff = [0]*(2*d)
        const = 0
        for h, a in enumerate(history):
            for j in range(m+1):
                # Close with G, not with G+2F. Use the actual cumulative price.
                coeff = [4*v for v in coeff]
                const *= 4
                for i in range(d):
                    f = segment(a, i, j, m)
                    if j == m:
                        f -= 2*segment(a, i, m-1, m)
                    bit = (a >> i) & 1
                    assert f == (2-2*bit if j == m else HALF-bit)
                    coeff[h*d+i] += f
                    const -= f*bit
                for leaf in leaves:
                    physical = M*sum(max(v, 0)*bit + max(-v, 0)*(1-bit)
                                     for k, v in enumerate(coeff)
                                     for bit in [(leaf[k//d] >> (k % d)) & 1])
                    exact = M*(const + sum(v*((leaf[k//d] >> (k % d)) & 1)
                                           for k, v in enumerate(coeff)))
                    assert physical == exact >= 0
                    if leaf[:h+1] == history[:h+1]:
                        assert exact == 0
                    elif leaf[:h] == history[:h] and j < m:
                        weight = sum(4**s for s in range(j+1))
                        assert exact == M//2 * weight * (leaf[h] ^ a).bit_count()
                    n += 1
    return n


def selections():
    d, m, t = 8, 4, 3
    bits = ceil(log2(d))
    L = d-bits
    edges, used = set(), set()
    total = 0
    for i in range(L):
        for f in range(1 << L):
            if (f >> i) & 1:
                continue
            V = (i << L) + f
            A = V + (1 << i)
            assert not {A, V} & used
            used.update((A, V))
            X = 1 << i
            for j in range(m):
                start, z0 = data(d, m, A, V, 0, 0, 0, j)
                end, z1 = data(d, m, V, V, X, 1, 1 << j, j)
                assert end["loss", j]*z1["loss", j] == 1
                assert start["loss", j] == 1
                assert value(j, m, (A & X).bit_count()-1, 1 << j) == 0
                key = (i, 1), "payload", j
                assert start[key]*z0[key] == 1
                assert sum(v*z0.get(k, 0) for k, v in end.items()) == 0
                for h in range(t):
                    edges.add(((h, j), (h, key)))
                    total += 1
    assert len(edges) == len({recipient for _, recipient in edges}) == m*t*L
    assert total == len(edges)*2**(L-1)
    return len(edges), total



def protected():
    # One fixed path. Rows multiply the previous price by two at every step.
    d = m = 2
    P = (1, 2, 3)
    M = 32*(d+1)
    coords = range(1 << d)
    rows = []
    for g in range(len(P)):
        for A in product(coords, repeat=g+1):
            if A[:g] == P[:g]:
                continue
            k = next(j for j in range(g) if A[j] != P[j])
            first = next(i for i in range(d) if ((A[k] ^ P[k]) >> i) & 1)
            for step in range(m+1):
                W = {}
                total = 0
                for j, mask in enumerate(A):
                    close = j < g or step == m
                    end = m if close else step
                    after = (g-j)*(m+1) + step
                    for i in range(d):
                        W[j, i] = M*sum((2**(after-v))*abs(segment(mask, i, v, m))
                                        for v in range(end+1) if not close or v != m-1)
                    total += sum((2**(after-v))*sum(data(d, m, mask, 0, 0, 0, 0, v)[0].values())
                                 for v in range(end+1) if not close or v != m-1)
                rows.append((A, k, first, W, total))
    delta = min(F(min(W.values()), 4*total) for _, _, _, W, total in rows)
    n = 0
    for A, k, first, W, total in rows:
        R = delta*total
        coeff = {}
        # Correction only on the two marked row coordinates in their categories.
        for (j, i), weight in W.items():
            bit = (A[j] >> i) & 1
            for category in (-1, 0, 1):
                adjusted = weight
                if category == 1 and (j, i) == (k, first):
                    adjusted -= R
                if category == -1 and (j, i) == (k+1, 0):
                    adjusted -= 2*R
                coeff[j, i, bit, category] = adjusted
        assert min(coeff.values()) >= 0
        for h, V in product(range(len(P)), coords):
            B = P[:h] + (V,)
            loss = rhs = 0
            for (j, i), weight in W.items():
                bit = (A[j] >> i) & 1
                b = (B[j] >> i) & 1 if j <= h else HALF
                category = (h > j) - (h < j)
                loss += weight * abs(b-bit)
                rhs += coeff[j, i, bit, category] * abs(b-bit)
            assert rhs + R == loss and R > 0
            n += 1
    return n


if __name__ == "__main__":
    print("phase cells", phases(), "cumulative crosses", cumulative(),
          "distinct padded recipients and unit switches", selections(),
          "strict witness crosses", protected())
