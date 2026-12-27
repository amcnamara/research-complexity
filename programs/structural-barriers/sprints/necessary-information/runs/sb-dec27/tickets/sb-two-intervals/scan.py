"""Gate generators for the two exact scans. No layer is skipped."""


class Scan:
    def __init__(self, n, fixed=False):
        assert n >= 2
        self.n, self.h = n, 1 << n
        self.N = self.h + 2*n
        self.ell = max(0, n.bit_length()-3)
        self.B = 1 << self.ell
        self.m = n - self.ell
        self.a = self.m//2
        self.b = self.m-self.a
        self.R, self.S, self.Q = 1 << self.a, 1 << self.b, 1 << self.B
        self.fixed = fixed
        self.digits = ((self.a, 0), (self.b, self.a), (self.m, 0))
        if fixed:
            blocks = 1 << self.m
            self.initial = ("first",)
            self.cap = 1+12*(blocks-1)+2*blocks+8*self.Q
            assert self.cap*n <= 176*self.h
        else:
            # Each partial bit string is preceded by a sentinel 1.
            self.initial = ("bits", 0, 1, 1, None)
            self.cap = 8*self.R+8*self.S+8*self.Q
            assert self.cap**2*n <= 96**2*self.h

    def collect(self, word, f):
        # word includes the sentinel of a nonempty block prefix.
        if word.bit_length() == self.B+1:
            return "keep", word-(1 << self.B), f
        return "load", word, f

    def gate(self, t, s):
        """Return wire kind, wire index, successor on zero, successor on one."""
        tag = s[0]
        if tag == "first":
            return "V", 0, ("bits", 2, 1, 1, 0), ("bits", 2, 1, 1, 1)
        if tag == "wait":
            _, j, f = s
            z = t-2*self.a
            if z != j*self.S*self.B:
                return "V", z, s, s
            # The current gate itself is the first middle comparison.
            s = ("bits", 1, 1, f, None)
            tag = "bits"
        if tag == "bits":
            _, g, word, f, old = s
            d = word.bit_length()-1
            return ("i", self.digits[g][1]+d,
                    ("pair", g, word, f, old, 0), ("pair", g, word, f, old, 1))
        if tag == "pair":
            _, g, word, f, old, bit = s
            d = word.bit_length()-1
            c, a = self.digits[g]
            ext = word*2+bit

            def next_pair(v):
                ok = f & (v == bit)
                if d+1 < c:
                    return "bits", g, ext, ok, old
                j = ext - (1 << c)
                if g == 0:
                    return "wait", j, ok
                if g == 2 and j == 0:
                    return self.collect(2+old, ok)
                return "target", j, ok

            return "x", a+d, next_pair(0), next_pair(1)

        z = t-2*self.m
        if tag == "target":
            _, j, f = s
            if (z if self.fixed else z % (self.S*self.B)) != j*self.B:
                return "V", z, s, s
            return "V", z, self.collect(2, f), self.collect(3, f)
        if tag == "load":
            _, word, f = s
            return "V", z, self.collect(2*word, f), self.collect(2*word+1, f)
        if tag == "keep":
            if z < self.h:
                return "V", z, s, s
            _, word, f = s
            d = (z-self.h)//2
            half = self.B >> (d+1)
            return ("i", self.m+d,
                    ("select", word >> half, f, 0),
                    ("select", word & ((1 << half)-1), f, 1))
        assert tag == "select"
        _, word, f, bit = s
        return ("x", self.m+(z-self.h)//2,
                ("keep", word, f & (bit == 0)), ("keep", word, f & (bit == 1)))

    @staticmethod
    def answer(state):
        tag, bit, f = state
        assert tag == "keep" and bit in (0, 1)
        return bit & f
