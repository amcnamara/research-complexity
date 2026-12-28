"""Finite controls for (1)-(20). Uses only arithmetic and Boolean test patterns."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def check_port_copies():
    # K_5, vertex 0 charged. Column selected by constant-zero edge tables.
    v = 5
    pairs = [(16*i+j, 16*i+j+1) for i in range(1, v)
             for j in range(1, 8, 2)]
    bob = sum(1 << j for j in range(16, 16*v))
    zero = sum(1 << (16*i) for i in range(v))
    for w in range(1 << len(pairs)):
        y = (zero ^ 1) | sum(1 << p[(w >> i) & 1] for i, p in enumerate(pairs))
        x = y | 1
        assert y & bob == y and x & zero == zero
        assert (x & ~1).bit_count() == y.bit_count() == v-1+len(pairs)
    return 1 << len(pairs)


def sign(a, j):
    return 1 - 2*((a & j).bit_count() & 1)


def rotate(c, a):
    return [sum(sign(a, j)*x for j, x in enumerate(block)) for block in c]


def row_gap(c, other, a):
    return [x-y for x, y in zip(rotate(c, a), rotate(other, a))]


def pattern(c, a, signs, t, width):
    data = [[int((v >= u) == (sgn*sign(a, j) > 0))
             for j, v in enumerate(block) for u in range(1, width+1)]
            for block, sgn in zip(c, signs)]
    if width == 32:
        return [bit for block in data for bit in
                block + [int(i < t) for i in range(len(block))]]
    return [bit for block in data for bit in block]


def cyclic(v, r):
    # Sum in every cyclic interval starting at i.
    x = sum(v[:r])
    for i in range(len(v)):
        yield x
        x += v[(i+r) % len(v)]-v[i]


def row_controls():
    rng = Random(271828)
    checked = 0
    for M in (1, 2, 4, 8):
        n, B = M*M, 2
        for a, b in product(range(n), repeat=2):
            assert sum(sign(a, j)*sign(b, j) for j in range(n)) == n*(a == b)
        for _ in range(25):
            c, d = [[[rng.randrange(32) for _ in range(n)] for _ in range(B)]
                    for _ in range(2)]
            rows = [row_gap(c, d, a) for a in range(n)]
            if sum(abs(x) for row in rows for x in row) <= M*B*n:
                continue
            a = max(range(n), key=lambda a: sum(map(abs, rows[a])))
            sg = [1 if u >= 0 else -1 for u in rows[a]]
            A, A2 = (Q(sum(pattern(k, a, sg, 0, 31)), 31*n*B) for k in (c, d))
            t = round((1-(A+A2)/2)*2048*M)
            H, H2 = ((v+Q(t, 2048*M))/2 for v in (A, A2))
            assert H > Q(1, 2)+Q(1, 512*M) and H2 < Q(1, 2)-Q(1, 512*M)
            # Direct construction of two different weight vectors.
            # Scaled-down examples use a 2-slot replacement interval.
            T = 64*B*n
            W, Z = [[10000+rng.randrange(-2, 3) for _ in range(T)] for _ in range(2)]
            totals = sum(W), sum(Z)
            # A common start keeps both replaced masses small.
            starts = [w*totals[1] + z*totals[0]
                      for w, z in zip(cyclic(W, 2), cyclic(Z, 2))]
            start = min(range(T), key=starts.__getitem__)
            assert starts[start]*T <= 4*totals[0]*totals[1]
            A, A2 = (Q(2*sum(pattern(k, a, sg, 0, 32)), T) for k in (c, d))
            t = round((1-(A+A2)/2)*32*n)
            for k, f, weights, upper in [(c, A, W, False), (d, A2, Z, True)]:
                bits = pattern(k, a, sg, t, 32)
                assert Q(sum(bits), T) == (f + Q(t, 32*n))/2
                for j in (start, (start+1) % T):
                    bits[j] = int(upper)
                diff = 2*sum(v*w for v, w in zip(bits, weights))-sum(weights)
                # Small M falls outside the asymptotic claim. Select pairs
                # with enough clearance for the larger replacement fraction.
                if (A-A2)/4 > Q(1, 128*n) + Q(5, T) + Q(1, 1000):
                    assert diff < 0 if upper else diff > 0
                    checked += 1
    assert checked > 100
    return checked


def calibrate():
    # Four positions per block, two blocks. One replaced pair per pattern.
    B, D = 2, 4
    T = B*D
    patterns = set()
    def add(pairs):
        assert sorted(x for pair in pairs for x in pair) == list(range(T))
        patterns.add(tuple(pairs))
        patterns.add(tuple((b, a) for a, b in pairs))
    add([(i, i+D) for i in range(D)])
    for t, shift in product(range(D//2+1), range(D//2)):
        pairs = []
        for k in range(0, T, D):
            for i in range(D//2):
                a, b = k+D//2+i, k+(i+shift) % (D//2)
                pairs.append((a, b) if i < t else (b, a))
        add(pairs)
    for mask in range(1, D):
        pairs = [(j, j ^ mask) for j in range(D) if j < (j ^ mask)]
        for seed, outer in product(range(1 << (D//2)), range(1 << B)):
            add([(k*D+a, k*D+b) if (seed >> i ^ outer >> k) & 1
                 else (k*D+b, k*D+a)
                 for k in range(B) for i, (a, b) in enumerate(pairs)])
    accepted = rejected = 0
    # Weight of every unaltered negative must be strictly below half
    # after replacement. Complementary positives give the converse.
    for w in product((1, 2, 3), repeat=T):
        s = sum(w)
        if any(2*(sum(w[a] for a, _ in pairs)-min(w[a] for a, _ in pairs)) >= s
               for pairs in patterns):
            rejected += 1
            continue
        accepted += 1
        for pairs in patterns:
            assert abs(2*sum(w[a] for a, _ in pairs)-s)*3 <= s
        assert 3*abs(sum(w[:D])-sum(w[D:])) <= s
        for t in range(D//2+1):
            mass = sum(sum(w[k+D//2:k+D//2+t]) for k in range(0, T, D))
            assert abs(Q(mass, s)-Q(t, D)) <= Q(1, 3)
    assert accepted and rejected
    return len(patterns), accepted, rejected


def seed_control():
    # Every set of up to four points has all sign patterns for degree at most 3.
    # Count evaluation images directly, including repeated seeds.
    checked = 0
    points = range(16)
    for size in range(1, 5):
        for indices in combinations(points, size):
            image = {0}
            for mask in points:
                if mask.bit_count() > 3:
                    continue
                vector = sum(int(i & mask == mask) << j for j, i in enumerate(indices))
                image |= {x ^ vector for x in image}
            assert len(image) == 1 << size
            checked += 1
    for weights in product(range(-2, 3), repeat=4):
        values = [sum(w*s for w, s in zip(weights, signs))
                  for signs in product((-1, 1), repeat=4)]
        sq = sum(w*w for w in weights)
        assert sum(v*v for v in values) == 16*sq
        assert sum(v**4 for v in values) <= 48*sq*sq
        assert 3*sum(abs(v) for v in values)**2 >= 16**2*sq
    return checked, 5**4


def glue_and_split():
    counts = [0, 0, 0]
    # Check each of the three regions using a small exact baseline.
    for M in (1, 2, 4, 65536):
        delta = Q(1, 8192*M)
        rho = 8*delta
        for layer, label, H in product((-1, 0, 1), (0, 1), (Q(i, 32) for i in range(33))):
            def clip(f):
                return 1 if layer > 0 else 0 if layer < 0 else f
            def score(f, tail, h):
                return (max(f, int(layer >= 0)) + min(f, int(layer > 0))
                        + clip(h) + clip(tail))/4
            p = score(Q(label), (1-rho)/2+rho*label, H)
            q = score(Q(1, 2), Q(1, 2), H)
            assert (p-q)*(2*label-1) >= delta
            assert p-q == score(Q(label), (1-rho)/2+rho*label, Q(0))-score(Q(1,2), Q(1,2), Q(0))
            J = 1/delta
            i = min(int(J*q), int(J)-1)
            assert (J*p >= i+Q(1, 2)) == bool(label)
            # Adjacent obligations, including tests around both endpoints.
            for j in {1, int(J)-1, i, i+1}:
                if 1 <= j < J:
                    if label and J*q >= j:
                        assert J*p >= j+Q(1,2)
                    if not label and J*p >= j-Q(1,2):
                        assert J*q >= j
                    counts[0] += 1
    # Independent table of pivot answers. Scores and thresholds in common units.
    for cuts in product(range(6), repeat=4):
        if cuts[0] > 1 or cuts[-1] <= 3:
            continue
        i = next(i for i in range(1, 4) if cuts[i-1] <= 2 < cuts[i])
        assert 1 < cuts[i] and 3 >= cuts[i-1]
        counts[1] += 1
        if any(a > 2 >= b for a, b in zip(cuts, cuts[1:])):
            continue
        for l, h, lower, upper in product(range(4), range(4), range(5), range(5)):
            if l > h or lower > upper or lower >= cuts[l] or upper < cuts[h]:
                continue
            if upper < 2:
                assert cuts[l] <= 2
            if lower > 2:
                assert cuts[l] > 2
            counts[2] += 1
    return counts


def escape_controls():
    # Units of 1/(4*n). Vary both outside counts and both middle counts.
    count = 0
    for n in range(1, 9):
        def guard(p, i):
            return max(p, 3*n) if i else min(p, n)
        def squash(q):
            return 2*n if n < q < 3*n else q
        for p in range(4*n):
            assert squash(p) <= squash(p+1)
            assert guard(p, 0) <= guard(p, 1)
            for i in (0, 1):
                assert guard(p, i) <= guard(p+1, i)
        assert squash(n) != 2*n and squash(3*n) != 2*n
        for layer in (-1, 0, 1):
            e, g = int(layer >= 0), int(layer > 0)
            for u, v, f in product(range(n+1), range(n+1), range(2)):
                i = g or (e and f)
                x = max(u, e*n) + min(u, g*n)
                y = max(v, e*n) + min(v, g*n)
                aa = range(2*n+1) if not layer else [2*n*g]
                bb = range(1, 2*n) if not layer else [2*n*g]
                for a, b in product(aa, bb):
                    assert guard(x+a, i) == x + 2*n*i
                    assert squash(y+b) == y + n*(e+g)
                    count += 1
    return count


def one_feature():
    pos = [(1,1,0,0,0), (0,0,1,1,1)]
    neg = [(x, 1-x, *tail) for x in (0,1)
           for tail in product(range(2), repeat=3) if sum(tail) == 2]
    # Independent controls. For fixed control, flipping F can only lift a bit.
    pairs = [((0,)*5, u) for u in pos] + [(u, (1,)*5) for u in neg]
    assert len(pairs) == 8
    assert all(all(a <= b for a,b in zip(lo,hi)) for lo,hi in pairs)
    pp = [2*a + 3*b for a,b in zip(*pos)]   # denominator 5
    nn = list(map(sum, zip(*neg)))           # denominator 6
    assert [5*a-6*b for a,b in zip(nn,pp)] == [3,3,2,2,2]
    for lo, hi in pairs:
        for label, (a,b,c,d,e) in enumerate((lo,hi)):
            score = Q(3*(a and b)+c+d+e, 6)
            assert (score-Q(5,12))*(2*label-1) >= Q(1,12)
    for mask in product(range(2), repeat=5):
        a,b,c,d,e = mask
        assert (2*(3*a*b+c+d+e) > 5) == bool(a*b or c*d*e)
    return len(pairs), len(pos), len(neg), 2**5


def reverse_middle():
    total = failed = 0
    for qtr in (2, 4, 8, 16):
        j = 4*qtr
        perm = [j-1-r if qtr <= r < 3*qtr else r for r in range(j)]
        assert sorted(perm) == list(range(j))
        pivot = [2*t+1 <= j for t in perm]
        assert sum(y > x for x,y in zip(pivot,pivot[1:])) == 1
        for added in (0, 5):
            # The count scale is chosen for endpoint and boundary ties.
            den = 8*j + added
            width = 2*j
            for layer in (-1, 0, 1):
                e, g = int(layer >= 0), int(layer > 0)
                for q in range(den+1):
                    if ((layer < 0 and q > width) or
                        (layer > 0 and q < den-width) or
                        (layer == 0 and not den <= 4*q <= 3*den)):
                        continue
                    for label in (0,1):
                        i = g or (e and label)
                        cuts = [(e or j*q >= r*den) if r < qtr else
                                e if r == qtr else i if r < 3*qtr else
                                g if r == 3*qtr else (g and j*q >= r*den)
                                for r in range(1,j)]
                        assert cuts == sorted(cuts, reverse=True)
                        rank = sum(cuts)
                        lo,hi = 0,j-1
                        while lo < hi:
                            mid = (lo+hi+1)//2
                            if cuts[mid-1]:
                                lo = mid
                            else:
                                hi = mid-1
                        assert lo == rank
                        if layer == 0:
                            assert rank == (3*qtr-1 if label else qtr)
                        for p in range(den+1):
                            if layer == 0:
                                if j*(p-q)*(2*label-1) < den:
                                    continue
                            elif (j*(p-q)*(2*label-1) < den or
                                  (layer < 0 and p > width) or
                                  (layer > 0 and p < den-width)):
                                continue
                            answer = [2*j*p >= (2*k+1)*den for k in perm]
                            assert answer[rank] == bool(label)
                            assert answer[0] if label else not answer[-1]
                            for r, cut in enumerate(cuts, 1):
                                bad = ((cut and not answer[r]) if label else
                                       (not cut and answer[r-1]))
                                expect = (qtr <= r < 3*qtr and 2*j*p < (2*j-2*r-1)*den
                                          if label else
                                          qtr < r <= 3*qtr and 2*j*p >= (2*j-2*r+1)*den)
                                assert bad == (layer == 0 and expect)
                                failed += int(bad)
                            total += 1
    assert failed > 0
    return total, failed


if __name__ == "__main__":
    print("Legal paired words on K5", check_port_copies())
    print("Weighted midpoint decisions with sufficient finite clearance", row_controls())
    print("Calibration patterns, successful and rejected weight vectors", calibrate())
    print("Independent index sets and fourth moment checks", seed_control())
    print("Bin obligations, falling splits and ordered leaf cases", glue_and_split())
    print("Guarded score identities including endpoints", escape_controls())
    print("Additional feature controls, positives, negatives and patterns", one_feature())
    print("Reversed middle, reached cases and adjacent violations", reverse_middle())
