"""Exact finite checks of the auxiliary lists. No numerical rank tolerance."""
from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random


def mix(*terms):
    weights, vectors = zip(*terms)
    return tuple(sum(a * x for a, x in zip(weights, row)) for row in zip(*vectors))


def unit(n, i):
    return tuple(int(j == i) for j in range(n))


def pure(x, c):
    return tuple(a * b for a in x for b in unit(len(x), c))


def table(x):
    return [pure(x, c) for c in range(len(x))]


def basis(rows):
    """Sparse echelon form carrying the exact representation on original labels."""
    pivots = {}

    def reduce_row(row, label=None):
        v = {j: Fraction(x) for j, x in enumerate(row) if x}
        coeff = {} if label is None else {label: Fraction(1)}
        while v and (j := min(v)) in pivots:
            w, old = pivots[j]
            factor = v[j]
            for target, source in ((v, w), (coeff, old)):
                for key, value in source.items():
                    target[key] = target.get(key, 0) - factor * value
                    if not target[key]:
                        del target[key]
        return v, coeff

    for label, row in enumerate(rows):
        v, coeff = reduce_row(row, label)
        if v:
            j = min(v)
            lead = v[j]
            pivots[j] = tuple({i: x / lead for i, x in a.items()} for a in (v, coeff))
    return len(pivots), reduce_row


def minimal(rows, x):
    rank, reduce_row = basis(rows)
    assert rank == len(rows)
    used = set()
    for target in table(x):
        v, coeff = reduce_row(target)
        assert not v
        used.update(coeff)
    assert used == set(range(rank))


def tagged():
    # Smaller p than in the asymptotic argument. Only the local tests are checked.
    u, p = 18, 2
    b = (1,) * u
    g = [unit(u, i) for i in range(3 * p)]
    masks = [tuple(0 if t < 3 * p else (t + j + 1) ** (j + 1) + c + 1
                   for t in range(u) for c in range(u)) for j in range(p)]
    f = pure(unit(u, u - 1), 2)
    assert basis(masks + [f])[0] == p + 1
    coeff = (2, 7)
    w = mix(*zip(coeff, masks))
    pair = [mix((1, f), (s, w)) for s in (1, 2)]
    tests = 0
    for l in range(3):
        axes = g[l * p:(l + 1) * p]
        tags = [mix((1, m), (1, pure(e, 0))) for m, e in zip(masks, axes)]
        for tag in tags:
            cols = [tag[c::u] for c in range(u)]
            for c, x in enumerate(cols):
                rest = [a for j in range(u) if j != c
                        for a in (pure(cols[j], j), pure(x, j))]
                minimal([tag] + rest, x)
                tests += 1
            for x in (cols[0], cols[-1], axes[0]):
                y = mix((1, x), (1, b))
                assert max(y) + sum(y) < u ** 4
                minimal(table(x), x)
                for c in range(u):
                    minimal([pure(x, c), pure(b, c)]
                            + [pure(y, h) for h in range(u) if h != c], y)
                    tests += 1
        x = mix(*zip(coeff, axes))
        other = [pure(e, c) for e in axes for c in range(1, u)]
        minimal(pair + tags + other, x)
        tests += 1
        _, reduce_row = basis([f, f] + tags + other)
        assert [bool(reduce_row(z)[0]) for z in table(x)] == [True] + [False] * (u-1)
    print("Tagged and sum lists verified:", tests, "loss-one deletions verified:", 3)


def layers():
    u, p, n = 4, 5, 6
    rng = Random(971)
    b = unit(u, 0)
    masks = [tuple(j ** z for z in range(u*u)) for j in range(1, p+1)]
    lifts = [tuple(rng.randrange(100) for _ in range(u*u)) for _ in range(u)]
    assert basis(masks + lifts + table(b))[0] == p + 2*u
    count = 0
    for t in range(u):
        for chosen in combinations(masks, u):
            rows = [a[:u*r] + (0,) * (u*(u-r)) for a in chosen for r in (t, t+1) if r]
            minimal(rows, unit(u, t))
            count += 1
    pairs = []
    for i in range(1, n+1):
        lifted = mix(*((i**j, a) for j, a in enumerate(lifts)))
        offset = mix(*((i**j, a) for bank in (table(b), masks) for j, a in enumerate(bank)))
        pairs.append([mix((1, lifted), (s, offset)) for s in (1, 2)])
    for choices in combinations(pairs, u):
        minimal(masks + sum(choices, []), b)
        count += 1
    print("All small layered tests verified:", count)


def coupling():
    u = 3
    x = unit(u, 0)
    groups = []
    for j in range(2):
        g = pure(unit(u, 1), j)
        groups.append([g] + [mix((1, g), (1, z)) for z in table(x)])
    hits = []
    labels = groups[0] + groups[1]
    for subset in combinations(range(len(labels)), u+1):
        _, reduce_row = basis([labels[i] for i in subset])
        if all(not reduce_row(t)[0] for t in table(x)):
            hits.append(subset)
    assert hits == [tuple(range(4)), tuple(range(4, 8))]
    residuals = [unit(2, i) for i in range(2)]
    assert max(basis(xs)[0] for xs in product(residuals, repeat=u)) == 2
    print("Coupled minimal lists:", len(hits), "rank 1 each, transversal rank 2")


def budgets():
    u = 3 * 2**224
    k = 2**113
    h = u // 3
    assert k*k >= u and 8*k <= u
    q, p = 96, 192
    d, m = u - 3*p, h - 3*p
    assert p*u + 2 <= k*h and (p+1)*u**3 < u**4
    assert 18*h**3 + 4*p + 2*(3*p*u + 3*p)*u + u <= u**3
    n = p*d*u
    a = n - q*comb(m, 2) + d*d + u*u + p*u
    assert a > n//2 and n-a > 3*u*u
    # log2((32 H)^a u^(3q) / H^n) < 0, H = u^2.
    assert 5*a + 3*q*u.bit_length() < (n-a)*2*(u.bit_length()-1)
    for loss in (0, 1, k//4096-1):
        p, e = 64*u*(loss+1), (u+1)*loss
        assert p*comb(h, 2) > 2*u*u + e*(u*u+p)
        assert p + 2*u < k*h and p*u + 2*u + 18*h**3 <= u**3
        assert (6*p//k)*32 <= 3*u
    print("One finite scale passed storage, degree and dimension inequalities.")


if __name__ == "__main__":
    tagged()
    layers()
    coupling()
    budgets()
