"""Small exact controls for the two basis changes in payment.md. Standard library."""
from fractions import Fraction as F
from itertools import combinations, product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def det(m):
    if not m:
        return F(1)
    return sum((-1)**i * x * det([r[:i] + r[i+1:] for r in m[1:]])
               for i, x in enumerate(m[0]))


def solve(m, v):
    d = det(m)
    assert d
    return tuple(det([r[:i] + [x] + r[i+1:] for x, r in zip(v, m, strict=True)]) / d
                 for i in range(len(m)))


def basis(forms):
    return max(combinations(range(len(forms)), len(forms[0])),
               key=lambda s: abs(det([forms[i] for i in s])))


def test(rows, pivots, eta):
    """pivots spans the row dual on this example. Check that assumption."""
    b, d = len(rows[0]), len(pivots)
    coords = [[r[k] for k in pivots] for r in rows]
    first = basis(coords)
    T = [[rows[i][k] for i in first] for k in range(b)]
    xs = [solve([T[k] for k in pivots], v) for v in coords]
    assert all(max(map(abs, x)) <= 1 and [dot(t, x) for t in T] == row
               for row, x in zip(rows, xs, strict=True))

    unit = [[F(i == j) for j in range(d)] for i in range(d)]
    raw = T + unit
    # Maximize determinant magnitude asymptotically as gamma goes to zero.
    # Each denominator is positive. First count poles, then leading coefficient.
    minors = [(idx, abs(det([raw[i] for i in idx])))
              for idx in combinations(range(b + d), d)]
    labels = []
    for row in rows:
        def score(pair):
            idx, value = pair
            if not value:
                return -1, F(0)
            poles = 0
            for i in idx:
                if i >= b:
                    value /= eta
                elif not row[i]:
                    poles += 1
                else:
                    value /= row[i]
            return poles, value
        labels.append(max(minors, key=score)[0])

    columns = list(product([F(-1), F(0), F(1)], repeat=b))
    columns += [tuple(z / scale for z, scale in zip(u, rows[-1], strict=True))
                for u in columns] if all(rows[-1]) else []
    responses = [(u, max(abs(dot(r, u)) for r in rows)) for u in columns]
    pairs = moved = checks = 0
    for a, row in enumerate(rows):
        for j, x in enumerate(xs):
            if a == j or labels[a] != labels[j]:
                continue
            pairs += 1
            idx = labels[a]
            y = solve([raw[i] for i in idx], [0 if i < b else x[i-b] for i in idx])
            moved += int(y != x)
            assert all(abs(t - w) <= d * eta for t, w in zip(x, y, strict=True))
            assert all(abs(dot(t, y)) * eta <= d * z for t, z in zip(T, row, strict=True))
            for u, M in responses:
                N = dot(row, tuple(map(abs, u)))
                assert abs(dot(rows[j], u)) <= d / eta * N + d*d * eta * M
                checks += 1
    return len(set(labels)), pairs, moved, checks


def main():
    tiny = F(1, 10**70)
    pts = [(F(i), F(j), F(k)) for i, j, k in product(range(2), repeat=3)]
    pts += [(tiny, 1 - tiny, tiny), (tiny, 1 - tiny, F(0)),
            (1 - tiny, tiny, F(1)), (F(1), F(1), 1 - tiny)]
    cases = [
        ([[a, b, c, a+b+c] for a, b, c in pts], (0, 1, 2)),
        ([[a/tiny, b*tiny, c, (a+b)/tiny] for a, b, c in pts], (0, 1, 2)),
        ([[a, a+tiny*b, a+tiny*b+tiny**2*c, a+tiny**3*c]
          for a, b, c in pts], (0, 1, 2)),
    ]
    for rows, pivots in cases:
        profile = test(rows, pivots, F(1, 8 * len(rows[0])**2 * 16))
        print("classes, distinct ordered pairs, changed interpolants, checks", profile)
        assert profile[1] and profile[2] and profile[3]


if __name__ == "__main__":
    main()
