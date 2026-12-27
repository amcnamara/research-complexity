"""Finite rounding, receipt and seam diagnostics. All sizes use integer arithmetic."""
from itertools import product


def passes(n, b):
    return n > 0 and min(b, n-b) >= max(1, (n+1)//2-n//n.bit_length())


def reverse():
    cases = 0
    for n in range(1, 1025):
        ranks = set()
        v = 0
        while v < n:
            ranks.add(v)
            v = v+v+1
        for left in range(n+1):
            right = n-left
            unmatched = abs(left-right)
            odds = len(range(1, unmatched+1, 2))
            assert passes(n, left) == (min(left, right) > 0 and odds*len(ranks) <= n)
            cases += 1
    print("reverse counts", cases)


def patches():
    tests = 0
    # Count all wraparound origins explicitly for small dimensions.
    for d, w in ((2, 21), (4, 7), (6, 4), (8, 3)):
        seam = sum(w-1 in x for x in product(range(w), repeat=d))
        assert seam == w**d-(w-1)**d <= d*w**(d-1)
    for d in (2, 4, 8, 32, 128):
        for B in (8*d, 10**16, 2**1000):
            answers = []
            for j in range(1, 50):
                w = 2**j
                m = w**d
                n = 2*B*m
                assert n.bit_length() == d*j+(2*B).bit_length()
                worst = B*(m-d*w**(d-1))
                assert passes(n, worst) == (d*n.bit_length() <= 2*w)
                answers.append(passes(n, worst))
                tests += 1
            assert answers == sorted(answers) and not answers[0] and answers[-1]
    print("seam price tests", tests)


def intact(R, c, t):
    assert t % R == c % R == 0
    h = 2**t-(c+t)//R
    assert h >= 1
    r = 2**(R*h)
    m = r*2**t
    C = 2**c
    n = m*C-2
    b = m*C//2-(C//R)*r
    assert n.bit_length() == R*2**t == R*h+t+c
    assert passes(n, b) and not passes(n, b-1)
    assert not passes(n+2, b) and not passes(n+1, b)
    assert n//n.bit_length() == r*C//R-1
    assert m == (h+1)*r+(c//R-1)*r+t*r//R
    return h, r, m, C, b


def receipts():
    # Scaled geometry and role counts, without materializing the enormous
    # alphabet, transition rotations or the degree-three sites.
    total = faults = 0
    for R, c, t in ((2, 24, 4), (4, 52, 4), (4, 48, 4)):
        h, r, m, C, b = intact(R, c, t)
        # Assign the first r sites to the dummy terminals. The forest
        # overlays all other fields, including time and filler roles.
        dummy = list(range(r))
        others = iter(range(r, m))
        spines = []
        for _ in dummy:
            for j in range(t):
                layer = [next(others) for _ in range(2**j)]
                spines.append(layer[0])
        assert not list(others) and len(spines) == r*t
        time = list(range((h+1)*r))
        slots1 = [(end, i) for end in dummy for i in range(c//R-1)]
        slots2 = list(zip(*[iter(spines)]*R))
        paid = list(range(len(time), m))
        assert len(paid) == len(slots1)+len(slots2)
        assert len(set(slots1)) == len(slots1)
        assert {v for group in slots2 for v in group} == set(spines)
        assert len(set(time+paid)) == m
        # Lose an ordinary terminal's votes while claiming the savings
        # from two computation roots per failure. Test R=2 separately,
        # where terminals have zero allowance and are unsuitable.
        if R >= 4:
            for d in range(1, min(r, 25)+1):
                for garbage in (0, 1, d, m):
                    assert not passes(C*m-4*d+garbage, b-d*(C//2-C//R))
                    faults += 1
        total += m
    print("receipt sites", total, "damage checks", faults)


def rounding():
    cases = 0
    for R, c, t0 in ((2, 24, 4), (4, 48, 4), (8, 320, 8)):
        for t in range(t0, 13, R):
            intact(R, c, t)
            cases += 1
    # Symbolic bit lengths of the output, including sparse gaps.
    queries = 0
    for D in (1, 2, 6):
        R, c = 2, 24
        for J in range(1, 201):
            t = 4
            v = 2*J+3+(J+2)**D
            while 2**(R*2**t-c) < 6*(v+1)**2:
                t += R
            _, _, m, C, _ = intact(R, c, t)
            assert m >= 6*(v+1)**2
            if t > 4:
                assert C*m < (6*C*(v+1)**2)**(2**R)
            queries += 1
    print("intact sizes", cases, "query bounds", queries)


if __name__ == "__main__":
    reverse()
    patches()
    receipts()
    rounding()
