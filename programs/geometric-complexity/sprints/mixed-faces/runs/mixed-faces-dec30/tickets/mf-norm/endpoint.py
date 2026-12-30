"""Exact checks for endpoint.md. Run with Python 3 from any directory."""
from fractions import Fraction as F
from itertools import product


def signs(m):
    return list(product((-1, 1), repeat=m))


def character(a, b):
    return (-1) ** (a & b).bit_count()


def tiny_face():
    def atom(s, t, x, y):
        return s, t, x, y, s*t, s*x, s*y, t*x, t*y, x*y

    def loss(z):
        s, t, _, _, st, sx, _, _, ty, _ = z
        return 1 - s - t + 2*st + sx + t - ty

    def reading(z):
        # The first label fixes X to 0. The second fixes Y to 1.
        return z[9] - z[7]

    hull = [atom(*w) for w in product((0, 1), repeat=4)]
    assert all(loss(z) >= 0 for z in hull)
    face = [z for z in hull if loss(z) == 0]
    assert sorted(z[-1] for z in face) == [0, 0, 0, 1]
    spurious = atom(1, 0, 0, 1)[:-1] + (1,)
    assert loss(spurious) == 0 and reading(spurious) == 1
    count = 0
    for weights in product(range(9), repeat=4):
        if sum(weights) != 8:
            continue
        z = [sum(F(w*x, 8) for w, x in zip(weights, col)) for col in zip(*face)]
        assert loss(z) == reading(z) == 0
        # Conversely the two free means in the scaled winning tables
        # recover exactly these masses. This includes zero weight labels.
        s, t, x, y, st, sx, sy, tx, ty, xy = z
        assert (s+t, st, sx, ty, x, y, xy) == (1, 0, 0, t, tx, sy+t, tx)
        assert sorted((s-sy, sy, t-tx, tx)) == sorted(F(w, 8) for w in weights)
        count += 1
    return count


def folded_patterns():
    # Start with unscaled vectors, then double the negative companion
    # and erase the matching pattern. Check the whole matrix for every word.
    tests = 0
    for k in range(1, 7):
        words = signs(k)
        for side, q in product(range(2), words):
            # The free block is unmodified. Check the two Gram factors,
            # whose tensor product in the indicated order is the full sum.
            grams = []
            for j in range(2):
                gram = [[0] * k for _ in range(k)]
                total = 0
                for x in words:
                    w = 1 if j != side else 1 - int(x == q) + int(x == tuple(-a for a in q))
                    assert w >= 0 and (w == 0) == (j == side and x == q)
                    total += w
                    for a, b in product(range(k), repeat=2):
                        gram[a][b] += w*x[a]*x[b]
                assert total == 2**k
                grams.append(gram)
            assert all(grams[0][a][c]*grams[1][b][e] == 4**k*(a == c)*(b == e)
                       for a, b, c, e in product(range(k), repeat=4))
            cost = F(4**k*k, 4 * 2**k * k**2)
            assert cost == F(2**k, 4*k)
            tests += 1
    return tests


def near_partitions():
    count = 0
    for m in range(2, 11):
        for r in range(1, m):
            if 2**r < m:
                continue
            names = [1 << j for j in range(r)]
            names += [a for a in range(2**r) if a not in names][:m-r]
            group = {tuple(character(a, b) for a in names) for b in range(2**r)}
            remaining = set(signs(m))
            while remaining:
                q = min(remaining)
                coset = {tuple(x*y for x, y in zip(q, h)) for h in group}
                assert len(coset) == 2**r and coset <= remaining
                remaining -= coset
                assert all(sum(x[i]*x[j] for x in coset) == 2**r*(i == j)
                           for i, j in product(range(m), repeat=2))
                count += 1
    return count


def buckets(m):
    k = 1 << ((m//16).bit_length()-1)
    n = F(m, k)
    data = [None] * m
    for t in range(1, k):
        l, s = divmod(t*n, 1)
        for a in range(l-2, l+2):
            assert data[a] is None
            data[a] = ((t-1, t), (2+s)/4)
    for t in range(k):
        interior = [a for a in range(m) if data[a] is None and int(a/n) == t]
        mass = sum(w for row in data if row for (i, _), w in [row] if i == t)
        assert len(interior) >= 10
        for a in interior:
            data[a] = ((t, t), (n/2-mass)/len(interior))
    return k, data


def exact_partitions():
    # Conjugate by the sign diagonal of the prescribed word, so all
    # words reduce to q=ones. B = 1 + delta is a symbolic scalar.
    chars = entries = 0
    for m in list(range(16, 194)) + [255, 256, 257, 511, 512, 513, 1025]:
        k, data = buckets(m)
        assert all(F(1, 4) <= w <= F(3, 4) for _, w in data)
        for j in range(2):
            totals = [F(0)]*k
            for g, w in data:
                totals[g[j]] += (w, 1-w)[j]
            assert totals == [F(m, 2*k)]*k
            for b in range(k):
                assert sum(v*character(t, b) for t, v in enumerate(totals)) == (F(m, 2) if b == 0 else 0)
                chars += 1
        # lambda^(-3/2) <= 5/4 suffices for nonnegativity throughout.
        assert F(2**m, 2**m-m)**3 <= F(25, 16)
        if m <= 80 or m in (127, 128, 129):
            weights = [w for _, w in data]
            # Check both coefficients by evaluating the affine identity at two B.
            for B in (1, F(5, 4)):
                delta, beta = B-1, F(2, m)*B
                value = [[beta*(x*y + (1-x)*(1-y)) for x in weights] for y in weights]
                for i in range(m):
                    for j in range(i):
                        c = value[i][j] - F(delta, m)
                        assert c >= 0
                        value[i][j] -= c
                        value[j][i] -= c
                        value[i][i] += c
                        value[j][j] += c
                assert all(value[i][j] == (i == j) + F(delta, m)
                           for i, j in product(range(m), repeat=2))
                entries += m*m
    return chars, entries


if __name__ == "__main__":
    print("winner mixtures", tiny_face())
    print("folded block tests", folded_patterns())
    print("orthogonal cosets", near_partitions())
    print("weighted character sums and matrix entries", exact_partitions())
