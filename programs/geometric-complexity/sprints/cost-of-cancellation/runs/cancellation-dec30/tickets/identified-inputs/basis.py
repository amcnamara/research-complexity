"""Small exact rank, shattering and clique checks. No floating point or solvers."""
from itertools import combinations
from math import comb, gcd, isqrt


def greedy(words, n):
    # Integer elimination of evaluation columns, degree then numeric bit mask.
    pivots = {}
    for support in sorted(range(1 << n), key=int.bit_count):
        v = [int(w & support == support) for w in words]
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivots:
                pivots[i] = (support, v)
                break
            _, u = pivots[i]
            v = [u[i]*a-v[i]*b for a, b in zip(v, u, strict=True)]
            g = gcd(*v)
            if g > 1:
                v = [x//g for x in v]
    return {support for support, _ in pivots.values()}


def capacity(k):
    r = (isqrt(8*k+1)-1)//2
    t = k-r*(r+1)//2
    return (1 << r) + ((1 << (t-1)) if t else 0)


def verify(words, n):
    basis = greedy(words, n)
    assert len(basis) == len(words) and 0 in basis
    for mask in basis:
        assert len({x & mask for x in words}) == 2**mask.bit_count()
        assert all(mask ^ (1 << j) in basis for j in range(n) if mask >> j & 1)
    v = sum(m.bit_count() == 1 for m in basis)
    e = sum(m.bit_count() == 2 for m in basis)
    s = max(m.bit_count() for m in basis)
    d = isqrt(2*e)
    assert len(words) <= 1 + v*sum(comb(d, i) for i in range(s))
    assert len(words) <= capacity(v+e)
    return v+e


def main():
    families = 0
    for n in (1, 2, 3):
        maxima = {}
        for j in range(1, 2**n+1):
            for words in combinations(range(2**n), j):
                k = verify(words, n)
                maxima[k] = max(maxima.get(k, 0), j)
                families += 1
        assert maxima == {k: capacity(k) for k in range(n*(n+1)//2+1)}
    layers = 0
    for n in range(4, 8):
        for w in range(n+1):
            verify([x for x in range(2**n) if x.bit_count() == w], n)
            layers += 1
        for k in range(n*(n+1)//2+1):
            assert verify(range(capacity(k)), n) == k
    # With no feasibility condition, opposite signed hinge copies have false gradients.
    for t in (-2, 0, 3):
        assert max(t, 0)-max(0, t) == 0
    print(f"{families} nonempty binary families through n=3, {layers} layers, "
          "all rank thresholds for n=4..7")


def parity_and_stars():
    # Parity has a degree-three greedy basis on seven bits, but the
    # complete projection does not contain a one-selector row of all prefixes.
    words = [x for x in range(128) if x.bit_count() % 2 == 0]
    assert greedy(words, 7) == {x for x in range(128) if x.bit_count() <= 3}
    assert all({x & 3 for x in words if x >> 2 == y} != set(range(4)) for y in range(32))
    projected = {x for x in range(128) for z in range(4)
                 if (x.bit_count() - 2*z)**2 == 0}
    assert projected == set(words)
    # All nonempty downsets on four bits. Use one selector for each
    # extension and verify all required payload subsets with no other ones.
    heads = stars = 0
    for bits in range(1, 2**16, 2):
        family = {i for i in range(16) if bits >> i & 1}
        if any((x ^ b) not in family for x in family for b in (1, 2, 4, 8) if x & b):
            continue
        heads += 1
        counts = [sum(x.bit_count() == i for x in family) for i in range(5)]
        for i in range(4):
            most = 0
            for x in family:
                if x.bit_count() != i:
                    continue
                ext = [b for b in (1, 2, 4, 8) if not x & b and (x | b) in family]
                if ext:
                    stars += 1
                most = max(most, len(ext))
                assert all((z | b) in family for b in ext for z in range(16) if z & x == z)
            assert (i+1)*counts[i+1] <= most*counts[i]
    print(f"Parity projection, {heads} nonempty downsets, {stars} nonempty stars")


if __name__ == "__main__":
    main()
    parity_and_stars()
