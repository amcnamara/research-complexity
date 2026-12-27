"""Finite checks for one-way testing of a proposed binary linear restriction."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import log2


def dot(a, b):
    return (a & b).bit_count() % 2


def restriction(row, space):
    return tuple(dot(row, v) for v in space)


PLANES = [tuple(v for v in range(8) if not dot(v, normal))
          for normal in range(1, 8)]


def check_fibers():
    # A toy population of three output rows. Two independent row constraints
    # each cost one bit. The same balanced coloring governs both.
    count = 0
    for color in combinations(range(8), 4):
        domain = list(product(color, set(range(8)) - set(color), range(8)))
        assert len(domain) == 128
        obs = [[tuple(restriction(row, plane) for row in matrix)
                for matrix in domain] for plane in PLANES]
        for view in obs:
            sizes = Counter(view)
            assert max(sizes.values()) <= 8
            first = sum(F(n, 128)**2 for n in sizes.values())
            assert first <= F(1, 16)
            for other in obs:
                if view is other:
                    continue
                assert len(set(zip(view, other))) == len(domain)
                second = sum(F(n, 128) / n for n in sizes.values())
                assert second == F(len(sizes), 128) <= F(1, 2)
                count += 1
    print(count, "colored populations and ordered pairs of planes")


def check_protocol():
    # By translation take the proposal to be zero. Check all input
    # differences, all first projections, and all binary public label tables.
    spaces = PLANES + [(0, v) for v in range(1, 8)]
    count = 0
    for space in spaces:
        extensions = [x for x in range(8) if not any(restriction(x, space))]
        assert len(space) * len(extensions) == 8
        hits = [sum(any(((table >> x) ^ (table >> z)) & 1 == 0
                        for z in extensions) for table in range(256))
                for x in range(8)]
        for a, b in product(range(8), repeat=2):
            truth = a in extensions and b in extensions
            p = F(sum(hits[x] for x in (0, a, b, a ^ b)), 1024)
            if truth:
                assert p == 1
            else:
                assert p <= 1 - F(1, 2) ** (1 + len(extensions))
            count += 1
    print(count, "restriction comparisons with all 1024 public tapes each")


def check_rates():
    # Numerical illustration only. The proof uses no floating-point steps.
    for n in (4096, 8192, 16384):
        d, k, loss = 10*n**3, n**4, n**2
        for ell in (2, 8, 50, d//2, d, 2*d, (k-1)*d, k*d):
            e = 2.0**(-ell) if ell < 1024 else 0.0
            def term(bits):
                # Avoid evaluating the extremely small collision probability.
                u = min(bits, ell)
                extra = 2.0**(-abs(bits-ell)) if abs(bits-ell) < 1024 else 0.0
                return (1-e) * (u - log2(1+extra)) - 1
            lower = term(d-loss) + term((k-1)*d-loss)
            scale = min(d, ell) + min((k-1)*d, ell)
            upper = min(k*d, min(d, ell+1) + ell+1)
            assert lower <= scale <= upper <= scale + 2
    print("24 scale comparisons, including both transitions")


if __name__ == "__main__":
    check_fibers()
    check_protocol()
    check_rates()
