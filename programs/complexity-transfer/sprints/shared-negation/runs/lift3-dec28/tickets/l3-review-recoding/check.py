"""Physical gate controls and sparse chains for the full recoding review."""
from bisect import bisect_left
from collections import Counter
from itertools import combinations, product
from random import Random


class Record:
    def __init__(self, k, low, high, v):
        self.k, self.low, self.high, self.v = k, low, high, v
        self.n = 1 << k
        self.d = (16*k-1).bit_length()
        self.weights = [(1 << t) + max(0, t-self.d+1)*((1 << t) >> self.d)
                        for t in range(k)]
        self.width = [3*self.n//2]
        self.steps = []
        for j in range(k+1):
            a, b = min(k, j+self.d), max(0, j-self.d-1)
            new = self.width[-1]//2 + ((2 << (k-a))-1 if a < k else 0)
            loss = self.width[-1]-new
            assert loss > 0
            self.steps.append((a, b, loss))
            self.width.append(new)
        self.qmax = self.width[0] + self.score(low)-self.score(high)
        assert self.width[-1] == 0 and self.qmax*16 > 7*self.n

    def score(self, p):
        return sum(w for i, w in enumerate(self.weights) if p >> i & 1)

    def history(self, p, weight):
        z = min(self.high, max(self.low, p))
        q = self.qmax*min(3*self.v, max(weight-self.v, 0))//(3*self.v)
        base = self.score(self.low)
        y, r, l = self.score(z)-base+q, 0, 0
        for j, (a, _, loss) in enumerate(self.steps):
            shift = self.k-a
            partial = max(0, self.score((z >> shift) << shift)-base) + q
            take = int(partial >= l+loss)
            r, l = 2*r+take, l+take*loss
            assert l <= y <= l+self.width[j+1]
        assert l == y
        return r


# Each column of the integer holds one complete evaluation. Only the two
# gate constructors and the edited NOT below implement circuit operations.
class Net:
    def __init__(self, tests):
        self.count, self.part = Counter(), 'source'
        self.one = (1 << len(tests))-1
        self.x = [sum((x >> j & 1) << i for i, (x, _) in enumerate(tests))
                  for j in range(80)]
        self.edits = [tuple(sum(int(e[j] == b) << i for i, (_, e) in enumerate(tests))
                            for b in (0, 1)) for j in range(len(tests[0][1]))]
        self.inputs = []

    def both(self, a, b):
        self.count[self.part] += 1
        return a & b

    def either(self, a, b):
        self.count[self.part] += 1
        return a | b

    def invert(self, bit):
        zero, one = self.edits[len(self.inputs)]
        self.inputs.append(bit)
        self.count["NOT"] += 1
        return ((self.one ^ bit) & ~zero) | one

    def extend(self, flags, bit, left):
        return [self.both(flag, val) for flag in flags for val in (left, bit)]

    def fold(self, a, b, tail):
        for i in reversed(range(len(a))):
            tail = self.either(self.both(a[i], b[i]), self.both(self.either(a[i], b[i]), tail))
        return tail


def rows():
    # K5 has ten common binary addresses and sixteen tuples per vertex.
    edges = list(combinations(range(5), 2))
    inc = [[f for f, ends in enumerate(edges) if i in ends] for i in range(5)]
    for bits in range(1024):
        yield [16*i + sum((bits >> f & 1) << t for t, f in enumerate(fs))
               for i, fs in enumerate(inc)]


def simulate(k, low, high):
    # Lower history at the all-zero address row. Upper history at the
    # all-zero table column, with the singleton charge at vertex zero.
    pos = sum(1 << a for a in next(rows()))
    neg = (1 << 80) - (1 << 16)
    code = Record(k, low, high, 5)
    honest = (-1,)*(k+1)
    rng = Random(51)
    sample = [sum(1 << a for a in r) for r in rows()]
    for _ in range(120):
        raw = rng.getrandbits(80)
        sample.extend([raw, pos | raw, neg & raw])
    tests = [(x, honest) for x in sample]
    for edit in product((-1, 0, 1), repeat=k+1):
        tests.extend([(pos, edit), (neg, edit)])
    net = Net(tests)
    # Positive exact DNF. The two promises are disjoint by the odd charge.
    base = 0
    for row in rows():
        term = net.x[row[0]]
        for i in row[1:]:
            term = net.both(term, net.x[i])
        base = net.either(base, term)
    net.part = 'weight'
    thresholds = [net.one]
    for x in net.x:
        old = thresholds+[0]
        thresholds = [net.one]+[net.either(old[i+1], net.both(x, old[i]))
                                for i in range(len(thresholds))]
    thresholds.append(0)
    histories = [[code.history(p, w) for w in range(81)] for p in range(1 << k)]
    assert all(h == sorted(h) for h in histories)
    net.part = 'control'

    def table(paths, flags, pivot, level, scale, plus, permanent=False):
        # All weight indices are constants found before connecting the gates.
        out = 0
        for p, yes in enumerate(flags):
            z = pivot(p)
            for r, on in enumerate(paths):
                if permanent and not low <= z < high:
                    t = net.one if z >= high else 0
                else:
                    goal = (scale*r+plus) << (k+1-level)
                    t = thresholds[bisect_left(histories[z], goal)]
                out = net.either(out, net.both(net.both(on, yes), t))
        return out

    def pass_through(paths, a, j, permanent):
        flags, raw, clamp, supplies = [net.one], [], [], []
        shared = None
        for i in range(a):
            # Old producer gates. The large cone depends on NOT 1 and
            # feeds both NOT 2 and NOT 3. NOT 4 directly negates NOT 3.
            net.part = 'settled' if permanent else 'copied'
            if i == 0:
                bit = base if k == 1 else net.x[17]
            elif i == 1:
                shared = supplies[0]
                for l in range(256):
                    shared = net.both(net.either(shared, net.x[16+l%64]),
                                      net.either(supplies[0], net.x[16+(l*7)%64]))
                bit = net.both(base, shared)
            elif i == 2:
                bit = net.both(supplies[1], shared)
            elif i == 3:
                bit = supplies[2]
            else:
                bit = 0  # dead padding
            net.part = 'control'
            hinge = net.fold(raw, supplies, bit)
            def split(p):
                return ((2*p+1) << (k-i-1))-1
            digit = 0
            for f, flag in enumerate(flags):
                x = split(f)
                val = net.one if x < low else (0 if x >= high else hinge)
                digit = net.either(digit, net.both(flag, val))
            left = (table(paths, flags, split, j, 1, 0, True) if permanent
                    else table(paths, flags, split, j+1, 2, 1))
            flags = net.extend(flags, digit, left)
            raw.append(bit)
            supplies.append(left)
            clamp.append(digit)
        if not permanent:
            tail = table(paths, flags, lambda p: p << (k-a), j+1, 2, 1)
            return net.fold(clamp, supplies, tail)
        net.part = 'suffix'
        # The original decision is base. This presentation uses the
        # last meaningful NOT output even though it could be simplified.
        ix = 0 if k == 1 else 3
        old = net.both(base, net.either(raw[ix], supplies[ix]))
        net.part = 'control'
        fallback = net.fold(raw, supplies, old)
        strict = table(paths, flags, lambda p: p, j, 1, 1)
        weak = table(paths, flags, lambda p: p, j, 1, 0)
        return net.either(strict, net.both(weak, fallback))

    paths = [net.one]
    for j, (a, b, _) in enumerate(code.steps):
        assert b == 0  # these small gate examples settle at completion
        answer = pass_through(paths, a, j, False)
        paths = net.extend(paths, answer, net.invert(answer))
    result = pass_through(paths, k, k+1, True)
    middle = 0 if k == 1 else 770
    assert net.count["NOT"] == k+1 and net.count['source'] == 5120
    assert net.count['settled'] == middle and net.count['suffix'] == 2
    assert net.count['copied'] == (k+1)*middle <= 2*code.d*middle
    assert net.count['weight'] == 80*81 and net.count['control'] <= 200*code.n**2
    mixed = 0
    for col, (x, edit) in enumerate(tests):
        accepted = result >> col & 1
        truth = base >> col & 1
        transcript = sum((val >> col & 1) << (k-j) for j, val in enumerate(net.inputs))
        if edit == honest:
            a = x >> 17 & 1
            shared = 1
            if a:
                shared = 0
                for l in range(256):
                    shared = (shared | (x >> (16+l%64) & 1)) & (x >> (16+(l*7)%64) & 1)
            b = truth & shared
            c = (1-b) & shared
            p = truth if k == 1 else ((8*a+4*b+2*c+(1-c)) << (k-4))
            assert accepted == truth and transcript == code.history(p, x.bit_count())
        elif x == pos:
            assert truth and transcript == 0
            assert accepted == int(0 not in edit)
        else:
            assert x == neg and not truth and transcript == (2 << k)-1
            assert accepted == int(1 in edit)
            mixed += int(0 in edit and 1 in edit)
    print("k, size, honest rows, nonempty edits, mixed", k, net.count.total(),
          len(sample)+2, 3**(k+1)-1, mixed)


def projections():
    # Deliberately skip weights. A constant old word puts the most visits
    # in any one offset bin. Also force abrupt old-word jumps.
    seen = 0
    for k in range(1, 11):
        n, v = 1 << k, 31
        code = Record(k, n//4, n-1-n//4, v)
        for weights in (range(v, 4*v+1), range(v, 4*v+1, 3),
                        [w for w in range(v, 4*v+1) if w % 7 in (0, 2, 6)]):
            for jump in (False, True):
                words = [code.history((n-1)*int(jump and w > 2*v), w) for w in weights]
                assert words == sorted(words)
                for subset in range(1, 2*n):
                    cnt = Counter(word & subset for word in words)
                    patterns = 1 << subset.bit_count()
                    assert max(cnt.values()) * 7 * patterns <= 14*n+6*16*v
                    assert len(cnt) * (14*n+6*16*v) >= 7*len(weights)*patterns
                    seen += 1
    print("projected chain checks", seen)


def boundaries():
    crossings = early = 0
    for k in range(1, 65):
        v = 1 << k
        code = Record(k, 0, v-1, v)
        assert all(w << j < 2*v for j, w in enumerate(code.width))
        for i in range(1, k+1):
            assert sum(b < i < a for a, b, _ in code.steps) <= 2*code.d
            j = min(k+1, i+code.d+1)
            for z in {1 << (k-i), v-(1 << (k-i))}:
                for p in (z-1, z):
                    assert code.score(p) == p+sum(((1 << t) >> code.d)*(p >> t)
                                                   for t in range(k))
                assert code.score(z)-code.score(z-1) > code.width[j]
                # Recover either side at the first permanent comparison.
                w = 2*v+i
                skip = k+1-j
                assert code.history(z-1, w) >> skip < code.history(z, w) >> skip
                crossings += 1
                early += j < k+1
    print("carry comparisons, before final depth", crossings, early)


if __name__ == "__main__":
    simulate(1, 0, 0)
    simulate(4, 5, 10)
    simulate(5, 10, 20)
    projections()
    boundaries()
