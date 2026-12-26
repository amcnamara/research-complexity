"""Small exact checks for the rank, product and support comparisons. Python 3.10+."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import isqrt


def bits(n):
    return range(1 << n)


@cache
def increasing(n):
    """Masks for all increasing functions. Word 0 is the least significant bit."""
    if n == 0:
        return (0, 1)
    smaller = increasing(n - 1)
    return tuple(lo | (hi << (1 << (n-1)))
                 for lo in smaller for hi in smaller if lo & ~hi == 0)


def joint():
    # c=2/5 is below sqrt(2)-1. The Lean theorem uses the sharp c.
    good = bad = 0
    for total in range(1, 31):
        for fw in range(total + 1):
            for bw in range(total - fw + 1):
                for tie1 in range(total - fw - bw + 1):
                    p, q, b = (F(x, total) for x in (fw+tie1, bw+tie1, bw))
                    prod = p - q - q * (1-p)
                    assert prod <= 2 * max(0, p - q - F(2, 5)*b)
                    bad += int(p - q <= b and prod > 0)
                    good += 1
    assert bad
    print("joint tables", good, "naive independence failures", bad)


def directed(p, q):
    d = min(p+q, 2-p-q)
    return max(0, p-q)**2/d if d else F(0)


def tilt():
    # One pair of arrays on the boundary g=0. A small tilt really can
    # give a positive product score of order the squared tilt.
    for j in range(2, 171):
        alpha = F(1, j)
        v = F(3, 2)
        h = v*alpha/2
        q, z = v+h-1, v-h-1
        p, r = 2*q/(1+q), 2*z/(1+z)
        assert 0 <= z < q <= 1 and (2-p)*(1+q) == (2-r)*(1+z) == 2
        plus = ((1+alpha)*p + (1-alpha)*r)/2
        minus = ((1-alpha)*q + (1+alpha)*z)/2
        val = 2-(2-plus)*(1+minus)
        assert alpha**2/2 <= val <= 2*alpha**2
    print("strict quadratic perturbations", j-1)


def product_scores():
    # Base function is majority on three bits. Two valid tags on one rail pair.
    # Duplicate each of the two tag types 128 times and split them 65 to 63
    # in opposite directions. This tests the loss when lambda is small.
    counts = [0, 0, 0]
    for f in increasing(5):
        cells = []
        for rail in (1, 2):
            cells.append(tuple(F(sum((f >> (x + 8*rail)) & 1 for x in bits(3)
                                     if x.bit_count() == weight), 3)
                               for weight in (2, 1)))
        w = max(0, *(2 - (2-p)*(1+q) for p, q in cells))
        counts[0] += 1
        errors = sum(int(p < 1 or q > 0) for p, q in cells)
        for rail, (p, q) in enumerate(cells, 1):
            if p == 1 and q == 0:
                # For monotone cofactors equality on the extrema forces the table.
                assert all((f >> (x + 8*rail)) & 1 == (x.bit_count() >= 2)
                           for x in bits(3))
        choices = 0
        for (p, q), (r, z) in (cells, cells[::-1]):
            choices += int(p == 1 and z == 0)
            plus = (65*p + 63*r)/128
            minus = (63*q + 65*z)/128
            inv = (1/(1+q)+1/(1+z))/2
            m, var = 1+(q+z)/2, (q-z)**2/4
            assert inv*m >= 1 + var/4
            score = 2 - (2-plus)*(1+minus)
            assert score == plus - minus - minus*(1-plus)
            assert score <= w + F(18, 64**2)
            counts[1] += int(score > w)
            # Square the claimed root bound after moving its rational terms.
            old = max(directed(p, q), directed(r, z))
            inc = directed(plus, minus) - old - F(16, 64**2)
            assert inc <= 0 or inc**2 <= F(64, 64**2)*old
        assert choices <= (1 if errors else 2)
        if choices and errors:
            counts[2] += 1
    assert counts[0] == 7581 and counts[2]
    print("five-bit tests, scores above w, nonexact compatible tables", *counts)


def walsh(row):
    out = list(row)
    step = 1
    while step < len(out):
        for start in range(0, len(out), 2*step):
            for j in range(start, start+step):
                a, b = out[j], out[j+step]
                out[j], out[j+step] = a+b, a-b
        step *= 2
    return out


def characters():
    count = 0
    for k in (1, 4, 16):
        for sign in product((-1, 1), repeat=k):
            coefficients = walsh(sign)
            assert sum(x*x for x in coefficients) == k*k
            assert sum(map(abs, coefficients)) <= isqrt(k)*k
            assert walsh(coefficients) == [k*x for x in sign]
            count += 1
    print("Walsh rows", count)


def rails(t):
    """Each entry contains the zero wire then the one wire."""
    if any(a and b for a, b in t):
        return 1, None
    if any(not (a or b) for a, b in t):
        return 0, None
    return None, sum(b << j for j, (_, b) in enumerate(t))


def tag_bound():
    # The two signs per pair are opposite. Check (10) before averaging
    # over endpoints, including all invalid rail words.
    cases = 0
    for r, s in product((-1, 1), repeat=2):
        signs = (r, -r, s, -s)
        by_label = [[], []]
        for t in product(list(product((0, 1), repeat=2)), repeat=2):
            forced, j = rails(t)
            for x in bits(3):
                h = int(x.bit_count() >= 2) if j is not None else forced
                if j is None:
                    a, err = F(h), 0
                else:
                    a = (1 + F(signs[j], 2))/2
                    err = int((signs[j] == 1) != bool(h))
                by_label[h].append((a, err))
        for (p, f), (q, b) in product(by_label[1], by_label[0]):
            assert p - q >= F(1-f-b, 2)
            cases += 1
    print("valid and invalid pairs", cases)


def high_reversals():
    cases = 0
    for k in range(2, 6):
        T = 1 << k
        weights = [T+i for i in range(T)]  # multiply by T
        W = sum(weights)
        wins, losses = [], []
        for t in product(list(product((0, 1), repeat=2)), repeat=k):
            forced, j = rails(t)
            for x in (0, 1):
                if j is None:
                    h = forced
                    first = second = [h]*T
                    scores = (h, h)
                else:
                    h = x
                    first = [x if i == j else j % 2 for i in range(T)]
                    second = [0 if i == j else 1 - j % 2 for i in range(T)]
                    scores = (j % 2, 1 - j % 2)
                    (wins if h else losses).append((j, first, second))
                score = sum(w*(u+v) for w, u, v in zip(weights, first, second))
                assert (2*score > 2*W - T) == bool(h)
                b = abs(2*score - 2*W + T)
                assert b >= T
                sq = sum(w*((u-scores[0])**2+(v-scores[1])**2)
                         for w, u, v in zip(weights, first, second))
                assert sq*T <= 4*b*b
                cases += 1
        # Pair incidence and the certificate of failure of every reweighting.
        for (i, u, v), (j, r, s) in product(wins, losses):
            if i == j:
                assert [e for e, pair in enumerate(zip(u+v, r+s))
                        if pair[0] != pair[1]] == [i]
            if i % 2 == 0 and j % 2 == 1:
                assert all(u[a] == 0 and r[a] == 1 for a in range(T)
                           if a not in (i, j))
        # Exact integer rounding with all P and Q multiplicities one.
        assert min(sum(u+v) for _, u, v in wins) == T
        assert max(sum(u+v) for _, u, v in losses) == T-1
    print("rank-two control inputs", cases)


if __name__ == "__main__":
    joint()
    product_scores()
    tilt()
    characters()
    tag_bound()
    high_reversals()
