"""Exhaustive controls for tight guards and their outer OR."""
from collections import Counter
from itertools import combinations
from math import comb

from quota import bits, subsets, alternatives, accepts


def rows(m, q):
    assert m <= q*q  # slopes with a full batch of constants first
    return [sum(1 << j for j in range(m) if ((j//q)*x+j%q) % q == y)
            for x in range(q) for y in range(q)]


def shapes(m, q, radius):
    row = rows(m, q)
    assert max(s.bit_count() for s in row) <= (m+q-1)//q
    proj = [tuple((s & x).bit_count() for s in row) for x in range(1 << m)]
    stats = Counter()
    for s in set(row):
        for take in range(s.bit_count()+2):
            for x in [0, *subsets(s)]:
                assert accepts(alternatives(s, take), x) == (x.bit_count() >= take)
                stats["count"] += 1
    # Take a word X and all permitted sets of extra positions. To test
    # every nonempty set of deletions it is enough to test singletons.
    cube = (1 << m)-1
    for x in range(1 << m):
        profile = proj[x]
        p = x.bit_count()
        assert all(sum(profile[i:i+q]) == p for i in range(0, q*q, q))
        for size in range(radius+1):
            for added in combinations(bits(cube ^ x), size):
                z = sum(added)
                y = x | z
                assert all(a <= b for a, b in zip(profile, proj[y]))
                for v in bits(x):
                    loss = y ^ v
                    assert any(s & v and not s & z for s in row)
                    assert not all(a <= b for a, b in zip(profile, proj[loss]))
                    stats["rejected"] += 1
                    if size:
                        new = sum(list(bits(loss))[:p])
                        assert new.bit_count() == p and proj[new] != profile
                        assert all(a <= b for a, b in zip(proj[new], proj[loss]))
                        stats["reselected"] += 1
    return proj, stats


def slices(m, q, proj, k):
    # Exact valid field images at degree below two, using a prime m.
    images = {sum(1 << ((a*i+b) % m) for i in range(1, k+1))
              for a in range(1, m) for b in range(m)}
    assert all(w.bit_count() == k for w in images)
    layers = [set() for _ in range(m+1)]
    for x, a in enumerate(proj):
        layers[x.bit_count()].add(a)
    count = Counter()
    for x, a in enumerate(proj):
        p = x.bit_count()
        seed = any(x & w == w for w in images)
        if seed:
            count["true"] += 1
        tight = [b for b in layers[p] if all(i <= j for i, j in zip(b, a))]
        assert tight == [a]
        for start in range(m+1):
            passed = any(all(i <= j for i, j in zip(b, a)) for b in layers[start])
            assert passed == (p >= start)
            for length in range(1, 4):
                clip = p >= start+length or (p >= start and seed)
                guarded = passed and clip
                assert guarded == clip
                count["clip"] += 1
    for d in range(1, 4):
        for p in range(k+d, m+1):
            # Shared (p-d)-sets containing one fixed image.
            assert (comb(m-k, p-k)*comb(p-k, d)
                    == comb(m-k, p-k-d)*comb(m-p+d, d))
            count["packing"] += 1
    return count


def sharp_failure():
    # q=2, two additions colliding with the first bit on different rows.
    r = rows(4, 2)
    z = 2**2+2**3
    assert all((s & z).bit_count() >= (s & 1).bit_count() for s in r)


if __name__ == "__main__":
    sharp_failure()
    for m, q, radius, k in [(7, 3, 2, 4), (11, 5, 3, 5)]:
        proj, stats = shapes(m, q, radius)
        print(m, q, radius, stats, slices(m, q, proj, k))
