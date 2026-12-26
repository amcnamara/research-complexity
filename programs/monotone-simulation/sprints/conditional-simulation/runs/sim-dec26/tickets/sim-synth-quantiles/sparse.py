"""Local comparisons on binary tables. No input graph or decision routine."""
from itertools import product, combinations
from math import comb
from random import Random


def column_masks(h):
    # Each flag occurs in exactly one cyclic selection and in every
    # dense selection except the one dropping its own row.
    return [(1 << ((j-i) % h), ((1 << h)-1) ^ (1 << i))
            for i, j in product(range(h), repeat=2)]


def checks():
    tests = tight = 0
    for h in (4, 5, 6, 7, 8):
        flags = column_masks(h)
        for r in range(1, min(4,h//2)+1):
            for edges in combinations(flags, r):
                yes_any = 0
                no_all = (1 << h)-1
                for a,b in edges:
                    yes_any |= a
                    no_all &= b
                assert yes_any.bit_count() <= r
                assert h-no_all.bit_count() <= r
                tight += yes_any.bit_count() == h-no_all.bit_count() == r
                tests += 1
        # With h statistics or one sum of h-input ORs the conclusion fails.
        for a in range(h):
            for b in range(h):
                x = [sum((flags[i*h+j][0] >> a) & 1 for j in range(h)) for i in range(h)]
                y = [sum((flags[i*h+j][1] >> b) & 1 for j in range(h)) for i in range(h)]
                assert x[b] > y[b]
                assert sum(z>0 for z in x) > sum(z>0 for z in y)
    print("support bounds, both tight", tests, tight)


def simultaneous():
    rng = Random(401)
    cases = 0
    for r,b in product((1,2,3),(1,2,3,4)):
        h = 2*b*r
        flags = column_masks(h)
        for _ in range(32):
            good = set(range(h))
            for _ in range(b):
                scores = [[0]*h for _ in range(2)]
                scale = 0
                for _ in range(14):
                    w = rng.randrange(1,100)
                    scale += w
                    data = rng.sample(flags, r)
                    threshold = rng.randint(1,r)
                    for side,z in product(range(2),range(h)):
                        if sum((a[side] >> z) & 1 for a in data) >= threshold:
                            scores[side][z] += w
                x,y = scores
                assert sum(x) + h*scale - sum(y) <= 2*r*scale
                good.intersection_update(z for z in range(h) if x[z] <= y[z])
            assert good
            cases += 1
    print("simultaneous weighted columns", cases)


def clips():
    total = 0
    for n in range(1, 16):
        for d in range(1,n+1):
            for left in range(-d,n+2):
                for w in range(n-d+1):
                    # The yes at w and no at w+d agree even at sentinel values.
                    assert (w >= left) == (w+d >= left+d)
                    for earlier in (0,1,2):
                        for later in range(earlier,3):
                            # Choose a wholly unrelated threshold if the rank rises.
                            z = n+1 if later > earlier else left
                            assert 2*earlier + int(w >= left) <= 2*later + int(w+d >= z+d)
                            total += 1
    print("clips with ties and changes", total)


def sizes():
    tests = 0
    for v in (2**i+j for i in range(16, 25) for j in (0, 1, 31)):
        n = comb(v,2)
        k = (v+1)//2
        for h in (4,8,11,16,31,48,57,109,133):
            if h*h > v//128:
                continue
            a,t = v//64,v//(64*h*h)
            core = k-h-1+a+t*h*h
            assert a*t*8192*h*h >= n
            assert core + v//3 + v//10 <= v
            assert 200*comb(v//10,2) >= n
            assert n <= 3*(comb(k-h-1,2)+comb(v//3,2))
            assert 3*(comb(core,2)+comb(v//3,2)+comb(v//10,2)) <= 2*n
            tests += 1
    print("central capacity tests", tests)


if __name__ == "__main__":
    checks()
    simultaneous()
    clips()
    sizes()
