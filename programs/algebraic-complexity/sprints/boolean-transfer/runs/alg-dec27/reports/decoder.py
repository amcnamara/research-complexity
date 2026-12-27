"""Hour four. Exact checks of two simultaneous distance subtractions.

For the square completion floats only suggest an integer array. Every accepted
array, dominance test, slack and reconstructed entry is checked over integers.
"""
from itertools import product
from math import prod, sqrt
from random import Random


def h(x, y):
    return sum(a != b for a, b in zip(x, y))


def digits(alphabets, n, rng):
    size = len(alphabets)
    k = size.bit_length()
    p = [[[0 if j == 0 else rng.randrange(2) for v in range(q)]
          for q in alphabets] for j in range(n)]
    weights = [1]
    for t in range(1, k):
        weights.append((1 << t) * sum(weights))
    s = sum(weights)
    assert s == prod(1 + (1 << t) for t in range(1, k))
    budget = n * s
    records = []
    for a in product(*(range(q) for q in alphabets)):
        counts = [sum(row[i][v] for i, v in enumerate(a)) for row in p]
        outputs = []
        slacks = []
        for count in counts:
            u = [(count >> b) & 1 for b in range(k)]
            outputs.append(u[0])
            for b, w in enumerate(weights):
                rem = count % (2 << b)
                score = w * rem + (1 << b) * sum(
                    weights[t] * u[t] for t in range(b))
                center = w * ((1 << b) - 1) + (1 << b) * sum(weights[:b])
                slack = (2 * u[b] - 1) * (score - center) - int(b == 0 and u[b])
                assert slack >= 0
                slacks.append((u[b], slack))
        scores = []
        for i, q in enumerate(alphabets):
            # Twice the centered letter score.
            score = [budget * int(v == a[i]) - sum(
                weights[b] * p[j][i][v] * (2 * ((c >> b) & 1) - 1)
                for j, c in enumerate(counts) for b in range(k)) for v in range(q)]
            assert score[a[i]] == max(score)
            scores.append(score)
        records.append((a, outputs, slacks, scores))
    for (a, f, u, r), (b, g, v, t) in product(records, repeat=2):
        letter = sum(cx[x] - cx[y] + cy[y] - cy[x]
                     for cx, cy, x, y in zip(r, t, a, b))
        gates = sum(sx + sy for (x, sx), (y, sy) in zip(u, v) if x != y)
        assert letter + 2 * gates == 2 * (budget * h(a, b) - h(f, g))
    return len(records) ** 2


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def gram(rows):
    cols = list(zip(*rows))
    return [[dot(a, b) for b in cols] for a in cols]


def folded(x, y, row, parity):
    lo = sum(min(0, a) for a in row)
    w = sum(map(abs, row))
    u, v = dot(row, x) - lo, dot(row, y) - lo
    total = 0
    while w > 1:
        c = (w+1)//2
        total += 4*(max(u-c, 0)*max(c-v, 0) + max(c-u, 0)*max(v-c, 0))
        u, v, w = abs(u-c), abs(v-c), c
    if not parity:
        total += u*(1-v) + v*(1-u)
    assert total == (dot(row, x) - dot(row, y))**2 - parity * (u != v)
    return total


def square(a, k, rng):
    m, n = len(a), len(a[0])
    assert n <= m
    q = 16*k*m
    # Try small sign lists. A successful integer certificate suffices.
    for t in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        rows = [[x*rng.choice((-1, 1)) for x in row] for _ in range(t) for row in a]
        g = gram(rows)
        b = [[0.0]*n for _ in range(n)]
        ok = True
        for i in range(n):
            for j in range(i+1):
                z = (i == j)*m*(1+3/(4*k)) - g[i][j]/t - dot(b[i], b[j])
                if i == j and z <= 0:
                    ok = False
                    break
                b[i][j] = sqrt(z) if i == j else z/b[j][j]
            if not ok:
                break
        if not ok:
            continue
        c = [[round(q*v) for v in row] for row in zip(*b)]
        cg = gram(c)
        scale = t*q*q
        tau = scale*m*(k+1)//k
        d = [[(i == j)*tau - q*q*g[i][j] - t*cg[i][j]
              for j in range(n)] for i in range(n)]
        if all(2*d[i][i] >= sum(map(abs, row)) for i, row in enumerate(d)):
            break
    else:
        raise AssertionError(a)
    assert max(sum(map(abs, row)) for row in c) <= 33*k*m*m
    words = list(product((0, 1), repeat=n))
    def score(x):
        u = [2*v-1 for v in x]
        return [b*dot(row, u) for b, row in zip(u, d)]
    for x, y in product(words, repeat=2):
        sx, sy = score(x), score(y)
        assert min(sx+sy) >= 0
        total = sum(sx[i]+sy[i] for i in range(n) if x[i] != y[i])
        total += 2*t*sum(folded(x, y, row, False) for row in c)
        total += 2*q*q*sum(folded(x, y, row, True) for row in rows)
        loss = sum((dot(row, x) - dot(row, y)) % 2 for row in a)
        assert total == 2*(tau*h(x, y) - scale*loss)
    return len(words)**2, t


def main():
    rng = Random(72447)
    alphabets = [(2,)*7, (2, 3, 4), (8,), (3, 2)]
    print("centered decoder pairs", sum(digits(q, 5, rng) for q in alphabets))
    runs = []
    for n, m in ((1, 1), (1, 3), (2, 2), (2, 3), (3, 3)):
        for a in product(list(product((0, 1), repeat=n)), repeat=m):
            runs.append(square(a, 2, rng))
    for m in (4, 5, 7):
        a = [[int(i != j or i % 2) for i in range(m)] for j in range(m)]
        runs.append(square(a, 4, rng))
    print("completion cases, ordered pairs, largest list",
          len(runs), sum(p for p, _ in runs), max(t for _, t in runs))
    for x, y in product(product((0, 1), repeat=4), repeat=2):
        d = [a != b for a, b in zip(x, y)]
        assert sum(d) - sum(d) % 2 == sum(2*d[i]*(sum(d[:i]) % 2) for i in range(1, 4))
    print("four block XOR pairs", 256)


if __name__ == "__main__":
    main()
