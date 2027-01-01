"""Check basis information and the full block family sizes."""
from itertools import product, combinations
from math import isqrt

from retention import rank


def small():
    # Two blocks of two signs. Quotient coordinates are the constant
    # and the two degree-two characters, scaled by four.
    cells = [(i, j) for i in range(2) for j in range(4)]
    qrows = [(1, (1 if j in (0, 3) else -1)*(1-i),
                (1 if j in (0, 3) else -1)*i) for i, j in cells]
    words = list(product(range(4), repeat=2))
    family = list(combinations(range(8), 1)) + list(combinations(range(8), 2))

    def add(rows, labels):
        return tuple(sum(rows[i][k] for i in labels) for k in range(3))

    good = 0
    for B in combinations(family, 3):
        if rank([add(qrows, f) for f in B]) < 3:
            continue
        good += 1
        cols = [tuple(int(i in f) for f in B) for i in range(8)]
        keep = next(indices for indices in combinations(range(8), 3)
                    if rank([cols[i] for i in indices]) == 3)
        signatures = set()
        for word in words:
            e = tuple(int(word[i] == j) for i, j in cells)
            values = tuple(sum(e[i] for i in f) for f in B)
            active = tuple(i for i, value in enumerate(values) if value)
            count_bits = tuple(values[i] - 1 for i in active)
            assert set(count_bits) <= {0, 1}
            sig = (active, count_bits, tuple(e[i] for i in range(8) if i not in keep))
            assert sig not in signatures
            signatures.add(sig)
    print("all independent choices", good, "words per choice", len(words))


def growing():
    for s in range(4, 101):
        u = 4**s
        d = s + s.bit_length() - 2
        q = 2**d
        n = u // d
        N = n*q
        t = N - n*(d+1)
        assert 4*q >= s*isqrt(u) and 2*q <= s*isqrt(u)
        assert N*(N+1)//2 <= u**3 and u*u + N <= u**3
        # k <= sqrt(u), r_max + 1 >= t(t+1)/(N+k).
        lower = t*(t+1)//(N+isqrt(u)) - 1
        assert N-lower <= 5*u
        # Upper h_2(1/q) <= (d+2)/q.
        if s >= 12:
            assert (n*d - 2*n)*q - (N-lower)*(d+2) >= u*q//2
    print("sizes and entropy bounds through s = 100")


if __name__ == "__main__":
    small()
    growing()
