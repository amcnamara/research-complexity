"""Integer checks for the count, the Gram identities and the strict offset test."""

from itertools import product
from math import comb


def cube(n):
    m = 1 << n
    signs = [[1] + [1-2*((x >> i) & 1) for i in range(n)] for x in range(m)]
    for x, y in product(range(m), repeat=2):
        # All ordered unequal pairs occur in some oriented dictator cut.
        assert (x != y) == any(a != b for a, b in zip(signs[x], signs[y]))
    for cut in range(1, (1 << m)-1):
        yes = [x for x in range(m) if (cut >> x) & 1]
        no = [x for x in range(m) if x not in yes]
        k = len(yes)
        deviation = trace = 0
        for i, j in product(range(n+1), repeat=2):
            a = sum(signs[x][i]*signs[x][j] for x in yes)
            b = sum(signs[y][i]*signs[y][j] for y in no)
            assert a + b == m*(i == j)
            trace += a*b
            deviation += (a-k*(i == j))**2
        # Integer scaling of ||Q-rho I||_F^2 and tr Q(I-Q).
        assert deviation <= 2*k*(m-k)
        assert trace == (n+1)*k*(m-k) - deviation
        direct = 0
        for x, y in product(yes, no):
            v = sum(a*b for a, b in zip(signs[x], signs[y]))
            assert v == n+1-2*(x ^ y).bit_count()
            direct += v*v
        assert trace == direct
    print(f"N={n}: {2**m - 2} nonconstant predicates, sign identities passed")


def trace_count(n):
    m, w = 2**n, 2**(n//3-3)
    k = n+1+w
    upper_bits = k*k*((24*(w+1)-1).bit_length()+n+k+w+1)
    assert k <= 2*w
    assert upper_bits <= 20*w**3 and 20*w**3 < m//16


def tensor_checks():
    tested = 0
    for p in [*range(1, 66), 127, 128, 129, 4095]:
        for a, b in [(1, 4), (3, 13), (1, 8), (1, 16), (1, 1024)]:
            k = (32*a*a*p + b*b-1)//(b*b)
            d = comb(p+k-1, k)
            # t/epsilon <= alpha*(2d)^(1/(2k)), alpha=a/b.
            assert 2*d*a**(2*k) < b**(2*k)
            assert (3*a*a*(p+k-1))*32 <= 9*k*b*b
            if 32*a*a*p <= b*b:
                assert k == 1 and d == p
            else:
                assert k*b*b <= 64*a*a*p
            tested += 1
    print(f"{tested} exact tensor inequalities passed")


if __name__ == "__main__":
    for n in (1, 2, 3):
        cube(n)
    for n in range(30, 1025):
        trace_count(n)
    print("Sign-count bit bound checked through N=1024")
    tensor_checks()
