"""Independent checks of conditional reflections and the boundary budget."""
from fractions import Fraction as F
from math import comb


def check_reflection(size, weights):
    total = sum(weights)
    v = 1 / sum(F(total, w) for w in weights)
    sign = (1, -1, -1, 1)
    res = tuple(v * t * total / w for t, w in zip(sign, weights))
    quad = refl = anti = miss = 0
    for a in range(size+1):
        for b in range(size+1):
            freq = {}
            center = None
            for j in range(max(0, a+b-size), min(a, b)+1):
                cells = (size-a-b+j, b-j, a-j, j)
                count = comb(size, a)*comb(a, j)*comb(size-a, b-j)
                for w, n in zip(weights, cells):
                    count *= w**n
                freq[j] = count
                value = j - sum(t*r for t, r in zip(cells, res))
                if center is None:
                    center = value
                assert value == center
                quad += count*(j-center)**2
            k = round(2*center)
            length = sum(freq.values())
            lo = 0
            for j, count in freq.items():
                common = min(count, freq.get(k-j, 0))
                refl += common*(2*j-k)**2
                miss += count - common
                # Intersect forward intervals with the reflected intervals.
                hi = length
                for z, wt in freq.items():
                    anti += max(0, min(lo+count, hi)-max(lo, hi-wt))*(j-z)**2
                    hi -= wt
                lo += count
    denom = size * total**size
    assert quad == v*denom
    assert 0 <= refl <= anti <= 4*quad
    print(size, weights, "miss, reflection/optimum bound, antithetic/bound",
          float(F(miss, total**size)), float(refl/(4*quad)), float(anti/(4*quad)))


def boundary(n):
    odds = n-3
    mass = [comb(2, j)*comb(n-2, 2-j)*odds**j for j in range(3)]
    exact = F(mass[1], sum(mass))
    assert exact == F(4, 7) + F(4*(n-3), 7*sum(mass))
    # Pick the sole 11 position. The remaining 01 and 10 sites are distinct.
    assert n*(n-1)*(n-2) == n*2*comb(n-1, 2)
    print(n, "zero-budget TV", float(1-exact))


if __name__ == "__main__":
    for size in (3, 7, 16, 33):
        for weights in ((1, 2, 3, 5), (1, 1, 1, 5), (9, 1, 1, 9)):
            check_reflection(size, weights)
    for n in (4, 17, 1024, 2**120):
        boundary(n)
