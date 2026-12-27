"""Check the interrupted group scans and the feedback counterexample."""
from fractions import Fraction
from itertools import product
from math import comb
from random import Random
from strip import maps


class Scan:
    def __init__(self, k, e):
        self.k, self.e = k, e
        self.group = 0
        self.flag = [[0, (2*j) % k, (2*j+1) % k] for j in range(k)]
        self.finished = False

    def take(self):
        assert not self.finished
        j, k = self.group, self.k
        a, b, c = self.flag[j]
        self.flag[j] = [(a+1) % k, (b+1) % k, (c+1) % k]
        wrap = self.flag[j][0] == 0
        if self.e == 0 or wrap:
            self.group = (j+1) % k
            self.finished = self.group == 0 and wrap
        return j*k+a, j*k+b, j*k+c


class Layout:
    def __init__(self, k, e):
        self.k, self.e = k, e
        self.scan = Scan(k, e)
        self.raw = [None]*(k*k)
        self.fields = [[None]*3 for _ in self.raw]

    def put(self, z):
        slots = self.scan.take()
        self.raw[slots[0]] = z
        for j, (i, bit) in enumerate(zip(slots, (0, 1+2*self.e, 2+2*self.e))):
            assert self.fields[i][j] is None
            self.fields[i][j] = (z >> bit) & 1
        return slots[0]

    def output(self, y):
        assert self.scan.finished
        scan = Scan(self.k, self.e)
        answer = 0
        for bit in y:
            i = scan.take()[0]
            answer ^= bit & sum(self.fields[i])
        assert scan.finished
        return answer


def direct(k, e, z, y):
    return sum(((bits >> j) & y[maps(k, i)[j]]) for i, bits in enumerate(z)
               for j in (0, 1+2*e, 2+2*e)) % 2


def run(k, q, guess, e, z, y):
    a = Layout(k, guess)
    if q:
        row, col = divmod(q-1, k)
        stop = q-1 if guess else col*k + row
        for i in range(q):
            assert (a.put(z[i]) == stop) == (i == q-1)
    # Only now does the actual bit become visible.
    if e != guess:
        b = Layout(k, e)
        reader = Scan(k, guess)
        for i in range(q):
            loc = reader.take()[0]
            assert (loc == stop) == (i == q-1)
            b.put(a.raw[loc])
        a = b
    for i in range(q, k*k):
        a.put(z[i])
    return a.output(y)


def layouts():
    rng = Random(125)
    tests = 0
    for k in range(2, 18):
        p = k*k
        for guess, e in product(range(2), repeat=2):
            if k < 5:
                for i, j in product(range(5*p), range(p)):
                    z, y = [0]*p, [0]*p
                    z[i//5] = 1 << (i % 5)
                    y[j] = 1
                    expected = direct(k, e, z, y)
                    for q in range(p+1):
                        assert run(k, q, guess, e, z, y) == expected
                        tests += 1
            for q in (0, 1, k-1, k, k+1, p//2, p-1, p, rng.randrange(p+1)):
                z = [rng.randrange(32) for _ in range(p)]
                y = [rng.randrange(2) for _ in range(p)]
                assert run(k, q, guess, e, z, y) == direct(k, e, z, y)
                tests += 1
    print("interrupted layouts", tests)


def mixture():
    # An explicit rare-flag example with epsilon=1/2.
    for k in (8, 10, 12):
        n, r = 1 << k, 1
        alpha = Fraction(1, 2**(k//2))
        vol = sum(comb(k, i) for i in range(r+1))
        fixed = max(sum((b ^ v).bit_count() <= r for b in (0, n-1)) for v in range(n))
        assert fixed == 1
        def wrong(b):
            # Zero first. Then predict the most recently seen bit.
            return (b ^ (b >> 1)).bit_count()
        assert max(wrong(x) for x in (0, n-1)) <= 1
        assert sum(wrong(x) <= r for x in range(n)) == vol
        assert alpha/2+(1-alpha)/n <= alpha
        old = alpha/2+(1-alpha)*vol/n
        tree = alpha+(1-alpha)*vol/n
        assert alpha < tree
        assert (old < alpha) == (k >= 10)  # at k=8 the uniform part is too large
        print("k, fixed ball, achieved, tree", k, old, alpha, tree)


if __name__ == "__main__":
    layouts()
    mixture()
