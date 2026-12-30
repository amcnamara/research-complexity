"""Exact stress tests for the dimension and coding arguments. Run without -O."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def basis(rows):
    """Keep the original independent rows. Use fraction-free elimination."""
    pivots = {}
    for r in rows:
        v = tuple(r)
        for k, u in pivots.items():
            if v[k]:
                v = tuple(u[k]*x - v[k]*y for x, y in zip(v, u, strict=True))
        if any(v):
            j = next(i for i, t in enumerate(v) if t)
            g = gcd(*v)
            pivots[j] = tuple(t//g for t in v)
            yield r


def rank(rows):
    return len(list(basis(rows)))


def apply(cols, w):
    return tuple(sum(x*y for x, y in zip(r, w, strict=True))
                 for r in zip(*cols, strict=True))


def bits(x, m):
    return tuple((x >> i) & 1 for i in range(m))


def output(s, x, y):
    # Homogeneous coordinates of the projection in the assignment.
    return ((1,) + s + x + y + tuple(a*b for a, b in combinations(s, 2))
            + tuple(a*b for a, b in product(s, x+y))
            + tuple(a*b for a, b in product(x, y)))


def geometry():
    p, m = 2, 3
    n = 1 << m
    words = [bits(v, m) for v in range(n)]
    atoms = list(product(product(range(2), repeat=p), words, words))
    seen_faces, seen_copies = set(), {}
    for test in product(product(range(2), words), repeat=p):
        def value(s, x, y):
            return (sum(s)-1)**2 + sum(
                s[j]*(q + (1-2*q)*(x, y)[side][i])
                for j, (side, word) in enumerate(test) for i, q in enumerate(word))

        face = frozenset(a for a in atoms if value(*a) == 0)
        assert face not in seen_faces
        seen_faces.add(face)
        winners, base, split, flat = [], [], [], []
        for j, (side, q) in enumerate(test):
            for k, v in enumerate(words):
                a = (bits(1 << j, p), *((q, v) if side == 0 else (v, q)))
                winners.append(a)
                z = output(*a)
                base.append(z)
                # Full duplicated-atom simplex times a line. Drop zero coordinates
                # and permute copy pairs into local winner order for this matrix.
                i = j*n + k
                pair = (side, 1-side)
                seen_copies.setdefault(a, set()).add(pair)
                w = (0,)*(2*i) + pair + (0,)*(2*(p*n-i-1))
                split.append(w + ((1-2*side)*(k+1)**2,))
                # Control lift P times a free space. A post-test affine choice.
                flat.append(z + tuple((1-2*test[0][0])*x for x in z))
        assert frozenset(winners) == face and len(face) == p*n
        expected = p*(m+1)
        assert rank(base) == rank(flat) == expected
        assert rank(split) == p*n
        # Unnormalized positive mix, and independent two-sided movements.
        center = tuple(2*m + i for i in range(p*n))
        target = apply(base, center)
        moves = []
        for j, k in product(range(p), range(n)):
            if k.bit_count() < 2:
                continue
            delta = [0]*(p*n)
            delta[j*n+k] = 1
            delta[j*n] = k.bit_count()-1
            for i in range(m):
                delta[j*n + (1 << i)] = -words[k][i]
            assert sum(delta) == 0
            for sign in (-1, 1):
                perturbed = [a+sign*b for a, b in zip(center, delta, strict=True)]
                assert min(perturbed) > 0 and apply(base, perturbed) == target
            assert not any(apply(flat, delta))
            moves.append(apply(split, delta))
        assert rank(moves) == p*n - expected
    assert len(seen_copies) == p*n*n
    assert all(len(copies) == 2 for copies in seen_copies.values())
    print(len(seen_faces), "faces,", len(seen_copies),
          "atoms with conflicting choices, interior dimensions", rank(moves), "and 0")


def sparse():
    # Independent signed values on each cell read all the free bits.
    # Duplicate rows change the number of slots, preserving numerical rank.
    for m, k in [(4, 1), (6, 2), (8, 4)]:
        words = [bits(v, m) for v in range(1 << m)]
        rows = []
        for cell in product((0, 1), repeat=k):
            on = tuple(int(v[:k] == cell) for v in words)
            rows.append(on)
            for i in range(k, m):
                r = tuple(b*(3*v[i]-2) for b, v in zip(on, words, strict=True))
                rows.extend((r, tuple(-5*x for x in r)))
        kept = list(basis(rows))
        r = len(kept)
        assert rank(kept + list(zip(*words)) + [(1,)*len(words)]) == r
        counts = {}
        for v in zip(*kept, strict=True):
            mask = tuple(i for i, x in enumerate(v) if x)
            counts[mask] = counts.get(mask, 0) + 1
        a = Fraction(1, 1 << k)
        assert all(sum(x != 0 for x in row) <= a*len(words) for row in rows)
        assert all(n <= (1 << len(S)) for S, n in counts.items())  # rho = m
        t = a/2
        moment = sum(n*t**len(S) for S, n in counts.items()) / len(words)
        total = sum(n*len(S) for S, n in counts.items())
        assert total <= a*r*len(words)
        assert t**total <= moment**len(words)
        assert 2**m * moment <= (1+2*t)**r
        print("sparse", m, "bits, density", a, "rows", len(rows), "rank", r)


def slices():
    # A nearly full dimension budget in the heavy space. For one orientation
    # it contains a > m/2 slice on a non-coordinate line.
    m = 9
    unit = [bits(1 << i, m) for i in range(m)]

    def tensor(u, v):
        return tuple(a*b for a, b in product(u, v))

    heavy = [tensor(bits(3, m), v) for v in unit[:5]]
    dim = rank(heavy)
    assert 16*dim <= m*m
    counts = []
    for transpose, aux in product((False, True), (0, 1, 3)):
        bad = []
        for word in product(range(2), repeat=m):
            u = tuple(a-b for a, b in zip(word, bits(aux, m), strict=True))
            rows = [tensor(v, u) if transpose else tensor(u, v) for v in unit]
            if 2*(rank(heavy+rows)-dim) < m:
                bad.append(u)
        assert rank(bad) <= m//8 and len(bad) <= 1 << (m//8)
        counts.append(len(bad))
    assert min(counts) == 1 and max(counts) == 2
    print("bad slice counts", counts)


def adaptive():
    # H = 0. Failure is exactly the zero multiplier of the free word.
    p, m = 3, 3
    n, steps = 1 << m, (p+1)//2
    packed, orders = set(), set()
    for sides in product((0, 1), repeat=p):
        for words in product(range(n), repeat=p):
            remaining = list(range(p))
            flags, indices, order = [], [], []
            state = 0
            for _ in range(steps):
                j = remaining.pop(state % len(remaining))
                order.append(j)
                aux_side, aux_word = state % 2, (state+1) % n
                bad = aux_word if sides[j] == aux_side else 0
                flags.append(words[j] == bad)
                if not flags[-1]:
                    indices.append(words[j])
                state += words[j] + sides[j]
            orders.add(tuple(order))
            indices.extend(words[j] for j in remaining)
            record = sides, tuple(flags), tuple(indices)
            assert len(indices) == p-sum(flags) and record not in packed
            packed.add(record)
    assert len(orders) > 1
    print(len(packed), "distinct adaptive codes,", len(orders), "orders")


def rounding():
    for p in range(128, 4097):
        m = p
        steps = (p+1)//2
        failures = steps - (p-1)//3
        assert 6*failures > p
        assert 2*p + p*m - failures*(m-m//8) <= 7*p*m//8
        assert 16*steps - 7*m*steps <= -2*p*m  # original tail
        # At small p even the cross-product coordinates exclude this width.
        if p < 4096:
            assert p*m*m//4096 < m*m
    print("integer bounds checked for p = m from 128 to 4096")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    geometry()
    sparse()
    slices()
    adaptive()
    rounding()
