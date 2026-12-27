"""A finite disjointness test and integer size tests for the summary ceiling."""

from itertools import product
from math import isqrt


def selected_positions(choices, q, width):
    return [(i*q+a)*width for i, a in enumerate(choices)]


def toy():
    # Scaled distances and headers, independent of the large-n formulas.
    N, width, groups, B, C, H = 24, 4, 2, 16, 4, 2
    q = N//(groups*width)
    full = (1 << N)-1
    centers = (0, full)
    planted = 1 | (1 << 12)
    yes = set(centers) | {planted, full ^ planted}
    j = groups*width
    assert N > 2*j and len(yes) == 1 << H and j >= H+C+1
    sets = []
    used = set()
    for choices in product(range(q), repeat=groups):
        starts = selected_positions(choices, q, width)
        mask = sum(15 << s for s in starts)
        transitions = ((mask ^ (mask >> 1)) & (full >> 1)).bit_count()
        assert mask.bit_count() == j and transitions <= 2*groups
        for header in product(range(1, 4), repeat=groups):
            hits = set(yes)
            for x in centers:
                words = {x ^ sum((a + 4*v) << s for a, v, s in zip(header, free, starts))
                         for free in product(range(4), repeat=groups)}
                assert all((x ^ y) & ~mask == 0 for y in words)
                assert len(words) == 1 << (j-C)
                assert not used.intersection(words)
                used |= words
                hits |= words
            sets.append((hits, mask))

    shift = N-B
    blocked = {x >> shift for x in used | set(centers)}
    fresh = iter(sorted(set(range(1 << B))-blocked))
    assert len(sets) == q**groups * 3**groups
    seen_no = set()
    least = 1 << N
    for hits, mask in sets:
        prefix = next(fresh) << shift
        hits.update(prefix+x for x in range(1 << shift))
        assert len(hits) >= 1 << (N-B)
        assert yes <= hits and not seen_no.intersection(hits-yes)
        seen_no |= hits-yes
        for x in centers:
            count = sum((y ^ x) & ~mask == 0 for y in hits-yes)
            least = min(least, count)
            assert count >= 1 << (j-C-1)
    assert least == 15
    print("toy components", len(sets), "least local NO count", least)


def actual():
    for n in (64, 128, 256, 512, 1024, 2048, 4096):
        N, S = 2**n, (1 << 21)*n**3
        assert 64*n*S <= N
        f = S.bit_length()-1
        r = S//(64*n*n)
        K = r*(r.bit_length()-1)
        k = 16*(K*n//32)
        H = (2*f+6)*S+f+2
        e = isqrt(2*n*k)+1
        b = 11*e
        u, v = (2*N)//b, N//k
        B = 146*n+322*n*u+328*n*v+2*b*v
        C = B*(H+k)//(N-B)
        R = C//(30*n)
        assert 0 < R <= k
        width = (H+C+R)//R
        j = R*width
        q = N//j
        assert H+C+1 <= j <= H+k+C
        assert 2*j < N//n-K+1 and q >= 2
        assert 30*n <= C//R and (C+R-1)//R <= width
        # Prefix count for all zones, plus one fresh prefix per component.
        assert 1+max(n*K+n*R+j, n*R+C) <= B < N
        lower = C-1+R*(q.bit_length()-1)
        upper = C+1+(R+1)*(1+N*(H+C+k)).bit_length()
        assert lower <= upper
        print("n", n, "floor(10000 log2 factor / C) bounds",
              10000*lower//C, 10000*upper//C)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require Python assertions")
    toy()
    actual()
