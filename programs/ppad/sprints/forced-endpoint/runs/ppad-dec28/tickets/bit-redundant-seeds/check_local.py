"""Small cases of reconstruction from light labels and the sampling limit."""
from collections import Counter
from itertools import product, permutations
from functools import reduce
from operator import xor

def others(z, arrows):
    pts = [z]
    for h in arrows:
        pts += [x ^ h for x in pts]
    return pts[1:]

def pin_test():
    total = 0
    # All pullbacks of one binary table on two pins with three directions.
    for base in range(4):
        for h in product(range(4), repeat=3):
            pts = others(base,h)
            for table in range(16):
                bit = lambda p: table >> p & 1
                assert reduce(xor, map(bit,pts)) == bit(base)
                total += 1
    return total

def partial():
    # Width five. An erased label and one more forbidden per reconstruction.
    # Test all four settings of two shared bits. The forbidden label is
    # allowed to depend on a changed private position. Check that a lone
    # corruption at any available label would fail agreement.
    labels = range(32)
    erased = 0
    resp = lambda z,x: ((x & 3) & (z & 3)).bit_count() % 2 ^ ((z >> 3) & 1)
    tests = 0
    for z in labels:
        pats = [others(z, h) for h in product(labels,repeat=2)]
        light = [p for p in pats if erased not in p]
        for i in labels:
            if i == erased:
                continue
            p = next(p for p in light if i not in p)
            for x in range(4):
                ans = reduce(xor,(resp(a,x) for a in p))
                assert ans == resp(z,x)
                tests += 1
        for i in labels:
            if i != erased:
                # Two light recipes see different parities of occurrences of i.
                assert {p.count(i) % 2 for p in light} == {0,1}
    return tests

def transcripts(m):
    even, odd = Counter(), Counter()
    for perm in permutations(range(m)):
        parity = sum(x>y for i,x in enumerate(perm) for y in perm[i+1:]) % 2
        def ask(z):
            return sum(((z >> i)&1) << j for j,i in enumerate(perm))
        for z in range(1<<m):
            a = ask(z)
            b = ask((7*a + z + 1) % (1<<m))
            (odd if parity else even)[z,a,b] += 1
    assert even == odd and 4 < m
    return sum(odd.values()) + sum(even.values())

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("pin tests",pin_test(),"avoidance",partial(),
          "transcripts",sum(transcripts(m) for m in (5,6)))
