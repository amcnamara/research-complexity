"""One common admissible set, distinct margins, and exact column restoration."""
from fractions import Fraction as Q


def h(x, y):
    return (x ^ y).bit_count()


def bits(x):
    return tuple((x >> j) & 1 for j in range(5))


def euclidean_square(w):
    return sum(a*a for a in w)


def check():
    Y = (0, 30)
    X = [x for x in range(32) if x not in Y]
    odd = [x for x in X if x.bit_count() % 2]
    D = odd + [3, 12]
    assert len(odd) == 16 and len(D) == 18 and set(D) < set(X)
    # The coordinates 1 and the five bit signs are orthogonal on odd words.
    cols = list(zip(*[(1,)+tuple(1-2*b for b in bits(x)) for x in odd]))
    for i, a in enumerate(cols):
        for j, b in enumerate(cols):
            assert sum(u*v for u, v in zip(a, b)) == 16*(i == j)

    def mu(z):
        return [Q(6-2*h(x, z), 16) for x in odd] + [Q(0)]*2

    def apply(coeff, fun):
        return tuple(sum(a*b for a, b in zip(coeff, col))
                     for col in zip(*(fun(x) for x in D)))

    for z in range(32):
        w = mu(z)
        assert sum(w) == 1 and euclidean_square(w) == Q(3, 8)
        assert apply(w, bits) == bits(z)

    restored = 0
    for power in (2, 20, 257, 2048):
        shifts = {0: Q(1, 2), 30: Q(1, 2**power)}
        common = min(shifts.values())

        def f(x):
            return tuple(h(x, y)-shifts[y] for y in Y)

        for x in X:
            assert min(f(x)) >= 0
            assert apply(mu(x), f) == f(x)
        for y in Y:
            p = shifts[y]
            coeff = [(1-p)*a + p*b for a, b in zip(mu(y), mu(y ^ 1))]
            v = apply(coeff, bits)
            assert sum(coeff) == 1 and euclidean_square(coeff) <= Q(3, 8)
            assert min(coeff) < 0 and min(v) >= 0 and max(v) <= 1
            assert min(apply(coeff, f)) == 0
            assert sum(abs(a-b) for a, b in zip(v, bits(y))) == p
            if y == 30:
                assert common == p < Q(1, 2)
        # The selected rows are added separately after choosing the common shift.
        for x in X:
            left = ([Q(0)]*3 if x in D else list(apply(mu(x), f)) + [Q(1)])
            left += [Q(x == d) for d in D]
            for y in Y:
                right = [Q(y == z) for z in Y] + [shifts[y]-common]
                right += [h(d, y)-common for d in D]
                assert min(left) >= 0 and min(right) >= 0
                assert sum(a*b for a, b in zip(left, right)) == h(x, y)-common
                restored += 1
    # A separate constant-distance table has zero rank at the endpoint.
    assert {h(x, y)-1 for x in (1, 2) for y in (0, 3)} == {0}
    print("represented words, endpoint witnesses, exact table entries", 32, 8, restored)


if __name__ == "__main__":
    check()
