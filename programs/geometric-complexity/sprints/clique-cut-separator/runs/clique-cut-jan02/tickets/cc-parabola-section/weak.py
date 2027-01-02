"""Checks for simultaneous signed coefficient substitutions, including ties."""
from itertools import combinations, product
from random import Random
from transport import route, counts

tests = dict(rows=0, tied=0, correction=0, crossed=0, contractions=0, words=0)


def sign(x):
    return (x > 0)-(x < 0)


def clip(x, d):
    return min(max(0, x), d)-min(max(0, -x), d)


def tagged(v, positive, negative):
    return clip(v, positive)-clip(v, negative)


def retained_row(values, tail):
    """The calculation uses only readings. The returned index is for checks."""
    A, B = sorted(map(abs, values), reverse=True)[:2]
    tests["rows"] += 1
    tests["tied"] += int(A == B > 0)
    assert 2*A >= sum(map(abs, values))+tail
    d = A-B
    e = max(0, B-d)
    tests["correction"] += int(e > 0)
    pos = [max(0, v-B) for v in values]
    neg = [max(0, -v-B) for v in values]
    tags = [a+b for a, b in zip(pos, neg)]
    p, b = sum(neg), sum(pos)
    assert p+b == d and tail <= d
    base = [tagged(clip(v, d)-a+z, p, b) for v, a, z in zip(values, pos, neg)]
    excess = [min(e, max(abs(v)-d, 0)) for v in values]
    first, second = [], []
    seen = 0
    for a in excess:
        delta = min(e, seen+a)-min(e, seen)
        first.append(delta)
        second.append(a-delta)
        seen += a
    assert sum(first) == sum(second) == e
    u = sum(min(f, max(-v, 0)) for v, f in zip(values, first))
    w = sum(min(f, max(v, 0)) for v, f in zip(values, first))
    extra = [tagged(clip(v, z), u, w) for v, z in zip(values, second)]
    j = next(k for k, v in enumerate(values) if abs(v) == A)
    sigma = -sign(values[j]) if A else 1
    # Coefficient checks include either possible choice at ties.
    for alt in range(len(values)):
        if abs(values[alt]) != A:
            continue
        alpha = -sign(values[alt]) if A else 1
        for a, z in combinations(range(len(values)), 2):
            term = (int(tags[a] > 0)*base[z]+int(tags[z] > 0)*base[a]
                    +int(first[a] > 0)*extra[z]+int(first[z] > 0)*extra[a])
            assert term == alpha*((alt == a)*values[z]+(alt == z)*values[a])
    return (A, tags, base, first, extra, p, b, j, sigma)


def put(out, i, j, v):
    edge = (0, 0) if i == j else tuple(sorted((i, j)))
    out[edge] = out.get(edge, 0)+v


def evaluate(p, signs):
    return sum(a*signs[i]*signs[j] for (i, j), a in p.items())


def contract(p, n, k):
    """Keep 0,...,k-1. Zero is the fixed sign +1."""
    tests["contractions"] += 1
    D = range(k, n)
    R = range(k)
    out = {edge: v for edge, v in p.items() if edge[1] < k}
    rows = {}
    for i in D:
        values = [p.get((j, i), 0) for j in R]
        tail = sum(abs(p.get(tuple(sorted((i, t))), 0)) for t in D if t != i)
        rows[i] = retained_row(values, tail)
        put(out, 0, 0, -rows[i][0])
    zeros = [[0]*n for _ in R]
    for r, v in ((1, 2), (3, 4)):
        tags = zeros+[rows[i][r]+[0]*(n-k) for i in D]
        for j in R:
            part = route(tags, [0]*k+[rows[i][v][j] for i in D])
            for t in R:
                put(out, j, t, part[t])
    # Both axes of the strictly upper triangular deleted submatrix.
    tags = zeros+[rows[i][1]+[0]*(n-k) for i in D]
    temp = []
    for j in range(n):
        vals = [0]*k
        for i in D:
            a = p.get((i, j), 0) if j > i else 0
            tests["crossed"] += int(a != 0)
            vals.append(tagged(a, rows[i][5], rows[i][6]))
        temp.append(route(tags, vals))
    big = [[n*v for v in row] for row in tags]
    for t in R:
        part = route(big, [0]*k+[tagged(temp[j][t], n*rows[j][5], n*rows[j][6])
                                 for j in D])
        for j in R:
            put(out, j, t, part[j])
    # Compare with the literal substitution and the inequality on every word.
    for word in product((-1, 1), repeat=n-1):
        x = [1, *word]
        y = x[:k]+[x[rows[i][7]]*rows[i][8] for i in D]
        assert evaluate(out, x[:k]) == evaluate(p, y) <= evaluate(p, x)
        tests["words"] += 1
    return out


def sample(rng, n, k, scale):
    p = {(0, 0): 3}
    for i, j in combinations(range(n), 2):
        p[i, j] = rng.randrange(-3, 4)
    for i in range(k, n):
        j = rng.randrange(k)
        rest = sum(abs(v) for (a, b), v in p.items()
                   if i in (a, b) and (a, b) != (j, i))
        p[j, i] = (rest+rng.choice([0, 1, scale]))*rng.choice([-1, 1])
    return p


if __name__ == "__main__":
    for v in product(range(-4, 5), repeat=4):
        diff = 2*max(map(abs, v))-sum(map(abs, v))
        for t in range(diff+1):
            retained_row(v, t)
    rng = Random(312)
    for _ in range(6):
        contract(sample(rng, 7, 4, 10**60), 7, 4)
    contract({(0, 4): 3, (1, 4): -3, (1, 5): -7, (2, 5): -5,
              (1, 6): 1, (3, 6): 1}, 7, 4)
    # Include a sparse remainder and simultaneous coincident destinations.
    contract({(1, 4): 7, (1, 5): -8, (2, 5): 4, (1, 6): 1}, 7, 4)
    contract({}, 5, 3)
    # One prescribed two-step sequence. The outside terms cancel on the
    # first restriction and leave a weak tie for the next one.
    p = {(1, 3): -4, (2, 3): 4, (0, 4): 1, (0, 5): -1, (4, 5): -1,
         (1, 4): -3, (1, 5): -3, (0, 0): 8}
    q = contract(p, 6, 4)
    contract(q, 4, 3)
    assert counts["mid"] and counts["near"] and tests["tied"] and tests["crossed"]
    print(tests)
    print(counts)
