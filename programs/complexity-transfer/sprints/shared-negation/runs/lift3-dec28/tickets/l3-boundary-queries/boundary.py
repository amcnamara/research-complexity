"""Actual binary wires of the boundary transformation, with one shared NOT."""

from itertools import product


def fiber(d, x):
    return sum(1 << a for a in range(16) if a % (1 << d) == x)


class Front:
    def __init__(self, degrees):
        self.gates = []
        self.dep = []
        self.degrees = degrees
        self.blocks = []
        avail = []
        full = []
        live = []
        widths = []
        for d in degrees:
            self.blocks.append(list(range(len(widths), len(widths)+d+1)))
            widths.extend([d]+[1]*d)
        self.n = len(widths)
        for i, d in enumerate(widths):
            ports = [self.node('port', i, a) for a in range(16)]
            sets = [ports[j::2**d] for j in range(2**d)]
            avail.append([self.fold('or', s) for s in sets])
            full.append(self.fold('or', [self.fold('and', s) for s in sets]))
            live.append(self.fold('or', avail[i]))
        self.l = self.fold('and', live)
        self.f = self.fold('and', full)
        self.z = self.node('not', self.f, self.f)
        route = self.node('and', self.l, self.z)
        self.y = [self.node('or', self.f, self.node('and', route, j))
                  for j, (op, _, _) in enumerate(list(self.gates)) if op == 'port']
        self.tests = []
        for block in self.blocks:
            hi = []
            for a in range(1, 2**(len(block)-1)):
                bits = [a >> j & 1 for j in range(len(block)-1)]
                order = sorted(range(len(bits)), key=lambda j: -bits[j])
                hi.append(self.fold('and', [avail[block[0]][a]] +
                                    [avail[block[j+1]][bits[j]] for j in order]))
            common = self.node('or', self.fold('or', hi), self.z)
            self.tests.append(self.fold('and', [self.node('or', avail[i][0], common)
                                                for i in block]))
        # Include one final binary AND per test with the original decision.
        self.cost = len(self.gates)-16*self.n+len(self.tests)
        assert self.cost <= 64*self.n+85*len(self.tests)
        assert sum(op == 'not' for op, *_ in self.gates) == 1

    def node(self, op, i, j):
        self.gates.append((op, i, j))
        self.dep.append({i} if op == 'port' else self.dep[i] | self.dep[j])
        return len(self.gates)-1

    def fold(self, op, xs):
        a = xs[0]
        for x in xs[1:]:
            a = self.node(op, a, x)
        return a

    def run(self, rows, force=None):
        v = []
        for op, i, j in self.gates:
            if op == 'port':
                val = rows[i] >> j & 1
            elif op == 'not':
                val = (1-v[i]) if force is None else force
            elif op == 'and':
                val = v[i] & v[j]
            else:
                val = v[i] | v[j]
            v.append(val)
        return (v[self.f], tuple(v[i] for i in self.y), tuple(v[i] for i in self.tests),
                tuple(x for x, a in zip(v, self.dep) if len(a) > 1))

    def words(self, a, b, blank=0):
        rows = []
        for d in self.degrees:
            mask = 2**d-1
            rows.append(fiber(d, a & mask))
            rows.extend(0 if blank >> j & 1 else fiber(1, b >> j & 1)
                        for j in range(d))
            a, b, blank = a >> d, b >> d, blank >> d
        return rows


def records():
    n = 0
    for layout in ((1,), (2,), (3,), (4,), (1, 2, 3), (3, 3), (4, 2)):
        front = Front(layout)
        w = sum(layout)
        base = front.run(front.words(0, 0))
        assert base[0] and all(base[1]) and all(base[2])
        for x in range(1, 1 << w):
            match = front.run(front.words(x, x))
            assert match[:3] == base[:3]
            assert all(a <= b for a, b in zip(base[3], match[3]))
            assert base[3] != match[3]
            for mask in (x, 2**w-1):
                e = front.run(front.words(0, 0, mask))
                f = front.run(front.words(x, x, mask))
                assert e == f and not e[0] and not any(e[1])
            for a, b in ((0, x), (x, 0)):
                wrong = front.run(front.words(a, b))
                assert wrong[:2] == base[:2] and not all(wrong[2])
                assert all(front.run(front.words(a, b), force=1)[2])
            n += 1
        assert not any(front.run([1]*front.n, force=0)[1])
    print('ordered match pairs with both blanks and both crosses', n)


def projected():
    # One center of degree d and d leaves, every projected permission choice.
    n = bad = 0
    for d in range(1, 5):
        for leaf in product(range(4), repeat=d):
            allowed = sum(1 << a for a in range(2**d)
                          if all(b >> (a >> j & 1) & 1 for j, b in enumerate(leaf)))
            # All center permissions at once, encoded by a Python integer.
            num = 2**(2**d)
            ones = (1 << num)-1
            ports = [(ones // (1+(1 << (1 << a)))) << (1 << a) for a in range(2**d)]
            high = truth = 0
            for a, col in enumerate(ports):
                if allowed >> a & 1:
                    truth |= col
                if not a:
                    continue
                term = col
                for j, b in enumerate(leaf):
                    if not (b >> (a >> j & 1) & 1):
                        term = 0
                high |= term
            test = ports[0] | high
            for b in leaf:
                test &= (ones if b & 1 else 0) | high
            assert test == truth
            n += num
        for a in range(2**d):
            for j in range(d+1):
                # If a is nonzero, omit one literal from its product.
                # If zero, omit one factor from its product of ORs.
                c = a ^ int(j == 0)
                q = a ^ ((1 << (j-1)) if j else 0)
                assert c != q
                accepts = [c == a] + [not ((q ^ a) >> t & 1) for t in range(d)]
                assert not accepts[j] and all(accepts[:j]+accepts[j+1:])
                bad += 1
    print('projected assignments and omitted-factor witnesses', n, bad)


def repair():
    n = 0
    for d in range(1, 5):
        for slope in range(16):
            for parity in range(2):
                support = sum(1 << a for a in range(16)
                              if (a & slope).bit_count() % 2 == parity)
                if not any(support & fiber(d, x) == fiber(d, x) for x in range(1 << d)):
                    continue
                assert slope >> d == 0
                for a in range(16):
                    if support >> a & 1:
                        assert (slope & (a % (1 << d))).bit_count() % 2 == parity
                        n += 1
    print('covered local choices repaired', n)


if __name__ == '__main__':
    records()
    projected()
    repair()
