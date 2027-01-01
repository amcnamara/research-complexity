"""Small exact checks for the supervisor's cell entropy inequality."""
from itertools import combinations, product


def det(rows):
    if not rows:
        return 1
    return sum((-1)**i * c * det([r[:i]+r[i+1:] for r in rows[1:]])
               for i, c in enumerate(rows[0]) if c)


def dot(a, x):
    return sum(c * d for c, d in zip(a, x))


def price(k, m, j, d, n, total, den):
    """No logarithms. Cell size n, total activity across it, t = 1 / den."""
    return ((k + den - 1)**(d*n) * k**(m*j*n) * den**total
            >= (k*den)**(d*n) * n**(j*n))


def bases():
    count = traps = checks = 0
    signs = list(product((-1, 1), repeat=2))
    pairs = list(combinations(range(4), 2))
    for rows in combinations(list(product((0, 1), repeat=4))[1:], 4):
        if not det(list(rows)):
            continue
        count += 1
        good = []
        for a in pairs:
            b = [i for i in range(4) if i not in a]
            if det([rows[i][:2] for i in a]):
                good.append((a, b, det([rows[i][2:] for i in b])))
        traps += not good[0][-1]
        a, b = next((a, b) for a, b, val in good if val)
        for x in signs:
            hits = sum(bool(dot(r[:2], x) or dot(r[2:], x)) for r in rows)
            selected = sum(bool(dot(rows[i][:2], x)) for i in a)
            selected += sum(bool(dot(rows[i][2:], x)) for i in b)
            assert selected <= hits
        activities = [sum(bool(dot(r[:2], x) or dot(r[2:], x)) for r in rows)
                      for x in signs]
        for n in range(1, len(signs)+1):
            for cell in combinations(activities, n):
                for den in (2, 5):
                    assert price(2, 2, 2, 4, n, sum(cell), den)
                    checks += 1
    assert traps
    print('binary bases, failed first choices, cell inequalities', count, traps, checks)


def grid():
    # All nonzero binary coefficient pairs used as two independent equations.
    checks = 0
    for k in (2, 3, 16):
        words = list(product(range(k), repeat=2))
        for a, b in combinations(((1, 0), (0, 1), (1, 1)), 2):
            for den in (2, k, 17):
                hits = [int(bool(dot(a, x))) + int(bool(dot(b, x))) for x in words]
                assert sum(den**(2-h) for h in hits) <= (k+den-1)**2
                # For fixed size the lowest activity cell is the hardest.
                for n in range(1, k*k+1):
                    assert price(k, 2, 1, 2, n, sum(sorted(hits)[:n]), den)
                    checks += 1
    print('grid inequalities including the 16-letter alphabet', checks)


def blocks():
    # Each pattern b has first coordinate one. Use b and its one-flip
    # neighbors in the other positions as a basis. Dual coefficients doubled.
    for width, copies in ((3, 1), (4, 1), (3, 2)):
        u = width * copies
        patterns = [(1,) + a for a in product((-1, 1), repeat=width-1)]
        nlabels = len(patterns) * copies * u
        wrong = 0
        for b in patterns:
            for x in product((-1, 1), repeat=width):
                dual = {a: 0 for a in patterns}
                for i in range(1, width):
                    a = b[:i]+(-b[i],)+b[i+1:]
                    dual[a] = x[0] - b[i]*x[i]
                dual[b] = 2*x[0]-sum(dual.values())
                assert [sum(dual[a]*a[i] for a in patterns)
                        for i in range(width)] == [2*y for y in x]
                pattern = tuple(x[0]*y for y in x)
                if pattern == b:
                    assert dual == {a: 2*x[0]*(a == b) for a in patterns}
                else:
                    wrong += sum(bool(dual[a]) for a in patterns if a != pattern)
        assert wrong
        # Apply the same dense invertible map L I - 2·11^T to coefficient
        # columns and to their linear images. Its square is L^2 I.
        n = 2**copies
        for orientations in product((-1, 1), repeat=copies):
            values = [[sign * int(i == j and a == patterns[0]) for j in range(u)]
                      for sign in orientations for a in patterns for i in range(u)]
            def mix(v):
                sums = list(map(sum, zip(*v)))
                return [[nlabels*c-2*s for c, s in zip(row, sums)] for row in v]
            dense = mix(values)
            assert mix(dense) == [[nlabels**2*c for c in row] for row in values]
            for family in (values, dense):
                assert price(2, u, u, u*u, n, n*sum(map(any, family)), 2)
        # Using the *original* sparse counts after forgetting the pattern
        # violates the price. The fixed dual no longer respects zeros.
        assert not price(2, u, u, u*u, 2**u, 2**u*copies*u, 2)
        print('width, blocks, wrong scalar hits outside own pattern', width, copies, wrong)


if __name__ == '__main__':
    bases()
    grid()
    blocks()
