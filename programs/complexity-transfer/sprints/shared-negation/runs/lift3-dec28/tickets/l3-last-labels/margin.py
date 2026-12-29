"""Bit-parallel gate replay of last votes, merged ranks and the fused selector."""

from itertools import product
from math import exp


class Gates:
    def __init__(self, rows):
        self.rows = rows
        self.ones = 2**len(rows)-1
        self.binary = self.negations = 0

    def raw(self, f):
        return sum(int(bool(f(*x))) << i for i, x in enumerate(self.rows))

    def both(self, *xs):
        self.binary += max(0, len(xs)-1)
        out = self.ones
        for x in xs:
            out &= x
        return out

    def either(self, *xs):
        self.binary += max(0, len(xs)-1)
        out = 0
        for x in xs:
            out |= x
        return out

    def neg(self, x):
        self.negations += 1
        return self.ones ^ x

    def ge(self, xs, j):
        return self.ones if j <= 0 else xs[j-1] if j <= len(xs) else 0

    def merge(self, x, y):
        if len(x) == 1:
            return [self.either(x[0], y[0]), self.both(x[0], y[0])]
        odd, even = (self.merge(x[i::2], y[i::2]) for i in (0, 1))
        out = [a for pair in zip(odd, even) for a in pair]
        for j in range(1, len(out)-1, 2):
            p, q = out[j:j+2]
            out[j:j+2] = [self.either(p, q), self.both(p, q)]
        return out

    def sort(self, xs):
        if len(xs) <= 1:
            return xs
        n = 1 << (len(xs)-1).bit_length()
        padded = xs + [0]*(n-len(xs))
        return self.merge(self.sort(padded[:n//2]), self.sort(padded[n//2:]))[:len(xs)]

    def plus(self, x, y):
        return [self.either(*(self.both(self.ge(x, i), self.ge(y, k-i))
                              for i in range(max(0, k-len(y)), min(len(x), k)+1)))
                for k in range(1, len(x)+len(y)+1)]

    def insert(self, even, bit):
        return [w for j in range(len(even)+1)
                for w in (self.either(self.ge(even, j+1),
                                      self.both(self.ge(even, j), bit)),
                          self.ge(even, j+1))][:-1]

    def select(self, cuts):
        levels = (len(cuts)+1)//2
        size = 1 << (levels-1).bit_length()
        active = [self.ones]
        while len(active) < size:
            width = size // len(active)
            right = self.either(*(self.both(p, self.ge(cuts, 2*(j*width+width//2)))
                                  for j, p in enumerate(active)))
            left = self.neg(right)
            active = [self.both(p, q) for p in active for q in (left, right)]
        return self.either(*(self.both(p, self.ge(cuts, 2*j+1))
                             for j, p in enumerate(active)))


def replay(k, base, repeat):
    rows = list(product(range(3), (0, 1), range(base+1), range(3),
                        ((0, 0), (0, 1), (1, 1)), ((0, 0), (0, 1), (1, 1))))
    g = Gates(rows)
    tags = [g.raw(lambda j, *rest: i == j) for i in range(3)]
    yes, no = [g.raw(lambda j, sign, *rest: sign == i) for i in (1, 0)]
    small = [g.raw(lambda j, f, s, *rest: s > i) for i in range(base)]
    region = [g.raw(lambda j, f, s, r, *rest: r > i) for i in range(2)]
    take, keep = [g.raw(lambda j, f, s, r, w, z: w[i]) for i in (0, 1)]
    low, high = [g.raw(lambda j, f, s, r, w, z: z[i]) for i in (0, 1)]
    all_a, all_b = [], []
    for i in range(3):
        # Raw type j supplies ordinal (j+i) mod 3. The final two signals
        # override the correct earlier yes/no votes on exactly one type.
        extra = [g.either(*(tags[j] for j in range(3) if (j+i) % 3 >= q))
                 for q in (1, 2) for _ in range(k)]
        correct = g.either(*(tags[j] for j in range(3) if j != i))
        final_yes = g.both(tags[i], no)
        final_no = g.both(tags[i], yes)
        vote = g.either(final_yes, g.both(correct, yes))
        assert not (final_yes & final_no)
        assert vote == g.raw(lambda j, f, *rest: f ^ (j == i))
        b = g.plus(small, extra)
        cuts = g.insert(b, vote)
        all_a.extend(cuts[::2]*repeat)
        all_b.extend(cuts[1::2]*repeat)
    a, b = g.sort(all_a), g.sort(all_b)
    for index, (_, f, s, *rest) in enumerate(rows):
        shift = (3*k+3*s)*repeat
        for counts, total in ((b, shift), (a, shift+repeat*(1+f))):
            assert all((wire >> index & 1) == (j < total)
                       for j, wire in enumerate(counts))
    p = 3*k*repeat
    alpha, gap = 2*repeat, repeat
    m = 1+3*base
    cuts = []
    for j in range(m):
        l = p+j*gap
        if j:
            cuts.append(g.ge(b, l))
        cuts.append(g.either(g.ge(b, l+gap),
                             g.both(g.ge(b, l), g.ge(a, l+alpha))))
    evens = cuts[1::2]
    wrapped = [g.either(t, g.both(u, w))
               for t, u, w in zip(g.insert(evens, take), g.insert(evens, keep), cuts)]
    double = [w for w in evens for _ in range(2)]
    plus = g.plus([w for w in region for _ in range(2)], wrapped)
    lower, upper = [g.plus(g.insert(region, w), double) for w in (low, high)]
    full = [g.either(a0, g.both(a1, r)) for a0, a1, r in zip(lower, upper, plus)]
    assert g.negations == 0
    result = g.select(full)
    assert g.negations == (3+m-2).bit_length()
    expected = g.raw(lambda j, f, s, r, w, z: z[0] or z[1] and (w[0] or w[1] and f))
    assert result == expected
    # A separate signed circuit ignores every score and every trial.
    direct = Gates(rows)
    assert direct.either(low, direct.both(high, direct.either(
        take, direct.both(keep, direct.neg(no))))) == expected
    assert (direct.binary, direct.negations) == (4, 1)
    return len(rows), g.binary, g.negations


def power():
    # At zero common base the sum of rank motions vanishes. Each trial
    # fails somewhere. Check the exponential gain for all pair challenges.
    points = list(range(3))
    for k in [1, 4, 16, 64]:
        a = 1/(16*(1+2*k)**2)
        for x, y, u, v, t in product(points, points, points, points, range(2)):
            values = [int(x != i) - int(y == i)
                      + t*k*((u+i) % 3 - (v+i) % 3) for i in points]
            assert sum(values) == 1
            assert sum(1-exp(-a*w) for w in values)/3 >= a/4


if __name__ == "__main__":
    power()
    runs = [replay(k, base, repeat)
            for k, base, repeat in product((1, 4, 9), (0, 1, 2, 4), (1, 2))]
    print("648 exponential comparisons")
    print(len(runs), "DAGs", sum(z[0] for z in runs), "word checks",
          max(z[1] for z in runs), "maximum binary gates",
          sorted(set(z[2] for z in runs)), "NOT counts")
