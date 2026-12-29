"""Finite checks of the two colour fibers and the majority counting inequality."""
from itertools import product, combinations
from math import comb


def fiber(m, b, observations):
    return [x for x in range(1 << m) if x.bit_count() % 2 == b and
            all((x >> j) & 1 == v for j, v in observations)]


def parity_fibers():
    tested = 0
    for n in range(2, 8):
        for k in range(n):
            for positions in combinations(range(n), k):
                for reply in product((0, 1), repeat=k):
                    obs = list(zip(positions, reply))
                    for b in (0, 1):
                        assert len(fiber(n, b, obs)) == 1 << (n-1-k)
                        tested += 1
    print("Clock fibers", tested)


def direct():
    # Test all distributions of the d paid digits among roles.
    for a in range(1, 9):
        for L in range(1, 1 << a):
            d = a-(L.bit_length()-1)
            assert 1 << (a-d) <= L < 1 << (a-d+1)
            for first in range(d+1):
                for second in range(d+1-first):
                    third = d-first-second
                    sizes = [1 << (a-s) for s in (first, second, third)]
                    # No common colour observation. Cover one whole role per colour.
                    assert 2*min(sizes) > L
                    if third:
                        # Spend one observation on the compact common colour.
                        assert min(sizes[0], sizes[1], 2*sizes[2]) > L
    print("Direct list thresholds through dimension 8")


def latent():
    M = 4
    candidates = list(product(range(3), range(M)))
    count = 0
    for L in range(1, M):
        for guesses in combinations(candidates, L):
            u, v, w = [sum(i == role for i, _ in guesses) for role in range(3)]
            hits = sum(sum((i, x[i]) in guesses for i in range(3)) >= 2
                       for x in product(range(M), repeat=3))
            assert hits == M*(u*v+u*w+v*w)-2*u*v*w <= M*(L*L//3)
            count += 1
    assert count == sum(comb(3*M, i) for i in range(1, M))
    print("Two-hit lists", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parity_fibers()
    direct()
    latent()
