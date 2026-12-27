"""Exact checks for the error controls in sensitivity.md."""

from fractions import Fraction as Q


def sign(x, j):
    return 1 - 2 * ((x >> j) & 1)


def distance(x, y):
    return (x ^ y).bit_count()


def shells(n):
    diameter = n if n % 2 else n - 1
    mask = (1 << diameter) - 1
    # A nonsymmetric affine form, tested from every excluded word.
    def form(x):
        return 7 + sum((-2) ** i * sign(x, i) for i in range(n))

    for y in range(1 << n):
        if y.bit_count() % 2 == 0:
            actual = sum(form(y ^ (1 << i)) for i in range(diameter)) - form(y ^ mask)
            assert actual == (diameter - 1) * form(y)
    for eps in (Q(1), Q(1, 2 ** (n + 1))):
        scale = 1 - 2 * eps / (diameter + 1)
        boundary = eps * (diameter - 1) / (diameter + 1)
        errors = [scale * d - (d - eps) for d in range(1, diameter + 1, 2)]
        assert max(errors) == errors[0] == boundary
        assert min(errors) == errors[-1] == -boundary
        assert scale > 0


def correction():
    # For p=2, the first four column coordinates have Gram matrix 2I.
    # No four unit vectors can improve determinant 4 (trace is at most 4).
    coords = [(Q(1), Q(0)), (Q(-1), Q(0)), (Q(0), Q(1)), (Q(0), Q(-1)),
              (Q(3, 5), Q(-4, 5)), (Q(-4, 5), Q(-3, 5)), (Q(0), Q(0))]
    assert all(a * a + b * b <= 1 for a, b in coords)
    eps, delta = Q(1, 2), Q(1, 100)
    n = 6
    odd = [x for x in range(1 << n) if x.bit_count() % 2]
    for j, y in enumerate(x ^ 1 for x in odd):
        a, b = coords[j % len(coords)]
        c = [a / 2, -a / 2, b / 2, -b / 2]
        spare = 2 - sum(map(abs, c))
        assert spare >= 0
        for x in odd:
            u = sign(x, 0) * sign(x, 1) * delta / 2
            v = sign(x, 1) * sign(x, 2) * delta / 2
            residual = a * u + b * v
            signed = [u, -u, v, -v]
            assert sum(e * f for e, f in zip(c, signed, strict=True)) == residual
            # Both signs of every selected column, with spare weight on pair zero.
            terms = []
            for i, z in enumerate(signed):
                for t in (-1, 1):
                    left = delta + t * z
                    right = max(Q(0), t * c[i]) + (spare / 2 if i == 0 else 0)
                    assert min(left, right) >= 0
                    terms.append(left * right)
            target = distance(x, y) - eps
            approx = target - residual
            assert approx >= 0 and len(terms) == 8
            assert approx + sum(terms) == distance(x, y) - (eps - 2 * delta)
            # Add a genuinely affine residual for the quotient version.
            extra = delta * sign(x, 2) / 4 if j % len(coords) >= 4 else Q(0)
            assert abs(residual + extra) <= delta
            assert approx - extra + sum(terms) == target - extra + 2 * delta


def ordinary_rank_control():
    # A nonaffine rank-preserving perturbation. T replaces the coordinate
    # sign at index zero by that sign minus twice delta times a quadratic.
    n = 8
    odd = [x for x in range(1 << n) if x.bit_count() % 2]
    eps, delta = Q(1, 2), Q(1, 8192)
    alpha = 12 * delta  # 4 * delta * sqrt(n + 1)
    g = {x: sign(x, 1) * sign(x, 2) for x in odd}
    assert sum(g.values()) == 0
    assert all(sum(g[x] * sign(x, i) for x in odd) == 0 for i in range(n))
    for y in (x ^ 1 for x in odd):
        mean = Q(n, 2) - eps
        vals = []
        for x in odd:
            exact = distance(x, y) - eps
            perturbed = exact + delta * g[x] * sign(y, 0)
            vals.append(perturbed)
            modified = [sign(x, i) for i in range(n)]
            modified[0] -= 2 * delta * g[x]
            assert mean - sum(modified[i] * sign(y, i) for i in range(n)) / 2 == perturbed
            assert 0 <= perturbed <= exact + alpha * mean
            padded = exact + alpha * mean + alpha * (Q(n, 2) - mean)
            assert padded == distance(x, y) - (eps - alpha * n / 2)
        assert sum(vals) == len(odd) * mean


if __name__ == "__main__":
    for n in range(3, 11):
        shells(n)
    correction()
    ordinary_rank_control()
    print("Shell threshold N=3..10, signed repair N=6, ordinary rank control N=8 passed.")
