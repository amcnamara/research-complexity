"""Exact checks for ordered matches and two observed counts."""
from itertools import product
from math import isqrt
from ranks import coefficients


def cycles(b,s):
    # The opposite counts are represented by the highest rank index reached.
    # All subsets of the blocks at their minimum admissible rank are tested.
    active_sets = set()
    for partners in product(range(-1,s), repeat=b):
        required = [max((j for j in range(s) if partners[(p+j)%b] < j),
                        default=-1) for p in range(b)]
        slots = tuple(i for i in range(b) if required[i] >= 0)
        for sub in range(1,1 << len(slots)):
            active_sets.add(tuple((p,required[p]) for i,p in enumerate(slots) if sub >> i & 1))
    pairs = steps = resets = 0
    for active in active_sets:
        gaps = 0
        variation = 0
        for (p,j),(q,k) in zip(active,active[1:]+active[:1]):
            step = (q-p)%b or b
            assert step+k >= s or step+k <= j
            gaps += step
            variation += abs(j-k)
            resets += k > j
            steps += 1
        assert gaps == b
        for h in range(1,s+1):
            top = sum(j >= s-h for _,j in active)
            assert h*variation <= 2*s*(b+h*top)
            if top*h <= b:
                assert h*variation <= 4*s*b
            pairs += 1
    return len(active_sets),steps,resets,pairs


def screen(s):
    # For two counts within w of each other, each test has probability >=7/8
    # even for the neighboring count. Multiply, or apply the union bound.
    b = 4*s*s
    D = 32*(isqrt(s-1)+1)
    wr = isqrt(b//D)
    low, high = b//2-3*s, b//2-2*s
    checked = 0
    size = 0
    for n,z in ((b,0),(b//4,b//4),(b//2,0),(b//2,b//2-s),(b//64,low-1)):
        for r in range(low,high):
            if not 0 <= r-z <= n:
                continue
            law = coefficients(n,r-z,2*D)
            for guess in range(max(low,r-wr),min(high,r+wr+1)):
                def inside(y):
                    error = 2*D*(z+y)-2*(D-1)*guess-(2*z+n)
                    return error**2 <= 36*b*D
                good = [y for y in range(n+1) if inside(y)]
                size += len(good)
                assert 8*sum(law[y] for y in good) >= 7*(2*D)**n
                assert D*(len(good)-1)**2 <= 36*b
                checked += 1
    return checked,size


if __name__ == "__main__":
    for b,s in ((4,2),(5,3),(6,4)):
        print("blocks, ranks, distinct active lists, steps, increases, bounds",
              b,s,*cycles(b,s))
    for s in (8,12,18,20):
        print("s, tests, accepted counts",s,*screen(s))
