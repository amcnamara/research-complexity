"""Exact coefficient, allocation and full residual tests for intervals.md."""
from fractions import Fraction
from math import factorial, prod


def log2(x):
    assert x > 0 and x & (x-1) == 0
    return x.bit_length()-1


def masks(R, s, L, den):
    # Rows are indexed by *zero sets*. Before inversion the coefficient
    # vector is den * product(1+x/d_i). Use only exact integer arithmetic.
    rows = []
    roots = []
    for v in range(R):
        ds = list(range(L+1+2*s*v, L+1+2*s*(v+1), 2))
        roots.append(ds)
        q, rem = divmod(den, prod(ds))
        assert rem == 0
        p = [q]
        for d in ds:
            p = [x*d+y for x, y in zip(p+[0], [0]+p)]
        assert p[0] == den
        rows.append(p[1:])
    c = rows[::-1]
    for j in range(log2(R)):
        h = 1 << j
        for u in range(R):
            if h & u:
                c[u] = [x-y for x, y in zip(c[u], c[u ^ h])]
    assert min(map(min, c)) >= 0
    for v, row in enumerate(rows):
        assert [sum(c[u][a] for u in range(R) if not v & u)
                for a in range(s)] == row
    return roots, c, rows


class Partition:
    def __init__(self, b, k, sizes):
        """Sizes in bands 1..J. A singleton core is added automatically."""
        self.b, self.k, self.den = b, k, factorial(b)
        self.bands, self.words = [], {}
        records = [(b >> (len(sizes)+1), 0, 1)]
        for j, s in enumerate(sizes, 1):
            L = b >> j
            R, rem = divmod(L, 2*s)
            assert rem == 0
            records.append((R, L, s))
        seen = set()
        start = 0
        for R, L, s in sorted(records, reverse=True):
            assert R == 1 << log2(R) and s == 1 << log2(s)
            assert start % R == 0 and start+R <= 1 << (k-1)
            ds, c, rows = masks(R, s, L, self.den)
            self.bands.append((start, R, L, s, c))
            for v, roots in enumerate(ds):
                for bit, sign in enumerate((1, -1)):
                    z = (bit << (k-1)) | start | v
                    assert z not in self.words
                    self.words[z] = sign, roots, rows[v]
                    for d in roots:
                        assert sign*d not in seen
                        seen.add(sign*d)
            start += R
        assert seen == set(range(1-b, b, 2))
        for z in range(1 << k):
            choices = [lo for lo, R, *_ in self.bands
                       if (z % (1 << (k-1))) & -R == lo]
            assert len(choices) == int(z in self.words)

    def price(self, length):
        """Term multiplicity and total absolute weight per unit source,
        both signs included, before removing any contradictions."""
        terms = num = 0
        for _, R, L, s, c in self.bands:
            cost = 0
            for u in range(R):
                for a, x in enumerate(c[u]):
                    if x:
                        terms += length**a
                        cost += length**a*x
            ds = range(L+1, L+1+2*s, 2)
            assert (cost*length+self.den)*prod(ds) == self.den*prod(d+length for d in ds)
            num += cost
        return 2*terms, Fraction(2*num, self.den)

    def test(self):
        # Frozen responses from the symmetric coefficients (recovered above
        # from every applicable mask). Include unassigned register words.
        for D in range(-self.b, self.b+1):
            residual = Fraction(1)
            hits = 0
            for z in range(1 << self.k):
                if z not in self.words:
                    continue  # residual one
                sign, ds, row = self.words[z]
                r = self.den + sum(c*(-sign*D)**a for a, c in enumerate(row, 1))
                assert r*prod(ds) == self.den*prod(d-sign*D for d in ds)
                hits += r == 0
                residual *= Fraction(r, self.den)
            assert hits == (D & 1)
            expected = prod(d*d-D*D for d in range(1, self.b, 2))
            denominator = prod(range(1, self.b, 2))**2
            assert residual == Fraction(expected, denominator)
        p, q = self.price(4*self.b)
        print("b, words used, available, totals, terms/unit, charge/unit ≤",
              self.b, len(self.words), 1 << self.k, 2*self.b+1, p, -(-q//1))


def asymptotic(k, w):
    # w > k is the original (1), taking w = ell for the interval sizes.
    ell = k+min(w, k).bit_length()-1-5
    b = 1 << ell
    J = (w-1).bit_length()
    assert w >= 32 and ell >= w and 2*(J+3) <= w
    slots = b >> J
    for j in range(1, J+1):
        T = b >> j
        s = 1 << ((w//(2*(j+3))).bit_length()-1)
        assert 8+2*(s-1) <= w and 2*s <= T and T % (2*s) == 0
        assert (1+(4*b)//T)**(2*s) <= b
        slots += T//s
    assert slots*w <= 21*b <= w << k
    assert J**2 <= 16*b


if __name__ == "__main__":
    # Finite stress schedules use more aggressive group sizes than (2).
    for plan in [(16, 4, [4]), (32, 4, [4, 2, 2]),
                 (256, 6, [8, 4, 4, 2]), (512, 8, [4, 2])]:
        Partition(*plan).test()
    count = 0
    for k in range(32, 4097):
        for w in {32, k, max(32, k//2), k+k.bit_length()-1-5}:
            asymptotic(k, w)
            count += 1
    print("schedules checked from formulas (1)-(3),(8),(17)", count)
