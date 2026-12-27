"""Check coordinate-wise resetting and real affine penalties on four-bit outputs."""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


W = 4
CUBE = list(product((0, 1), repeat=W))
PAIRS = list(combinations(range(W), 2))


def resetting():
    m = W
    q = 16
    rho = F(q, q-m+1)
    pairs = list(combinations(range(m), 2))
    patterns = Counter()
    for x in product(range(q), repeat=m):
        repeats = [frozenset((i, j)) for i, j in pairs if x[i] == x[j]]
        if len(repeats) > 1:
            continue
        e = repeats[0] if repeats else set()
        # The low bit chooses whether to read a second word.
        other = tuple((i+(x[i] & 1)) % m for i in range(W))
        raw = tuple((x[i] ^ (x[i] >> 2) ^ (x[other[i]] >> 1)) & 1 for i in range(W))
        internal = tuple(bool(e) and e <= {i, other[i]} for i in range(W))
        joint = tuple(bool(e) and e <= {i, j, other[i], other[j]} for i, j in PAIRS)
        patterns[bool(e), raw, internal, joint] += 1
    checks = changes = joint_only = 0
    for center in CUBE:
        d = Counter()
        s = Counter()
        extra = Counter()
        for (single, raw, internal, joint), count in patterns.items():
            z = [int(v != c) for v, c in zip(raw, center)]
            if single:
                changes += count * any(z[i] and internal[i] for i in range(W))
                z = [0 if internal[i] else z[i] for i in range(W)]
                for (i, j), same in zip(PAIRS, joint):
                    if z[i] and z[j] and same:
                        extra[i, j] += count
            hits = s if single else d
            hits[()] += count
            for i in range(W):
                hits[i] += count * z[i]
            for i, j in PAIRS:
                hits[i, j] += count * z[i] * z[j]
        scale = F(q, len(pairs))
        assert scale*s[()] == rho*d[()]
        for i in range(W):
            delta = F(1, len(pairs))
            assert (1-delta)*rho*d[i] <= scale*s[i] <= rho*d[i]
            checks += 1
        for i, j in PAIRS:
            # Upper bound for the union of both paths' touched positions.
            n = len({i, j, (i+1) % m, (j+1) % m})
            delta = F(comb(n, 2), len(pairs))
            external = scale*(s[i, j] - extra[i, j])
            assert (1-delta)*rho*d[i, j] <= external <= rho*d[i, j]
            assert scale*extra[i, j] <= 2*delta*min(d[i], d[j])
            joint_only += extra[i, j]
            checks += 1
    assert changes and joint_only
    print("centers", len(CUBE), "comparisons", checks, "changed", changes,
          "joint internal with both singles external", joint_only)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def apply(p, x):
    return tuple(dot(row, x) for row in p)


def projections():
    # A real affine span has a canonical description P x = c.
    eye = tuple(tuple(F(i == j) for j in range(W)) for i in range(W))
    todo = deque((eye, v) for v in CUBE)
    seen = set(todo)
    checks = 0
    while todo:
        p, c = todo.popleft()
        assert apply(p, c) == c
        assert all(apply(p, row) == row for row in p)
        a = dot(c, c)
        b = tuple(p[i][i]-2*c[i] for i in range(W))
        assert a <= W
        for i in range(W):
            assert abs(b[i]) + 2*sum(abs(p[i][j]) for j in range(W) if j != i) <= 10
        for v in CUBE:
            y = apply(p, v)
            diff = tuple(yi-ci for yi, ci in zip(y, c))
            dsq = dot(diff, diff)
            assert dsq == a + dot(b, v) + sum(2*p[i][j]*v[i]*v[j] for i, j in PAIRS)
            checks += 1
            if dsq:
                new = tuple(tuple(p[i][j] - diff[i]*diff[j]/dsq for j in range(W))
                            for i in range(W))
                extended = new, apply(new, v)
                if extended not in seen:
                    todo.append(extended)
                    seen.add(extended)
    print("real affine spans", len(seen), "squared distance checks", checks)


if __name__ == "__main__":
    resetting()
    projections()
