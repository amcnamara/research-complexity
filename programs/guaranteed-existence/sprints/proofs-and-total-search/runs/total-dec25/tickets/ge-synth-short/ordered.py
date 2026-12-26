"""Exact local and global controls for the ordered-pair comparison."""
from collections import Counter
from fractions import Fraction
from math import comb, lcm

# Later position j starts at 2. The second word specifies the guard for
# each noninitial entry in the first word, in order.
ROW = (("1", ""), ("21", "2"))
HOLE = (("1", ""), ("12", "1"), ("123", "11"), ("2134", "222"),
        ("31245", "3333"), ("451236", "44445"), ("5612347", "555666"),
        ("76812345", "7766888"))


def line(bits, pads, order):
    """Return required ones, required zeros, and a contained three-bit source."""
    assert len(order) == len(pads) == len(bits)-1
    for j, ((priority, guards), y) in enumerate(zip(order, pads), 1):
        assert sorted(map(int, priority)) == list(range(1, j+1))
        assert len(guards) == j-1
        zero = 0
        for i, position in enumerate(priority):
            x = bits[int(position)-1]
            both = x | bits[j]
            if i == 0:
                yield both | y, 0, (both | y, 0)
                yield both, y, (both, y)
            else:
                guard = bits[int(guards[i-1])-1]
                assert guard & zero
                yield both, zero, (both, guard)
            zero |= x


def incidence(sources, size):
    assert len(set(sources)) == len(sources)
    assert all(not (p & q) and (p | q).bit_count() == 3 for p, q in sources)
    return [sum(bool((p | q) & (1 << i)) for p, q in sources) for i in range(size)]


def local(order):
    h = len(order)+1
    bits = [1 << i for i in range(2*h-1)]
    words = list(line(bits[:h], bits[h:], order))
    sources = [src for _, _, src in words]
    occ = incidence(sources, len(bits))
    assert occ[h:] == [2]*(h-1)
    low = (1 << h)-1
    for assignment in range(1 << len(bits)):
        target = max(0, (assignment & low).bit_count()-1)
        assert sum((assignment & p == p and not assignment & q)
                   for p, q, _ in words) == target
        assert any(assignment & p == p and not assignment & q
                   for p, q in sources) == (target > 0)
    print(h, "leaves", len(words), "sources", occ[:h])
    return occ[:h]


def numerator(t):
    # Three batches of t rows with shifts 0,1,2. The middle choice has
    # a dedicated position at the hole. Only the algebra is being tested.
    assert t >= 3
    rows = [[1 << (3*i+j) for j in range(3)] for i in range(3*t)]
    holes = [[None]*9 for _ in range(t)]
    for i, row in enumerate(rows):
        batch, r = divmod(i, t)
        for j, e in enumerate(row):
            holes[(r+j) % t][(0, 6, 3)[j]+batch] = e
    pads = iter(1 << i for i in range(9*t, 23*t))
    for row in rows:
        yield 1, 0, sum(row), (0, sum(row))
        for p, q, src in line(row, [next(pads) for _ in range(2)], ROW):
            yield -1, p, q, src
    for hole in holes:
        for p, q, src in line(hole, [next(pads) for _ in range(8)], HOLE):
            yield 1, p, q, src
    assert next(pads, None) is None


def full(t):
    size = 23*t
    raw = list(numerator(t))
    assert len(raw) == 62*t
    srcs = [src for _, _, _, src in raw]
    assert max(incidence(srcs, size)) == 18
    holes = [sum(1 << (3*(b*t+(i-j) % t)+j) for b in range(3) for j in range(3))
             for i in range(t)]
    assert sum(holes) == (1 << (9*t))-1
    scale = lcm(*range(2*t, 3*t+1))
    coeff = Counter()
    for s in range(1 << t):
        k = s.bit_count()
        a = Fraction((-1)**k, 2*t*comb(2*t+k, k))
        c = scale*a
        assert c.denominator == 1
        empty = sum(h for i, h in enumerate(holes) if s >> i & 1)
        for sign, p, q, (v, w) in raw:
            assert not p & q and v & p == v and w & q == w
            if not p & empty:
                coeff[p, q | empty] += sign*c.numerator
    assert all(coeff.values())
    terms = [(c, p, q) for (p, q), c in coeff.items()]
    degree = max((p | q).bit_count() for _, p, q in terms)
    mass = Fraction(sum(map(abs, coeff.values())), scale)
    def integral(j):
        return sum(Fraction(comb(t-j, k), 2*t*comb(2*t+k, k))
                   for k in range(t-j+1))
    assert mass == t*(3*integral(0)+44*integral(1)+15*integral(2)) < 62
    assert degree <= 9*t+1
    print(t, len(terms), "degree", degree, "mass", mass)
    # Uniform mean squared residual multiplied by 2^(2*degree) and scale^2.
    terms.append((-scale, 0, 0))
    residual = sum(c*d << (2*degree-(p | q | r | s).bit_count())
                   for c, p, q in terms for d, r, s in terms
                   if not (p & s or q & r))
    assert residual == 0


def padding(n):
    t = n//9
    r, f = 42*n-23*t, 69*n-62*t
    assert r <= f < 2*r and 9*t+1 <= n+11
    triples = [frozenset((i, (i+j) % r, (i+2*j) % r))
               for j, count in ((1, r), (2, f-r)) for i in range(count)]
    assert len(set(triples)) == f and all(len(c) == 3 for c in triples)
    mult = Counter(x for c in triples for x in c)
    assert len(mult) == r and max(mult.values()) <= 6


if __name__ == "__main__":
    assert local(ROW) == [3, 5, 3]  # Add one row clause separately.
    assert local(HOLE) == [14, 13, 14, 14, 14, 14, 12, 12, 9]
    for t in range(3, 6):
        full(t)
    for n in range(27, 75):
        padding(n)
    print("Padding counts checked for 27 through 74.")
