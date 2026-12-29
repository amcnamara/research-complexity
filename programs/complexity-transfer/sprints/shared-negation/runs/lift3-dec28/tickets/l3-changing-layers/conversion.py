"""Combine the pinned prefix replay with the counted guard layout."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
from random import Random

from guard import Layout

source = Path(__file__).resolve().parents[1] / "l3-residual-cost" / "replay.py"
assert sha256(source.read_bytes()).hexdigest() == (
    "6200f2172703a0d573e5e6e531b72dba147fa2afc1597af9e649c98e2f98f9aa")
spec = spec_from_file_location("replay", source)
replay = module_from_spec(spec)
spec.loader.exec_module(replay)


class Search(replay.Net):
    """Observe existing physical wires without charging any new gates."""
    def __init__(self, rows, h, m):
        super().__init__(rows, h, m)
        self.lookups, self.history = [], []

    def table(self, *args):
        wire = super().table(*args)
        self.lookups.append(wire)
        return wire

    def gate(self, op, x, y=None):
        if op == "~":
            self.history.append(x)
        return super().gate(op, x, y)

    def extend(self, flags, bit, comp):
        # The last exact path records the retained rails as well.
        self.pairs.append((bit, comp))
        return super().extend(flags, bit, comp)

    def run(self, b, thresholds):
        self.pairs = []
        assert self.rank == thresholds
        self.rank = thresholds
        taps = []
        for i in range(b):
            p = 2 + i
            for j, z in enumerate(taps):
                p = self.add(("|", "&")[(i+j) % 2], p, z)
            taps.append(self.add("~", p))
        self.replay()
        return self.lookups[-self.m:]


def cost(m, groups):
    A = max([0] + [o+d for o, d, _ in groups])
    K, J = m*(A+1), m+A
    charge = 2*A + 2*K + (J-1) + K + (K-m) + (K-A-1)
    for _, d, wires in groups:
        q = len(wires)
        charge += 2*q*q + 2*q*(q-1)**2 + d + q*(2*d-1) + 2*q
    return charge


def count_at(x, wires):
    return sum((x >> i) & 1 for i in wires)


def delta(x, groups):
    return max([0] + [o+min(t, d) for o, d, xs in groups
                      if (t := count_at(x, xs))])


def schedule(gates, m, tests, groups, raw):
    A = max([0] + [o+d for o, d, _ in groups])
    buckets = [0]*(A+1)
    sub = []
    for o, d, xs in groups:
        vec = [raw[i] for i in xs]
        t = gates.unary(vec)
        sub.append([gates.unary(vec[:i]+vec[i+1:]) for i in range(len(vec))])
        for j in range(1, d+1):
            buckets[o+j] = gates.either(buckets[o+j], t[j])

    def suffix(bucket):
        out = [gates.one] + [0]*len(bucket)
        for j in range(len(bucket)-1, 0, -1):
            out[j] = gates.either(out[j+1], bucket[j])
        return out

    levels = suffix(buckets)
    pairs = {(r, j): gates.both(tests[r], levels[j])
             for r in range(m) for j in range(A+1)}
    sums = [0]*(m+A)
    for (r, j), x in pairs.items():
        sums[r+j] = gates.either(sums[r+j], x)
    return A, sub, pairs, suffix(sums)


def finish(gates, m, groups, A, sub, pairs, flags):
    exact = {(r, j): gates.both(x, flags[r+j]) for (r, j), x in pairs.items()}
    ranks = [gates.union(exact[r, j] for j in range(A+1)) for r in range(m)]
    levels = [gates.union(exact[r, j] for r in range(m)) for j in range(A+1)]
    cap = []
    for v in levels[:-1]:
        cap.append(gates.either(cap[-1] if cap else 0, v))
    outputs = []
    for (o, d, xs), tables in zip(groups, sub, strict=True):
        for tab in tables:
            inv = gates.union(gates.both(cap[o+j], tab[j]) for j in range(d))
            outputs.append(gates.either(0, gates.both(gates.one, inv)))
    return ranks, levels, outputs


def stress(gates, rails, expected, ports):
    # The signed suffix receives the restored negative slots and positive
    # raw mates. Different earlier pairs enter each block. All binary gates
    # in this deliberately full dualization use precisely two gates.
    start = gates.size
    pos, neg = tuple(zip(*rails))
    assert list(neg) == expected
    one = gates.one
    signals = list(rails)
    gold = list(pos)
    for a in range(1, 10):
        x, y = signals[-1]
        g = gold[-1]
        for j in range(40):
            index = 0 if j % 5 == 0 else (j*7 + a*a) % len(signals)
            p, n = signals[index]
            h = gold[index]
            if (a+j) % 3:
                x, y, g = gates.both(x, p), gates.either(y, n), g & h
            else:
                x, y, g = gates.either(x, p), gates.both(y, n), g | h
            assert (x, y) == (g, one ^ g)
        signals.append((y, x))
        gold.append(one ^ g)
    for port in ports:
        assert gates.both(port, signals[-1][0]) == (port & gold[-1])
    assert gates.size - start == 2*9*40 + len(ports)


def trial(m, b, n, groups, full=False):
    # Independent rank and all observations. For b>0 run an actual
    # physical prefix circuit before retrieving the two rank operands.
    rows = list(product(range(m), range(1 << n)))
    pack = lambda rule: sum(int(rule(r, x)) << j for j, (r, x) in enumerate(rows))
    tests = [pack(lambda r, x: r >= j) for j in range(m)]
    raw = [pack(lambda r, x: x >> j & 1) for j in range(n)]
    gates = Layout(rows)
    A, sub, pairs, sums = schedule(gates, m, tests, groups, raw)
    J = m+A
    h = max(b, (J-1).bit_length())
    if b:
        net = Search([(r+delta(x, groups), x) for r, x in rows], h, J)
        flags = net.run(b, sums)
        assert net.nots == h+3
        # Net.replay checks every physical gate, bit and recovered word.
        assert net.size == replay.price(h, J, net.spans)
        selector = 0
    else:
        flags = gates.select(sums[:-1])
        selector = 4*((1 << h)-1)
        assert gates.no == h
    ranks, levels, out = finish(gates, m, groups, A, sub, pairs, flags)
    assert gates.size == cost(m, groups) + selector
    assert all(v == pack(lambda r, x: r == j) for j, v in enumerate(ranks))
    assert all(v == pack(lambda r, x: delta(x, groups) == j)
               for j, v in enumerate(levels))
    j = 0
    for o, d, xs in groups:
        for i in xs:
            must = pack(lambda r, x: (x >> i) & 1 == 0 and count_at(x, xs) < d
                        and delta(x, groups) <= o + count_at(x, xs))
            assert not (out[j] & raw[i])
            assert (out[j] & must) == must
            j += 1
    if full:
        rails = list(zip(raw, out, strict=True))
        if b:
            # On the full-group stress sizes the entire final word
            # becomes permanent at the finish. Use these exact wires.
            assert max(t[3] for t in replay.rounds(h)) == 0
            rails.extend(net.pairs[-h:][:b])
        stress(gates, rails, [gates.one ^ v for v, _ in rails], raw)
    return len(rows)


def collisions():
    # Retain three NOT inputs on three raw wires. Toggle two other ports,
    # fixing weight and a missing port in the nonsingleton block. Keep
    # the release bit fixed within a pair. Only the singleton changes.
    checked = 0
    for release, old in product(range(2), range(8)):
        rows = []
        for singleton in range(2):
            x = old + (singleton << 3) + ((1-singleton) << 4) + (release << 5)
            rank = x.bit_count() // 2
            rows.append((rank+singleton, x))
        net = Search(rows, 3, 6)
        net.run(3, net.rank)
        assert rows[0][1].bit_count() == rows[1][1].bit_count()
        assert any(x in (1, 2) for x in net.history)
        checked += 1
    return checked


def main():
    trials = cases = stress_cases = 0
    rng = Random(914)
    for n in range(1, 7):
        for m, b in product((1, 2, 5), range(min(n, 3)+1)):
            wires = list(range(n))
            size = trial(m, b, n, [(0, n, wires)], True)
            cases += size
            stress_cases += size
            cases += trial(m, b, n, [])
            trials += 2
            for _ in range(6):
                groups = []
                for j in range(rng.randint(1, 3)):
                    xs = rng.sample(wires, rng.randint(1, n))
                    groups.append((rng.randint(0, n), rng.randint(1, len(xs)), xs))
                cases += trial(m, b, n, groups)
                trials += 1
    print(trials, "layouts,", cases, "cases,", stress_cases, "dense suffix cases")
    print(collisions(), "pairs with different physical histories")


if __name__ == "__main__":
    main()
