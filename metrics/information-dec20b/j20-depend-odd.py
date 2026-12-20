"""Finite checks for the odd-order substitution argument. Python 3.13."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod, comb
from random import Random

rng = Random(623204)
bits = (0, 1)


def shared_ratio():
    n = 5
    words = list(product(bits, repeat=n))
    score = {x: 1 + rng.randrange(100) ** 4 for x in words}
    count = 0
    for mask in combinations(range(n), 3):
        groups = {}
        for x in words:
            groups.setdefault(tuple(x[j] for j in mask), []).append(x)
        mass = {z: sum(score[x] for x in g) for z, g in groups.items()}
        for z, g in groups.items():
            for j in mask:
                flip = lambda x: x[:j] + (1-x[j],) + x[j+1:]
                v = tuple(flip(g[0])[k] for k in mask)
                r = F(mass[v], mass[z])
                assert r == sum(F(score[x], mass[z]) * F(score[flip(x)], score[x]) for x in g)
                for x, y in product(g, repeat=2):
                    pair = F(score[x] * score[y], mass[z])
                    moved = F(score[flip(x)] * score[flip(y)], mass[v])
                    assert moved / pair == F(score[flip(x)], score[x]) * F(score[flip(y)], score[y]) / r
                    count += 1
    print("paired likelihood ratios", count)


def face_tests():
    """Distinct labels even when the same physical bit appears repeatedly."""
    count = pulls = 0
    for faces in [((0, 1), (1,), (0, 1, 2)), ((2,), (2,), (2,)), ((), (0, 1), (0, 1))]:
        q = sum(map(len, faces))
        codes = list(product((1, -1), repeat=q))
        parity = list(map(prod, codes))
        letters = [(j, a) for j, face in enumerate(faces) for a in product((1, -1), repeat=len(face))]
        def image(code, letter):
            j, a = letter
            first = sum(map(len, faces[:j]))
            v = [1, 1, 1]
            for k, b in enumerate(faces[j]):
                v[b] = code[first+k] * a[k]
            return tuple(v)
        # Piece tags suffice to distinguish the two pointwise-identical copies.
        assert len({(j, tuple(image(code, (j, a)) for code in codes)) for j, a in letters}) == len(letters)
        for _ in range(100):
            sample = rng.choices(letters, k=q-1)
            forms = [rng.choices(range(-4, 5), k=4) for _ in sample]
            def val(code):
                return prod(sum(w*x for w, x in zip(row, (1,)+image(code, label)))
                            for row, label in zip(forms, sample))
            assert sum(p*val(c) for p, c in zip(parity, codes)) == 0
            count += 1
        points = list(product(*(list(product((1, -1), repeat=len(f))) for f in faces)))
        def mapped(c, point):
            return tuple(image(c, (j, a)) for j, a in enumerate(point))
        for p, code in zip(parity, codes):
            # An arbitrary word table, with no commutation assumptions.
            table = {mapped(codes[0], a): rng.randint(-200, 200) for a in points}
            def alt(c):
                return sum(prod(map(prod, a))*table[mapped(c, a)] for a in points)
            assert p * alt(code) == alt(codes[0])
            pulls += 1
    print("signed cancellations", count, "face pullbacks", pulls)


def words(d):
    """Verify triangular extraction and leading coefficients over the integers."""
    z = tuple((0,) * (d+1) for _ in range(d+1))
    eye = tuple(tuple(int(i == j) for j in range(d+1)) for i in range(d+1))
    def add(a, b, sign=1):
        return tuple(tuple(x+sign*y for x, y in zip(r, s)) for r, s in zip(a, b))
    def mul(a, b):
        return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b)) for row in a)
    def power(a, k):
        if k < 0:
            inv = eye
            for _ in range(d):
                inv = add(eye, mul(add(eye, a, -1), inv))
            assert mul(inv, a) == mul(a, inv) == eye
            return power(inv, -k)
        out = eye
        while k:
            if k % 2:
                out = mul(out, a)
            a = mul(a, a)
            k //= 2
        return out
    def ordered(items):
        out = eye
        for v in items:
            out = mul(out, v)
        return out
    sets = sorted(range(1, 1 << d), key=lambda x: (x.bit_count(), x))
    D, G, B = {}, {}, {}
    for s in sets:
        h = s.bit_count()
        D[s] = tuple(tuple(rng.randint(-3, 3) if j-i >= h else 0 for j in range(d+1)) for i in range(d+1))
        a = eye
        for t in D:
            if t & s == t:
                a = add(a, D[t])
        previous = ordered(G[t] for t in G if t & s == t)
        G[s] = mul(power(previous, -1), a)
        B[s] = add(G[s], eye, -1)
        assert not any(x for i, row in enumerate(B[s]) for j, x in enumerate(row) if j-i < h)
    assert any(mul(G[i], G[j]) != mul(G[j], G[i]) for i, j in combinations(sets, 2))
    def cover(rem, start):
        if not rem:
            yield ()
        for k in range(start, len(sets)):
            s = sets[k]
            if s & rem == s:
                for tail in cover(rem ^ s, k+1):
                    yield (s,) + tail
    full = (1 << d)-1
    total = z
    partitions = list(cover(full, 0))
    for group in partitions:
        total = add(total, ordered(B[s] for s in group))
    assert total == D[full]
    scales = {s: rng.randint(-2, 2) for s in sets}
    # Compute (13) by multiplying truncated ordinary series in order.
    series = [eye] + [z]*d
    for s in sets:
        h = s.bit_count()
        nxt = [z]*(d+1)
        for k in range(d//h+1):
            coeff = F(scales[s]**k, factorial(k))
            term = power(B[s], k)
            for j in range(d-k*h+1):
                nxt[j+k*h] = add(nxt[j+k*h], mul(series[j], term), coeff)
        series = nxt
    def height(a):
        return ordered(power(G[s], scales[s]*a**s.bit_count()) for s in sets)[0][d]
    leading = series[d][0][d]
    for step in (-1, 1):
        deriv = sum((-1)**(d-j)*comb(d, j)*height(step*j) for j in range(d+1))
        assert deriv == step**d * factorial(d) * leading
    print("order", d, "partitions", len(partitions), "leading", leading)
    return leading


if __name__ == "__main__":
    shared_ratio()
    face_tests()
    assert any([words(d) for d in (3, 4, 5, 7)])
