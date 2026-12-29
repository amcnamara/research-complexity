"""Compile settled maps and compare with the original physical interval replay."""
from itertools import product
from random import Random
from conversion import replay


class Region:
    def __init__(self, net, dual, changed):
        self.net = net
        self.times, self.plus = ("|", "&") if dual else ("&", "|")
        self.one = 0 if dual else 1
        self.changed = set(changed)

    def leaf(self, x):
        if x in self.changed:
            return {frozenset([x]): self.one}
        return {frozenset(): x}

    def combine(self, op, x, y):
        result = {}

        def store(key, wire):
            if key in result:
                result[key] = self.net.add(self.plus, result[key], wire)
            else:
                result[key] = wire

        if op == self.plus:
            result.update(x)
            for t, v in y.items():
                store(t, v)
        else:
            for s, u in x.items():
                for t, v in y.items():
                    val = (v if u == self.one else u if v == self.one
                           else self.net.add(self.times, u, v))
                    store(s | t, val)
        return result

    def unpack(self, data):
        out = None
        for key, w in data.items():
            for i in sorted(key):
                w = self.net.add(self.times, w, i)
            out = w if out is None else self.net.add(self.plus, out, w)
        return out


def visit_count(h, i, f):
    return sum(b < i and f <= a for _, _, a, b in replay.rounds(h))


def actual(net, out):
    table = dict(enumerate(net.raw))
    for u, (op, args) in net.ops.items():
        x = table[args[0]]
        if op == "~":
            table[u] = x ^ net.full
        else:
            y = table[args[1]]
            table[u] = x & y if op == "&" else x | y
    return table[out]


def one_network(rows, h, m, terms, rewrite, runs):
    net = replay.Net(rows, h, m)
    raw = list(range(2, len(net.raw)))
    common = raw[0]
    for j in range(24):
        common = net.add("|" if j % 3 else "&", common, raw[j % len(raw)])
    # Earlier true outputs can become settled locally, past the first
    # 2d+3 positions. Incoming binary gates remain outside each region.
    cuts = [net.add("~", common)]
    originals, charges, stable = 0, 0, 0
    for f in range(2, h+1):
        e = max(0, f - 2*h.bit_length() - 3)
        dual = f % 2 == 0
        new = [net.add("|" if dual else "&", cuts[-1], x)
               for x in raw]
        start = len(net.ops)
        region = Region(net, dual, cuts[e:] + new)
        leaf = region.leaf if rewrite else lambda x: x
        combine = region.combine if rewrite else net.add
        out = None
        for i in range(terms):
            x = leaf(raw[(i//2) % len(raw)])
            x = combine(region.times, x, leaf(common if i % 3 else raw[0]))
            x = combine(region.times, x, leaf(cuts[i % len(cuts)]))
            x = combine(region.times, x, leaf(new[i % len(new)]))
            out = x if out is None else combine(region.plus, out, x)
        g = 4*terms-1
        visits = 1+visit_count(h, f-1, f)
        originals += g
        static = len(net.ops)-start
        if rewrite:
            keys = len(out)
            r = keys-1+sum(map(len, out))
            out = region.unpack(out)
            assert len(net.ops)-start == static+r
            assert static <= g-terms-(keys-1)
            charges += static+visits*r
            stable += int(e > 0)
        else:
            assert static == g
        cuts.append(net.add("~", out))
    net.layers()
    predicted = replay.price(h, m, net.spans)
    shared = 24 + sum(len(raw)*(1+visit_count(h, f-1, f)) for f in range(2, h+1))
    if rewrite:
        assert predicted <= replay.price(h, m, {})+shared+charges
    if runs:
        net.replay()
        assert predicted == net.size
    return actual(net, cuts[-1]), predicted, charges-originals, stable


def arbitrary():
    rng = Random(446)
    seen = 0
    rows = [(0, x) for x in range(64)]
    for dual, width, _ in product((False, True), range(7), range(25)):
        net = replay.Net(rows, 0, 1)
        reg = Region(net, dual, range(2, 2+width))
        vals = [(x, reg.leaf(x)) for x in range(2, 8)]
        for i in range(12):
            x, y = rng.choice(vals), rng.choice(vals)
            op = rng.choice(["&", "|"])
            vals.append((net.add(op, x[0], y[0]), reg.combine(op, x[1], y[1])))
        old, coeff = vals[-1]
        new = reg.unpack(coeff)
        assert actual(net, old) == actual(net, new)
        seen += len(rows)
    return seen


def main():
    trials = cases = late = 0
    for h in (2, 3, 4, 5, 6, 12, 17, 24, 32):
        runs = h <= 6
        m = min(5, 1 << h)
        rows = list(product(range(m), range(64)))
        terms = 96 if runs else 768
        before, after = [one_network(rows, h, m, terms, flag, runs)
                         for flag in (False, True)]
        assert before[0] == after[0]
        if h == 2:
            print("first complete gate prices", before[1], after[1])
        assert after[1] < before[1]
        late += after[3]
        cases += len(rows)
        trials += 1
    print(trials, "layouts,", cases, "cases,", late, "regions with positive cutoff")
    print(arbitrary(), "arbitrary map evaluations")
    for h in range(1, 90):
        for f in range(1, h+1):
            e = max(0, f-2*h.bit_length()-3)
            assert visit_count(h, e, f) == 0


if __name__ == "__main__":
    main()
