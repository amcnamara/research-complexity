"""Exact list experiments. Geometry and covering arithmetic adapted from sb-square-reads."""
from itertools import product
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from math import comb


class Square:
    """One bit per edge. Error masks suffice for any fixed underlying word."""

    def __init__(self, side):
        self.side = side
        self.edges = []
        self.rim = self.weak = 0
        lookup = {}
        # Interior edges come first. Their strong copies use the same low bits.
        for rim in (False, True):
            for i in range(side):
                for j in range(side):
                    u = i * side + j
                    for d, fits, fixed in ((1, j + 1 < side, i), (side, i + 1 < side, j)):
                        if not fits or (fixed in (0, side - 1)) != rim:
                            continue
                        bit = 1 << len(self.edges)
                        self.edges.append((u, u + d))
                        lookup[u, u + d] = bit
                        if rim:
                            self.rim |= bit
                        else:
                            self.weak |= bit
        assert self.rim.bit_count() == 4 * (side - 1)
        assert self.weak.bit_count() == 2 * (side - 1) * (side - 2)
        self.faces = []
        for i in range(side - 1):
            for j in range(side - 1):
                a = side * i + j
                b, c, d = a + 1, a + side, a + side + 1
                self.faces.append(lookup[a, b] | lookup[a, c] | lookup[b, d] | lookup[c, d])
        self.paths = [0]
        for u in range(1, side * side):
            parent = u - (1 if u % side else side)
            self.paths.append(self.paths[parent] | lookup[parent, u])


    def bad(self, pattern):
        return [f for f in self.faces if (pattern & f).bit_count() % 2]

    def integrate(self, pattern):
        assert not self.bad(pattern)
        word = sum(((path & pattern).bit_count() % 2) << i for i, path in enumerate(self.paths))
        for i, (a,b) in enumerate(self.edges):
            assert ((word >> a) ^ (word >> b) ^ (pattern >> i)) & 1 == 0
        return word

    def plan(self, pattern, marked, radius):
        faces = set(self.bad(pattern)) | {f for f in self.faces if f & marked}
        known = 0
        for _ in range(radius+1):
            for f in faces:
                known |= f
            faces = {f for f in self.faces if f & known}
        return known & self.weak

    def repair(self, pattern, marked, ready, fresh):
        """Use just the prefetched copies. Failure returns a fair default."""
        assert marked & ~ready == 0
        pattern = (pattern & ~marked) | (fresh & marked)
        done = self.rim | marked
        while bad := self.bad(pattern):
            need = bad[0] & ~done
            if not need or need & ~ready:
                return None
            pattern = (pattern & ~need) | (fresh & need)
            done |= need
        return self.integrate(pattern)


def scores(k):
    return [(2*j-k, comb(k,j) * 3**j) for j in range(k+1)]


def majority(k):
    return F(sum(w*(2 if v < 0 else 1) for v,w in scores(k) if v <= 0), 2*4**k)


def masks(k, p):
    return [(i, (p.denominator-p.numerator)**(k-i.bit_count()) * p.numerator**i.bit_count())
            for i in range(1 << k)]


def show(x):
    n = 10**9*x.numerator//x.denominator
    return f"{n//10**9}.{n%10**9:09d}"


