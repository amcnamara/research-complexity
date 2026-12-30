"""Finite controls for span.md and the matching comparison. Standard library only."""

from fractions import Fraction as F
from itertools import product
from math import comb


def words(n):
    return list(product((0, 1), repeat=n))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def score(word):
    b, u, v, w, s, t = word
    return b, u, v, w, b * u + s, b * v, b * w + t


def switch(d, word):
    b, _, v, _, s, t = word
    return t ^ (b * (s if d else v))


def historical():
    gaps = paths = 0
    for d in range(2):
        outer = lambda y: (1, 0, 0, 0, y, d * y)
        inner = lambda x: (x, 0, d, 0, 1 - d, 0)
        for target in [outer(0), outer(1), inner(0), inner(1)]:
            b, _, v, _, s, t = target
            w = 2*b - 1, -1, 2*v - 1, -1, 2*s - 1, 0, 2*t - 1
            for letter in words(6):
                gap = dot(w, score(target)) - dot(w, score(letter))
                assert gap >= int(any(letter[j] != target[j] for j in (0, 2, 4, 5)))
                gaps += 1
        for n in range(1, 6):
            for x, y in product(words(n), repeat=2):
                state = 0
                for a, b in zip(x, y):
                    for j, letter in enumerate((outer(b), inner(a), inner(a), outer(b))):
                        assert switch(d, letter) == 0
                        state ^= switch(1 - d, letter)
                        if j == 1:
                            assert state == a ^ b
                    assert state == 0
                paths += 1
    print("Historical signed gaps and paths", gaps, paths)


