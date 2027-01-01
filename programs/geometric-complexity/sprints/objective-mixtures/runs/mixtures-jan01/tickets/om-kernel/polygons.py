"""Exact fixed-mask checks for the polygon control and its averaging failure."""

from collections import Counter
from itertools import product


def g(h):
    return (h - 1) * (h - 2) // 2


def words(d):
    return list(product(range(2), repeat=d))


def binary(bits):
    return sum(z << j for j, z in enumerate(bits))


def polygon_check():
    comparisons = 0
    for ell in range(1, 6):
        for x, y in product(words(ell), repeat=2):
            a, j = binary(x), binary(y)
            mismatch = sum(u != v for u, v in zip(x, y))
            assert ell * (a - j) ** 2 >= mismatch
            assert a*a - (2*a*j - j*j) == (a - j) ** 2
            comparisons += 1
        for a in range(2**ell - 1):
            # Twice the two adjacent values at the midpoint, then the loss.
            value = 2 * (2*a + 1) * a - 2*a*a
            assert all(2 * (2*a + 1)*j - 2*j*j <= value for j in range(2**ell))
            assert value == 2*(2*a + 1)*(a + 1) - 2*(a + 1)**2
            assert a*a + (a + 1)**2 - value == 1
    print("polygon crossings", comparisons)


def payments(d, ell, r):
    """A column word reduces to fixed hits and its literal pairs on the mask."""
    k = 3*r
    checks = 0
    groups = [slice(i, min(i + ell, d)) for i in range(0, d, ell)]
    for s, t, fixed, pairs in product(range(2), range(2), range(r - d + 1),
                                      product(words(2), repeat=d)):
        def target(x):
            hits = fixed + sum(pairs[i][z] for i, z in enumerate(x))
            return g(s + 1 - t + hits)
        diff = [real - dummy for dummy, real in pairs]
        lin = [diff[i] * (s - t + fixed + sum(pairs[j][0]
               for j in range(d) if i != j)) for i in range(d)]
        for u, v in product(words(d), repeat=2):
            h = [int(a != b) for a, b in zip(u, v)]
            terms = [target(v)]
            for i in range(d):
                terms.append(lin[i] * (u[i] - v[i]) + (2*k-d+1)*h[i])
                for j in range(i):
                    terms.append(diff[i]*diff[j] * (u[i]*u[j] - v[i]*v[j])
                                 + h[i] + h[j])
            assert min(terms) >= 0
            assert sum(terms) == target(u) + 2*k * sum(h)
            residual = [ell * (binary(u[z])-binary(v[z]))**2 - sum(h[z])
                        for z in groups]
            assert min(residual) >= 0
            full = sum(terms) + 2*k * sum(residual)
            assert full == target(u) + 2*k*ell*sum(
                (binary(u[z]) - binary(v[z]))**2 for z in groups)
            checks += 1
    print("word and vertex checks", d, ell, r, checks)


def packed(p, d):
    # One digit of the fixed geometry. The general label count is by hand.
    assert p > d
    E = list(product(range(p), repeat=2))
    r = 1 + p + p*p + 2*d*p + 2
    pin = ("pin",)
    anchor = frozenset([pin] + [("pad", i) for i in range(r-1)])

    def data(e, i, bit):
        a, b = e
        return ("data", i, (b + (i+1)*a) % p, bit)

    def mask(tags):
        assert len(tags) == len(set(tags)) <= r
        return frozenset(tags + [("pad", i) for i in range(r - len(tags))])

    def main(e, z):
        a, b = e
        return mask([("left",), ("slope", a), ("digit", b, a)] +
                    [data(e, i, bit) for i, bit in enumerate(z)])

    def test(e, x):
        a, b = e
        return frozenset([pin, ("right",)] + [("slope", v) for v in range(p) if v != a]
                         + [("digit", v, a) for v in range(p) if v != b]
                         + [data(e, i, 1) for i in range(d) if x[i]])

    def balancing(e, z):
        return [mask([pin, data(e, i, 1-z[i])]) for i in range(d)]

    big = r // 8

    def extra(z):
        return mask([("right",)] + [("extra", i, b) for i, b in enumerate(z)])

    def other_word(x):
        return frozenset([pin, ("left",)] + [("extra", i, 1)
                         for i in range(big) if x[i]])

    # The extra block has its own labels and the opposite marker.
    assert all(g(len(extra(z) & test(e, x))) == 0 and
               g(len(other_word(z) & main(e, x))) == 0
               for e in E for x in words(d) for z in ((0,)*big, (1,)*big))
    assert all(g(len(extra(z) & other_word(x))) == g(sum(i*j for i, j in zip(z, x)))
               for z in words(big) for x in words(big))

    # Simultaneous data reads and zero offsets on every other block.
    reads = 0
    for e, z in product(E, words(d)):
        u = main(e, z)
        others = balancing(e, z) + [anchor]
        for f, x in product(E, words(d)):
            v = test(f, x)
            hits = sum(a*b for a, b in zip(z, x))
            assert g(len(u & v)) == (g(hits) if e == f else 0)
            assert all(g(len(y & v)) == 0 for y in others)
            reads += 1

    def masks(z):
        return ([y for e in E for y in [main(e, z[e])] + balancing(e, z[e])]
                + [extra((0,)*big)] + [mask([pin, ("extra", i, 1)]) for i in range(big)])

    # Freeze every other block. All balancing weights are retained.
    e0 = E[0]
    base = {e: tuple((e[0] + i + e[1]) % 2 for i in range(d)) for e in E}
    arrays = {}
    for z in words(d):
        array = dict(base)
        array[e0] = z
        arrays[z] = masks(array)
    marginals = [Counter(i for a in row for i in a) for row in arrays.values()]
    assert all(m == marginals[0] for m in marginals)
    # The two-state box removes the label discrepancy by a common subtraction.
    total = len(arrays[words(d)[0]])
    for m in marginals:
        for count, endpoint in product(m.values(), range(2)):
            avg = count if endpoint == 0 else total - count
            actual = max(0, 2*count-total) - endpoint*(2*count-total)
            assert avg - min(count, total-count) == actual

    # Common single-bit means in the failing hull, including the empty row.
    count = 0
    for b in words(d-1):
        mix = [(0,) + b] + [(1,) + tuple(int(j == i and not b[i])
                                         for j in range(d-1)) for i in range(d-1)]
        assert [sum(a[i] for a in mix) for i in range(d)] == [d-1] + [1]*(d-1)
        for y in words(d-1):
            v = test(e0, (1,) + y)
            value = sum(g(len(a & v)) for z in mix for a in arrays[z])
            assert value == g(sum(i*j for i, j in zip(b, y)))
            count += 1
    for b in words(big-1):
        mix = [(0,) + b] + [(1,) + tuple(int(j == i and not b[i])
                                         for j in range(big-1)) for i in range(big-1)]
        assert [sum(a[i] for a in mix) for i in range(big)] == [big-1] + [1]*(big-1)
        for y in words(big-1):
            v = other_word((1,) + y)
            assert sum(g(len(extra(z) & v)) for z in mix) == g(sum(i*j for i, j in zip(b, y)))
    print("blocks, bits, word readings, failed-hull entries", len(E), d, reads, count,
          "extra bits", big, "extra failed-hull entries", 4**(big-1))


if __name__ == "__main__":
    polygon_check()
    payments(2, 2, 4)
    payments(3, 2, 5)
    packed(3, 2)
    packed(5, 3)
    packed(5, 4)