def small():
    sq = Square(3)
    assert sq.weak == 15
    # Three mistaken spokes fail the initial-only repair with perfect repeats.
    assert sq.repair(7, 0, sq.plan(7, 0, 0), 0) is None
    assert sq.repair(7, 0, sq.plan(7, 0, 1), 0) == 0
    assert sq.plan(15, 0, 1) == 0 and sq.repair(15, 0, 0, 0) == 16

    k, g, h = 3, 31, 6
    p = majority(g)
    rim = masks(8, p)
    copies = masks(4, p)
    first = 4*k + 8*g + 4*k

    # Random tie-breaking between the two interior extensions of a valid rim.
    @lru_cache(None)
    def extensions(outside):
        return [(i, sq.integrate(outside | i)) for i in range(16)
                if not sq.bad(outside | i)]

    one = Counter()
    flags = Counter()
    for votes in product(scores(k), repeat=4):
        signed = [s for s,_ in votes]
        mask = sum(1 << i for i,s in enumerate(signed) if s < 0)
        assert all(6*abs(s) >= h for s in signed)
        marked = 15 if sum(map(abs,signed)) < h else 0
        mass = 1
        for _,w in votes:
            mass *= w
        for r,w in rim:
            key = r << 4
            flags[key | mask, marked] += w*mass
            opts = extensions(key)
            if not opts:
                one[None] += 2*w*mass
                continue
            assert len(opts) == 2
            # Relative log likelihood cost of the proposed error mask.
            costs = [sum(s for i,s in enumerate(signed) if j >> i & 1) for j,_ in opts]
            for i,(_,word) in enumerate(opts):
                one[word] += w*mass*((costs[i] <= costs[1-i]) + (costs[i] < costs[1-i]))

    denom = p.denominator**8 * 4**(4*k)
    assert sum(one.values()) == 2*denom and sum(flags.values()) == denom
    two = Counter()
    for (pattern,marked),w in flags.items():
        ready = sq.plan(pattern, marked, 1)
        assert ready in (0,15)
        for fresh,z in copies:
            word = sq.repair(pattern, marked, ready, fresh)
            two[ready.bit_count(),word] += w*z

    def risk(word, i, a):
        if word is None:
            return F(1,2)
        return 1-a if word >> i & 1 else a

    one_err = [sum(w*risk(y,i,majority(4*k)) for y,w in one.items()) / (2*denom)
               for i in range(9)]
    hist, cond = Counter(), {}
    for s,z in scores(4*k):
        refresh = int(abs(s) < h)
        a = p if refresh else F(s < 0)
        for (count,y),w in two.items():
            size = g*(count+refresh)
            prob = F(w*z, denom*p.denominator**4*4**(4*k))
            hist[size] += prob
            for i in range(9):
                cond[size,i] = cond.get((size,i),0) + prob*risk(y,i,a)
    assert sum(hist.values()) == 1 and sorted(hist) == [0,g,4*g,5*g]
    print("3x3 first cost", first, "one-list risks", *(show(x) for x in one_err))
    print("uncapped proposed extra mean", show(sum(j*z for j,z in hist.items())))
    print("extra, mass, cap, abort, worst raw error, worst sites, far corner")
    for j in sorted(hist):
        abort = sum((z for t,z in hist.items() if t > j), F(0))
        risks = [F(abort,2)+sum(cond[t,i] for t in hist if t <= j) for i in range(9)]
        print(j,show(hist[j]),first+j,show(abort),show(max(risks)),
              [i for i,x in enumerate(risks) if x == max(risks)], show(risks[8]))
    assert max(risks) < max(one_err)


def batch():
    # Posterior odds 3^v: compare every possible second score to the margin.
    for v in range(17):
        for j in range(24):
            error = F(sum(min(3**v * a, b) for (_,a),(_,b) in
                          zip(scores(j), reversed(scores(j)))), (1+3**v)*4**j)
            assert (error == F(1,1+3**v)) == (j <= v)
            if v == 5 and j in (4,5,6,7):
                print("margin",v,"second count",j,"risk",error)


def finite_cap():
    """Full report and cap at the smallest allowed side. Rational upper bounds."""
    b, m, q = 20, 400, 52
    # q = floor(m * (5/3 + 1/20 - log2(3))).
    a = 103 * m - 60 * q
    assert 2**(a-60) < 3**(60*m) <= 2**a

    # Independent uniform covering list. Bound P(no centre in ball)
    # by (1 + 2^q * volume / (64 * 2^m))^(-64).
    volume = 0
    # Round each probability bound UP to a multiple of 2^-64.
    scale = 1 << 64
    tails = 0
    for j in range(m):
        volume += comb(m, j)
        num, den = 64 << m, (64 << m) + (volume << q)
        tails += (scale * num**64 + den**64 - 1) // den**64
    compression = F(tails, m*scale)

    # One list, fixed interior likelihood votes. Two lists, prefetched repair.
    e, rim, g = 760, 76, 99
    k, t, h = 24, 9, 14
    x = 4 * F(3,4)**(k//2)
    assert x <= F(1,2)
    one = compression + rim*majority(g) + majority(4*k) + 10*x**4
    one_cap = k*(e-rim)+rim*g+4*k
    delta = F(1,3**3)  # an unmarked mistaken edge has integer margin at least three
    assert h > 2*6 and 4*delta <= F(1,2)
    two = (compression + (e+1)*majority(g) + m*(4*delta)**18
           + F(1025,3**h) + 14*(4*delta)**6)
    two_first = t*(e-rim) + 4*t + g*rim
    two_cap = two_first + g*(e-rim+1)
    print("20x20 q",q,"compression",show(compression),
          "one",one_cap,show(one),"two",two_first,two_cap,show(two))
    assert max(one,two) < F(1,3)


def long_path():
    # A straight chain of 37 wrong vertical edges in the first row of dual faces.
    b = 39
    sq = Square(b)
    wrong = sum(1 << i for i,(u,v) in enumerate(sq.edges) if v-u == b and 0 < u < b-1)
    assert wrong.bit_count() == 37 and len(sq.bad(wrong)) == 2
    assert sq.repair(wrong,0,sq.plan(wrong,0,17),0) is None
    assert sq.repair(wrong,0,sq.plan(wrong,0,18),0) == 0
    print("37 wrong votes, radius 17 aborts locally, radius 18 succeeds")


if __name__ == "__main__":
    batch()
    small()
    long_path()
    finite_cap()