def agreement(x, y, width, z):
    return tuple(1 - 2*x[j // width] - 2*b + 4*z[j] for j, b in enumerate(y))


def upper(x, y, width):
    return tuple(min(x[j // width], b) for j, b in enumerate(y))


def matching():
    k, width = 2, 2
    n = k * width
    vertices = words(k + n)
    ties = incompatible = counts = 0
    for w in product((-1, 0, 1), repeat=k + n):
        c = sum(max(b, 0) for b in w[:k])
        q = sum(max(b, 0) for b in w[k:])
        winners = [u for u in vertices if dot(u, w) == c + q]
        assert set(winners) == {
            x + y for x in words(k) if dot(w[:k], x) == c
            for y in words(n) if dot(w[k:], y) == q
        }
        assert len(winners) == 2**w.count(0)
        ties += len(winners) > 1
        for a in winners:
            for y in words(n):
                if dot(w[k:], y) == q and y != a[k:]:
                    assert any(e - f for e, f in zip(a[k:], y))
                    incompatible += 1
        counts += 1
    print("Signed prices, ties and incompatible choices", counts, ties, incompatible)

    # Endpoint signs are strict even at all extreme feasible products
    # of nearby fractional marginals, including nearly half a unit of error.
    checks = 0
    for a, b in words(2):
        for r, s in product(range(8), repeat=2):
            if r+s >= 8:
                continue
            p, q = a + (1-2*a)*F(r, 16), b + (1-2*b)*F(s, 16)
            for z in {max(0, p+q-1), min(p, q)}:
                h = agreement([p], [q], 1, [z])[0]
                assert (1-2*(a ^ b))*h >= 1-2*F(r+s, 16) > 0
                checks += 1
    for j in (0, 1):
        assert agreement([F(1, 2)], [j], 1, [F(j, 2)]) == (0,)
    print("Fractional sign checks", checks)

    sign_sets = 0
    for k in range(1, 4):
        for width in range(1, 4):
            n = k * width
            signs = set()
            for y in words(n):
                z = []
                for a, b in words(2):
                    x = (a,) * k
                    u = tuple(t ^ b for t in y)
                    z.append(agreement(x, u, width, upper(x, u, width)))
                vector = tuple(a - b - c + d for a, b, c, d in zip(*z))
                assert vector == tuple(4-8*t for t in y)
                signs.add(vector)
            assert len(signs) == 2**n
            sign_sets += len(signs)
    print("Complementary mixed sign vectors", sign_sets)


def colors():
    for k in range(1, 65):
        width = 6*k + 2
        assert (2**k-1) * comb(2**k, 2) * (width+1) < 2**width
        for t in range(k):
            r = t + 1
            width = k*(k+2)
            assert k-t + k*(r+1) - width <= 0
        assert sum(comb(k, d)*(d+1)*2**(k-d) for d in range(k+1)) == (
            3**k + k*3**(k-1))
    # Simultaneously recover each endpoint table by one of 2^(k-t) rules.
    count = 0
    for k, width in [(1, 8), (2, 3), (3, 2)]:
        for t in range(k + 1):
            for x, y in product(words(k), words(k * width)):
                chart = x[t:]
                features = upper(x[:t], y[:t * width], width)
                separate = tuple(b * chart[j // width]
                                 for j, b in enumerate(y[t * width:]))
                assert features + separate == upper(x, y, width)
                count += 1
    print("Chart controls, with union bounds through 64 switches", count)


def shift():
    # C is a two-bit square. Q is an independent segment. Perturb the
    # first coordinate of a lifted point as a joint function of both inputs.
    rows = list(product((-1, 0, 1), repeat=3))
    cols = words(2)
    eps = F(3, 8)
    points = {}
    errors = {}
    for i, w in enumerate(rows):
        q = int(w[-1] > 0 or (w[-1] == 0 and i % 2))
        for j, (a, b) in enumerate(cols):
            delta = eps*(1-2*a)*(q ^ b)
            errors[i, j] = delta, 0, 0
            points[i, j] = a + delta, b, q
    slacks = {ij: tuple(s for v in z for s in (1-v, v)) for ij, z in points.items()}
    cost = [1, 1, 0, 0, 0, 0]
    separate = {}
    for i, j in points:
        for v in range(6):
            a = slacks[0, j][v] + slacks[i, 0][v] - slacks[0, 0][v]
            assert abs(slacks[i, j][v] - a) <= 4*eps*cost[v]
            separate[i, j, v] = a + 4*eps*cost[v]
    col = {}
    for v in range(6):
        low = min(separate[0, j, v] for j in range(len(cols)))
        for j in range(len(cols)):
            col[j, v] = separate[0, j, v] - low
    nonzero = 0
    for i, j in points:
        w = rows[i]
        weights = tuple(int(s == a) for a in w for s in (1, -1))
        row = [separate[i, 0, v] - col[0, v] for v in range(6)]
        assert min(row) >= 0
        for v in range(6):
            assert row[v]+col[j, v] == separate[i, j, v]
        e = errors[0, j]
        fixed = eps - sum(map(abs, e))
        fixed += sum((1+w[d])*max(z, 0)+(1-w[d])*max(-z, 0)
                     for d, z in enumerate(e))
        residual = 2*eps + dot(w, errors[i, 0]) - dot(w, errors[0, 0])
        unused = 4*eps*(2-dot(weights, cost))
        assert min(fixed, residual, unused) >= 0
        total = dot(weights, row) + sum(weights[v]*col[j, v] for v in range(6))
        total += unused + fixed + residual
        slack = sum(max(0, b) for b in w[:2]) - dot(w[:2], cols[j])
        assert total == slack + 11*eps
        nonzero += dot(w, errors[i, j]) != 0
    assert nonzero
    print("Shifted entries and nonzero priced perturbations", len(points), nonzero)


def narrow():
    # A net on the orthant slice can miss a boundary ray without face nets.
    # Norm on R^2 is max(|a - M b|, |b|), or infinity norm in (u,b).
    # Orthant slice is b >= 0 and u >= -M b. Use only b >= 1/M.
    for M in (4, 17, 10**6):
        grid = [(F(i, 4), F(j, 4)) for i in range(-4, 5) for j in range(1, 5)]
        assert all(b > 0 and u + M*b >= 0 for u, b in grid)
        for u, b in product([F(i, 16) for i in range(-16, 17)], repeat=2):
            if b >= 0 and u + M*b >= 0:
                assert min(max(abs(x-u), abs(y-b)) for x, y in grid) <= F(1, 4)
        assert max(u - 4*b for u, b in grid) <= 0
        # The functional reaches 1 on the missing ray, even after adjoining 0.
        boundary = (1, 0)
        assert boundary[0] + M*boundary[1] >= 0
        assert dot((1, -4), boundary) > 2*max(dot((1, -4), z) for z in grid + [(0, 0)])
    print("Narrow-cone controls", 3)



def replicas():
    anchor_prices = anchor_columns = cut_prices = cut_columns = 0
    for h, k in [(1, 5), (2, 4), (3, 3), (4, 2)]:
        for mask in words(k):
            if not any(mask):
                continue
            n = h*(k+1)
            on = [h*(i+1)+j for i in range(k) if mask[i] for j in range(h)]

            # Twice the unit-box score, expanded into singles and products.
            def price(v):
                return (2*sum(v[i]*v[j] for i in range(h) for j in on)
                        - sum(v[j] for j in on)
                        - 2*sum(v[i]*v[j] for i in on for j in on if i < j))

            best = 0
            for v in product((0, 1), repeat=n):
                q = price(v)
                assert (q == h*h) == (all(v[:h]) and sum(v[j] for j in on) == h)
                best = max(best, q)
            assert best == h*h
            anchor_prices += 1
            for x in words(k):
                v = (1,)*h + tuple(a for a in x for _ in range(h))
                assert best - price(v) == h*h*(1-dot(mask, x))**2
                anchor_columns += 1

    def matchings(v):
        if not v:
            yield ()
            return
        for j in range(1, len(v)):
            for m in matchings(v[1:j] + v[j+1:]):
                yield ((v[0], v[j]),) + m

    for k, copies, left in ((4, 2, 2), (6, 1, 2), (2, 3, 2)):
        n = k*copies + left
        all_matchings = list(matchings(tuple(range(n))))
        for u in words(k):
            if sum(u) % 2 != 1:
                continue

            def price(m):
                return sum(i//k == j//k and i//k < copies and u[i % k] and u[j % k]
                           for i, j in m)

            best = max(map(price, all_matchings))
            assert best == copies * (sum(u)-1) // 2
            cut_prices += 1
            for m in matchings(tuple(range(k))):
                edges = tuple((i+k*b, j+k*b) for b in range(copies) for i, j in m)
                edges += ((n-2, n-1),)
                crossing = sum(u[i] != u[j] for i, j in m)
                assert 2*(best-price(edges)) == copies*(crossing-1)
                cut_columns += 1
    print("Anchor prices and cells, repeated odd sets and cells",
          anchor_prices, anchor_columns, cut_prices, cut_columns)


def triangular():
    # A fixed two-input signed graph has reconvergent skip wires.
    raw = [(1, 0), (0, 1), (0, -1)]
    coeff = [(), (-1,), (1, 0)]
    c = (2, 1, -1)
    n = len(c)
    s, cap = [0]*n, [0]*n
    for i in reversed(range(n)):
        bound = sum(abs(coeff[j][i])*cap[j] for j in range(i+1, n))
        s[i] = 1 + abs(c[i]) + bound
        cap[i] = s[i] + abs(c[i]) + bound

    def image(r, branch):
        z = [0]*n
        for i in reversed(range(n)):
            limit = r[i] + sum(coeff[j][i]*z[j] for j in range(i+1, n))
            assert 1 <= limit <= cap[i]
            z[i] = branch[i]*limit
        return tuple(sum(a*b[j] for a, b in zip(z, raw)) for j in range(2))

    r = [s[i] + c[i] for i in range(n)]
    positive = [image(r, b) for b in words(n)]
    negative = [image(s, b) for b in words(n)]
    checks = 0
    for w in product(range(-4, 5), repeat=2):
        t = []
        for a, b in zip(raw, coeff):
            t.append(max(0, dot(a, w) + dot(b, t)))
        high = max(dot(w, z) for z in positive)
        low = max(dot(w, z) for z in negative)
        assert high == dot(r, t) and low == dot(s, t)
        assert high-low == w[1] + max(0, w[0])
        checks += 1
    # 2 max(u,0) - max(-u,0) - u. Selecting both positive at zero is unrealizable.
    slopes = {2*i + j - 1 for i, j in words(2)}
    assert slopes == {-1, 0, 1, 2}
    assert {2*int(u>0)+int(u<0)-1 for u in (-1, 1)} == {0, 1}
    print("Triangular signed prices", checks)


if __name__ == "__main__":
    historical()
    matching()
    colors()
    shift()
    narrow()
    replicas()
    triangular()
