"""Small independent tests of the ternary transcript and binary completion bounds."""
from itertools import combinations, product
from math import comb
from random import Random


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            j = x.bit_length() - 1
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def vectors(k):
    return list(product((0, 1), repeat=k))


def all_two_site_completions():
    """Every mixed matrix, one row shift, every off-path assignment."""
    words = vectors(2)
    counts = [0] * 5
    checked = 0
    for a, b, c, d in product(range(3), repeat=4):
        def form(x, y):
            return (x[0]*(a*y[0] + b*y[1]) + x[1]*(c*y[0] + d*y[1])) % 3

        def q(x, y):
            return (form(x, y) - form(x, x)) % 3

        # All four projective directions and the zero subspace.
        free = [(i, j) for i, x in enumerate(words)
                for j, y in enumerate(words) if q(x, y)]
        bound = 1
        for u in [(0, 1), (1, 0), (1, 1), (1, 2)]:
            if form(u, u):
                continue
            labels = []
            for x in words:
                anchor = min(((x[0] + l*u[0]) % 3, (x[1] + l*u[1]) % 3)
                             for l in range(3))
                labels.append((anchor, q(x, anchor)))
            for i, j in product(range(4), repeat=2):
                if labels[i] == labels[j]:
                    assert (i, j) not in free
            bound = max(bound, max(labels.count(l) for l in labels))
        best = 4
        for fill in range(1 << len(free)):
            rows = [1, 2, 4, 8]
            for p, (i, j) in enumerate(free):
                rows[i] |= ((fill >> p) & 1) << j
            r = rank(rows)
            assert r >= bound
            best = min(best, r)
            checked += 1
        counts[best] += 1
    print("2-site forms", sum(counts), "fillings", checked, "minrank 1-4", counts[1:])


def interpolate(s):
    """Solve the binary Pascal system directly, independently of substitution."""
    rows = [sum((comb(3*i, j) % 2) << j for j in range(s+1))
            | ((i == 0) << (s+1)) for i in range(s+1)]
    for j in range(s+1):
        pivot = next(i for i in range(j, s+1) if rows[i] >> j & 1)
        rows[j], rows[pivot] = rows[pivot], rows[j]
        for i in range(s+1):
            if i != j and rows[i] >> j & 1:
                rows[i] ^= rows[j]
    return [v >> (s+1) for v in rows]


def value(c, w):
    return sum(b * comb(w, j) for j, b in enumerate(c)) % 2


def translated_rank(values, k):
    first = [values[i.bit_count()] for i in range(1 << k)]
    return rank(sum(first[x ^ y] << y for y in range(1 << k))
                for x in range(1 << k))


def distances():
    for s in range(101):
        c = interpolate(s)
        assert all(value(c, 3*i) == int(i == 0) for i in range(s+1))
    print("Pascal systems", 101)
    for k in (3, 4, 5, 6, 8, 9, 10, 12):
        s = k//3
        profile = [value(interpolate(s), i) for i in range(k+1)]
        assert all(profile[i] == int(i == 0) for i in range(0, k+1, 3))
        raw = translated_rank([int(i % 3 == 0) for i in range(k+1)], k)
        actual = translated_rank(profile, k)
        upper = 2*sum(comb(k, i) for i in range(s//2+1))
        assert (1 << s) <= actual <= upper
        parts = [sum(comb(k, i) for i in range(b, k+1, 3)) for b in range(3)]
        assert max(parts) - min(parts) <= 1
        print("distance", k, "residues", parts, "indicator/rank/bound", raw, actual, upper)


def profile_differences():
    """Vary all lower coefficients by row and recover parity products."""
    rng = Random(117)
    layers = 0
    for h in range(5):
        H = 3**h
        for e in range(5):
            L = 2**e
            n = L*H + H - 1
            for i in range(H):
                assert comb(n-i, H-1) % 3 == int(i == 0)
            assert all(comb(L*H, j) % 2 == int(j == 0) for j in range(L))
            layers += 1

    products = 0
    for n in range(2, 9):
        m = n//2
        for d in range(2, n+1):
            for x in range(1 << n):
                b = [rng.randrange(2) for _ in range(d)] + [1]
                row = [value(b, (x ^ y).bit_count()) for y in range(1 << n)]
                for i in range(n):
                    for y in range(1 << n):
                        if y >> i & 1:
                            row[y] ^= row[y ^ (1 << i)]
                for s in range(1, d//2+1):
                    for J in combinations(range(m), s):
                        free = [i for i in range(n) if i//2 not in J]
                        pad = sum(1 << i for i in free[:d-2*s])
                        terms = [pad | sum(1 << (2*j+v) for j, v in zip(J, bits))
                                 for bits in product((0, 1), repeat=s)]
                        expected = all(((x >> (2*j)) ^ (x >> (2*j+1))) & 1 for j in J)
                        assert sum(row[T] for T in terms) % 2 == expected
                        products += 1
    print("layer pairs", layers, "parity products", products)


def rectangle_check():
    """A fixed finite example checked on all partitions and direction pairs."""
    n = 8
    t = 4
    rng = Random(934)
    forms = [{(i, j): rng.randrange(3) for i, j in combinations(range(n), 2)}
             for _ in range(t)]
    # Rule out two independent directions per side, including non-Boolean ones.
    # Given two row directions, dimensions suffice to test all column choices.
    def rank3(rows):
        basis = {}
        for row in rows:
            for i in range(len(row)):
                if row[i] % 3:
                    if i not in basis:
                        basis[i] = [(w * row[i]) % 3 for w in row]
                        break
                    row = [(w - row[i] * u) % 3 for w, u in zip(row, basis[i])]
        return len(basis)

    checks = 0
    for s in range(2, n//2+1):
        directions = [v for v in product(range(3), repeat=s)
                      if any(v) and next(i for i in v if i) == 1]
        for A in combinations(range(n), s):
            C = sorted(set(range(n)) - set(A))
            images = [[[sum(v[l] * form[tuple(sorted((i, j)))]
                            for l, i in enumerate(A)) % 3 for j in C] for form in forms]
                      for v in directions]
            for a, b in combinations(images, 2):
                assert rank3(a+b) > len(C)-2
                checks += 1
    print("8-bit test, partition/direction pairs", checks)


if __name__ == "__main__":
    all_two_site_completions()
    distances()
    profile_differences()
    rectangle_check()
