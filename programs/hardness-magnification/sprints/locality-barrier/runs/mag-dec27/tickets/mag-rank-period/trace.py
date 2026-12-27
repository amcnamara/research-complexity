"""Exact four-address-bit incidence and signed factor checks, with t = k = 1.

This finite control uses all input words, no MCSP labels. Packed integers
encode truth tables of gates across the 65,536 words.
"""
from random import Random


N = 16
WORDS = 1 << N
ALL = (1 << WORDS)-1
S = range(3, N)
BLOCKS = range(4)
PARTITIONS = (((0, 1), (2, 3)), ((0, 2), (1, 3)))


def parity(a, b):
    return (a & b).bit_count() % 2


def one_column(i):
    low = (1 << (1 << i))-1
    return ALL ^ (ALL//((1 << (2 << i))-1)*low)


class Trace:
    def __init__(self):
        self.bits = [one_column(i) for i in range(N)]
        self.tests = []
        self.top = self.test([], 0)
        self.bottom = self.test([], 1)

    def test(self, ports, cut):
        # Evaluate a signed score on all Boolean patterns by a unary count.
        ports = list(ports)
        self.tests.append((ports, cut))
        terms = []
        for i, a in ports:
            assert i < len(self.bits)
            if a < 0:
                terms.append((ALL ^ self.bits[i], -a))
                cut -= a
            else:
                terms.append((self.bits[i], a))
        dp = [ALL]+[0]*max(cut, 0)
        for column, amount in terms:
            for j in range(cut, 0, -1):
                dp[j] |= column & dp[max(0, j-amount)]
        self.bits.append(dp[-1])
        return len(self.bits)-1

    def count(self, inputs, cut):
        return self.test(((i, 1) for i in inputs), cut)

    def negate(self, i):
        return self.test([(i, -1)], 0)

    def either(self, inputs):
        return self.count(inputs, 1)

    def both(self, inputs):
        items = list(inputs)
        return self.count(items, len(items))

    def unequal(self, i, j):
        return self.either([self.test([(i, 1), (j, -1)], 1),
                            self.test([(i, -1), (j, 1)], 1)])

    def labels(self):
        # Instead of elimination use the finite span recurrence on 16 vectors.
        span = [self.top]+[self.bottom]*(N-1)
        for d in S:
            passed = self.negate(self.count((self.unequal(i, i ^ d) for i in S), 3))
            span = [self.either([x, self.both([passed, span[i ^ d]])])
                    for i, x in enumerate(span)]
        missing = [self.negate(x) for x in span]
        matches = [self.both(missing[i] if parity(i, b) else span[i] for i in range(N))
                   for b in range(N)]
        valid = self.either(matches)
        label = [self.either(matches[b] for b in range(N) if parity(i, b)) for i in range(N)]
        return valid, label

    def fiber_values(self, label):
        in_zero = [self.negate(i) for i in label]
        off = [self.negate(i) for i in range(N)]
        table = []
        for group in (in_zero, label):
            ports = [(self.both([i, g]), 1) for i, g in enumerate(group)]
            ports += [(self.both([off[i], g]), -1) for i, g in enumerate(group)]
            table.append(self.test(ports, 1))
        return [self.either([self.both([table[0], in_zero[i]]),
                             self.both([table[1], label[i]])]) for i in range(N)]

    def bucket(self, u, a, positions):
        ports = [(4*u+i, 1 << j) for j, i in enumerate(positions)]
        ports += [(4*a+i, -(1 << j)) for j, i in enumerate(positions)]
        return self.either([self.test(ports, 1), self.test(((i, -w) for i, w in ports), 1)])

    def verification(self, label, candidate, partitions=PARTITIONS, cap=2,
                     check_clean=True, require=True):
        clean = {a: self.negate(self.either(self.unequal(i, candidate[i])
                                            for i in range(4*a, 4*a+4))) for a in BLOCKS}
        covered, contributions = [], []
        for u in BLOCKS:
            good = {}
            scores = {}
            for a in BLOCKS:
                same = self.negate(self.unequal(label[4*u], label[4*a]))
                good[a] = self.both([same, clean[a]]) if check_clean else same
                hits = [[self.bucket(u, a, positions) for positions in part]
                        for part in partitions]
                scores[a] = [self.either(self.count(bits, j) for bits in hits)
                             for j in range(1, cap+1)]
            covered.append(self.either(good.values()))
            for j in range(cap):
                contributions.append(self.either(self.both([good[a], scores[a][j]])
                                                 for a in BLOCKS))
        within = self.negate(self.count(contributions, 2))
        return self.both(covered + [within]) if require else within

    def prices(self):
        lam = [0]*len(self.bits)
        lam[-1] = 1
        negative = [0]*len(self.bits)
        for j in range(len(self.bits)-1, N-1, -1):
            ports, _ = self.tests[j-N]
            # Keep repeated ports separately. This gives a possibly larger budget.
            for i, a in ports:
                lam[i] += lam[j]*abs(a)
                negative[i] += lam[j]*max(-a, 0)
        M = max(1, *lam[:N])
        lam[:N] = [M]*N
        c = negative.copy()
        for j, (_, cut) in enumerate(self.tests, N):
            c[j] += lam[j]*(cut-1)
        return M, lam, c

    def margins(self, word, lam, c):
        bits = [(v >> word) & 1 for v in self.bits]
        f = [bits[i]*lam[i] for i in range(N)]+[0]*len(self.tests)
        for j, (ports, cut) in enumerate(self.tests, N):
            score = sum(a*bits[i] for i, a in ports)
            assert bits[j] == int(score >= cut)
            f[j] += lam[j]*score
            for i, a in ports:
                f[i] -= lam[j]*a*bits[j]
        s = [val-c[i]-int(i == len(bits)-1) if bits[i] else c[i]-val
             for i, val in enumerate(f)]
        assert min(s) >= 0
        return bits, f, s


def exhaustive():
    trace = Trace()
    valid, labels = trace.labels()
    candidate = trace.fiber_values(labels)
    verify = trace.verification(labels, candidate)
    out = trace.both([valid, verify])
    # The centers are precisely affine functions when at most one parity is used.
    centers = {sum((parity(a, z) ^ b) << z for z in range(N))
               for a in range(N) for b in range(2)}
    yes = {c ^ e for c in centers for e in [0]+[1 << i for i in range(N)]}
    assert trace.bits[out] == sum(1 << w for w in yes)
    assert len(yes) == 544
    count = lambda a: a.bit_count()
    print("yes", len(yes), "no", WORDS-len(yes), "invalid spans",
          WORDS-count(trace.bits[valid]), "valid spans failing verification",
          count(trace.bits[valid] & (ALL ^ trace.bits[verify])))
    M, lam, c = trace.prices()
    rng = Random(20261227)
    for x in sorted(yes):
        y = rng.randrange(WORDS)
        while y in yes:
            y = rng.randrange(WORDS)
        zx, fx, sx = trace.margins(x, lam, c)
        zy, fy, sy = trace.margins(y, lam, c)
        distance = (x ^ y).bit_count()
        skew = sum((a-b)*(u-v) for a, b, u, v in zip(zx, zy, fx, fy))
        assert skew == M*distance
        assert (zx[-1], zy[-1]) == (1, 0)
        for scale in (1, 3):
            # Integer numerator with denominator scale*M. Add scale-1 once at output.
            products = 0
            for i, (a, b) in enumerate(zip(zx, zy)):
                for bit in (0, 1):
                    if i == out and bit == 0:
                        continue
                    row = scale*sx[i]+(scale-1 if i == out else 0)
                    products += ((a == bit)*row)*(b != bit)
                    products += (scale*(a == bit))*((b != bit)*sy[i])
            assert products == scale*M*distance-1
    print("toy gates", len(trace.tests), "wires", sum(len(p) for p, _ in trace.tests),
          "budget", M, "shifted entries", 2*len(yes))


def drop_hypotheses():
    # Keep the proposed center zero. Concentrate two differences in the first block.
    tr = Trace()
    zeros = [tr.bottom]*N
    good = tr.verification(zeros, zeros)
    short = tr.verification(zeros, zeros, cap=1)
    weak = tr.verification(zeros, zeros, partitions=PARTITIONS[:1])
    no_cover = tr.verification(zeros, zeros, require=False)
    assert tr.bits[good] == 1 + sum(1 << (1 << i) for i in range(N))
    for test in (short, weak):
        assert (tr.bits[test] >> 3) & 1 and not ((tr.bits[good] >> 3) & 1)
    # If no representative is required, the empty OR can falsely report zero.
    assert (tr.bits[no_cover] >> 0x1111) & 1
    # The full all-candidate OR would overcount one damaged representative.
    raw = tr.verification(zeros, zeros, check_clean=False)
    assert not (tr.bits[raw] >> 1) & 1
    print("fixed center errors from cap t, one partition, no coverage, no clean test",
          *[(tr.bits[z] ^ tr.bits[good]).bit_count() for z in (short, weak, no_cover, raw)])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    exhaustive()
    drop_hypotheses()
