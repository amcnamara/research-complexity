"""Physical binary gates for one ordered test inside a residual square."""

from itertools import product


def patterns(d):
    return [(1 << j)-1 for j in range(d)] + [(1 << d)-(1 << j) for j in range(d)]


class Chain:
    def __init__(self, d):
        self.d = d
        # Raw ports for the two active choices of each A,B terminal.
        # The remaining three inputs are outside, fixed support, and constant one.
        self.start = 4*d+3
        self.gates = []
        outside, support, one = range(4*d, self.start)
        self.literal = lambda i, b: [4*i+2+b, 4*i+b]  # B before A

        def op(name, l, r):
            self.gates.append((name, l, r))
            return self.start+len(self.gates)-1

        self.either = lambda l, r: op('|', l, r)
        self.both = lambda l, r: op('&', l, r)
        active = one
        for i in range(0, 4*d, 2):
            active = self.both(active, self.either(i, i+1))
        self.f = self.both(active, support)
        self.z = op('~', self.f, self.f)
        self.r = self.both(self.either(outside, self.z), self.either(outside, active))
        self.y = [self.both(i, self.r) for i in range(4*d)]

        # Positions d through 2d-1. Pivot one, then return earlier bits to zero.
        suffix = [self.both(*self.literal(d-1, 1))]
        for j in range(d-1):
            b, a = self.literal(j, 0)
            suffix.append(self.both(self.both(suffix[-1], b), a))
        t = self.z
        q = one
        for j in reversed(range(d)):
            if j < d-1:
                for s in self.literal(j, 1):
                    q = self.both(q, self.either(t, s))
            t = self.both(q, self.either(t, suffix[j]))

        # Positions 0 through d-1. The late result masks every earlier prefix.
        prefix = [one]
        for j in range(d-1):
            b, a = self.literal(j, 1)
            pair = self.both(self.either(t, b), self.either(t, a))
            prefix.append(self.both(prefix[-1], pair))
        q = one
        for j in reversed(range(d)):
            for s in self.literal(j, 0):
                q = self.both(q, self.either(t, s))
            t = self.both(q, self.either(t, prefix[j]))
        self.tail = t

        # Remaining patterns have at least two adjacent changes.
        state = {(None, 0): one}
        for j in range(d):
            next_state = {}
            for b in (0, 1):
                allowed = self.both(*(self.either(t, s) for s in self.literal(j, b)))
                for (prev, changes), v in state.items():
                    key = (b, min(2, changes + (prev is not None and prev != b)))
                    term = self.both(v, allowed)
                    if key in next_state:
                        term = self.either(term, next_state[key])
                    next_state[key] = term
            state = next_state
        test = t
        for (_, changes), v in state.items():
            if changes == 2:
                test = self.either(test, v)
        self.test = test
        self.pick = self.both(self.f, test)
        assert sum(name == '~' for name, *_ in self.gates) == 1
        assert len(self.gates) <= 80*d+10

    def evaluate(self, raw, outside=0, support=1, one=1):
        v = list(raw)+[outside, support, one]
        for name, l, r in self.gates:
            v.append(v[l] & v[r] if name == '&' else
                     v[l] | v[r] if name == '|' else one ^ v[l])
        return v

    def run(self, x, y, blank=0):
        ports = []
        for i in range(self.d):
            ports.extend([(x >> i & 1) == b for b in range(2)])
            ports.extend([not (blank >> i & 1) and (y >> i & 1) == b for b in range(2)])
        return self.evaluate(ports)


def exact():
    n = 0
    # All projected permissions in parallel. Check all four outside/support modes.
    for d in range(1, 6):
        c = Chain(d)
        full = (1 << (1 << (4*d)))-1
        p = [(full // ((1 << (1 << j))+1)) << (1 << j) for j in range(4*d)]
        need = live = full
        for j in range(0, len(p), 4):
            a, b, u, v = p[j:j+4]
            need &= (a & u) | (b & v)
            live &= (a | b) & (u | v)
        on_chain = 0
        for x in patterns(d):
            term = full
            for j in range(d):
                a, b = c.literal(j, x >> j & 1)
                term &= p[a] & p[b]
            on_chain |= term
        for outside, support in product((0, full), repeat=2):
            v = c.evaluate(p, outside, support, full)
            assert v[c.pick] == need & support
            assert v[c.tail] == (full ^ v[c.f]) | on_chain
            assert v[c.r] == outside | (live & (full ^ support))
            assert [v[i] for i in c.y] == [x & v[c.r] for x in p]
            n += 1 << (4*d)
        del v
    print('projected inputs with both exterior controls', n)


def ordered():
    count = omitted = 0
    for d in (1, 2, 3, 4, 5, 8, 16, 24):
        c = Chain(d)
        xs = patterns(d)
        assert len(set(xs)) == 2*d
        high = [c.run(x, x) for x in xs]
        for a, b in zip(high, high[1:]):
            assert all(l <= r for l, r in zip(a[c.start:], b[c.start:]))
            assert a[c.start:] != b[c.start:]
        for i, x in enumerate(xs):
            for y in xs[i+1:]:
                for left, right in ((x, y), (y, x)):
                    v = c.run(left, right)
                    assert v[c.f] and not (v[c.r] or v[c.pick])
                for mask in {x ^ y, (1 << d)-1}:
                    a, b = c.run(x, x, mask), c.run(y, y, mask)
                    assert a[c.start:] == b[c.start:]
                    assert not (a[c.f] or a[c.r] or a[c.pick])
                    omitted += 1
                count += 1
    print('ordered pairs, common blank pairs', count, omitted)


def changes():
    # Necessary witnesses for consecutive comparisons, independent of the circuit.
    def walk(d, path, times):
        i = len(path)
        assert i <= 2*d
        n = int(i == 2*d)
        for y in range(1 << d):
            if y in path:
                continue
            edges = [b for b in range(d) if (path[-1] ^ y) >> b & 1]
            if not any(len(times[b]) < 2 for b in edges):
                continue
            new = [row + [i] if b in edges else row for b, row in enumerate(times)]
            reverse = {j for row in new for j in row[:1]+row[-1:]}
            if len(reverse) == i:
                n += walk(d, path+[y], new)
        return n

    for d in range(1, 5):
        n = walk(d, [0], [[] for _ in range(d)])
        assert n
        print('extremal paths starting at zero', d, n)


if __name__ == '__main__':
    exact()
    ordered()
    changes()
