"""Compile small instances to charged gates and evaluate their entire Boolean cubes."""

from itertools import combinations
from functools import lru_cache


def bit(x, i):
    return (x >> i) & 1


def subsets(word, b):
    return [i for i in range(b) if bit(word, i)]


@lru_cache(None)
def increasing(n):
    if n == 0:
        return (0, 1)
    small = increasing(n - 1)
    return tuple(lo | (hi << (1 << (n - 1)))
                 for lo in small for hi in small if lo & ~hi == 0)


def layout(b, a, t):
    """Greedy color classes in reverse support order."""
    cells = []
    for r in range(a, t):
        colors = []
        for s in reversed(range(1 << b)):
            if s.bit_count() != r:
                continue
            for c in colors:
                if all((s | z).bit_count() >= t for z in c):
                    c.append(s)
                    break
            else:
                colors.append([s])
        cells.extend((r, c) for c in colors)
    labels = [p for _, c in cells for p in combinations(c, 2)]
    labels += [(s, s) for s in range(1 << b) if s.bit_count() == t]
    return cells, labels


class DAG:
    """Wire numbers begin with all inputs, then constants 0 and 1."""

    def __init__(self, n):
        self.n = n
        self.gates = []

    def gate(self, op, x, y=None):
        self.gates.append((op, x, y))
        return self.n + 1 + len(self.gates)

    def fold(self, op, inputs):
        it = iter(inputs)
        wire = next(it, self.n + (op == '&'))
        for w in it:
            wire = self.gate(op, wire, w)
        return wire

    def meet(self, inputs):
        return self.fold('&', inputs)

    def join(self, inputs):
        return self.fold('|', inputs)

    def threshold(self, inputs, k):
        return self.join(self.meet(t) for t in combinations(inputs, k))

    def function(self, inputs, table):
        return self.join(self.meet(inputs[i] for i in subsets(s, len(inputs)))
                         for s in range(1 << len(inputs)) if bit(table, s))

    def verify_guard(self, paired):
        [(root, _)] = [(x, y) for op, x, y in self.gates if op == '!']

        def walk(w):
            assert w >= self.n + 2
            op, x, y = self.gates[w - self.n - 2]
            if op == '|':
                return walk(x) + walk(y)
            assert op == '&' and max(x, y) < self.n
            return [x, y]

        used = walk(root)
        assert sorted(used) == sorted(paired)
        return len(used)

    def run(self, output):
        rows = 1 << self.n
        mask = (1 << rows) - 1
        words = [(mask // ((1 << (1 << i)) + 1)) << (1 << i)
                 for i in range(self.n)]
        words.extend([0, mask])
        for op, x, y in self.gates:
            if op == '&':
                v = words[x] & words[y]
            elif op == '|':
                v = words[x] | words[y]
            else:
                assert op == '!'
                v = mask ^ words[x]
            words.append(v)
        out = words[output]
        losses, essential = [], []
        for i, m in enumerate(words[:self.n]):
            moved = (out & ~m) << (1 << i)
            if moved & ~out:
                losses.append(i)
            if (out & m) & ~moved:
                essential.append(i)
        return out, losses, essential


def compile_split(b, a, t, table, style="base", fault=None):
    cells, labels = layout(b, a, t)
    n = b + 1
    old = n + 2 * len(labels)
    pairs = [(j, j + 1) for j in range(n, old, 2)]
    count = old
    if style != "base":
        # One fresh padding bit is enough for the sensitivity test.
        pad, u, v = old, old + 1, old + 2
        naked = list(range(n)) + [pad]
        if style == "parent":
            naked += [u, v]
        else:
            pairs.append((u, v))
        count = old + 3 + len(naked)
        partners = list(range(old + 3, count))
        pairs.extend(zip(naked, partners))
    net = DAG(count)
    meet, join = net.meet, net.join
    on = [meet(p) for p in pairs]
    off = net.gate('!', join(on))
    used = net.verify_guard(range(n, old) if style == "base" else range(count))
    assert len(net.gates) == used  # products, OR tree and one NOT
    raised = []
    for i in range(b):
        hits = [on[j] for j, (s, w) in enumerate(labels) if bit(s | w, i)]
        raised.append(i if fault == "raw" else join([i] + hits))
    upper = meet([net.threshold(raised, t), net.function(raised + [b], table)])
    low = []
    for r, members in cells:
        tags = {}
        for s in members:
            wires = [pairs[j][q] for j, edge in enumerate(labels)
                     for q in range(2) if edge[q] == s]
            if fault == "drop" and wires and wires[0] == n:
                wires = wires[1:]
            tags[s] = meet(subsets(s, b) + wires)
        x = [join(w for s, w in tags.items() if bit(s, i)) for i in range(b)]
        at = meet([net.threshold(x, r), net.function(x + [b], table)])
        child = join([net.threshold(x, r + 1), at])
        low.append(meet([join(tags.values()), child]))
    core = join([upper, meet([off, join(low)])])
    if style == "parent":
        mode = meet([v, join(range(old + 1))])
        answer = join([join(partners), meet([u, core]), mode])
    elif style == "single":
        mode = meet([u, join(list(range(old + 1)) + [v])])
        answer = join([join(partners), mode, core])
    else:
        answer = core
    return net, answer, labels

def inputs(b):
    full = (1 << b) - 1
    if b <= 3:
        return increasing(b + 1)
    return [sum(1 << w for w in range(1 << (b + 1)) if f(w & full, w >> b))
            for f in (lambda x, y: bool(y), lambda x, y: bool(x & 1) and bool(y),
                      lambda x, y: x.bit_count() + y >= 4, lambda x, y: False)]


def verify():
    sizes = {s: [0, 0, 0] for s in ("base", "parent", "single")}
    for b in range(1, 5):
        n = b + 1
        for a, t in combinations(range(b + 1), 2):
            if b == 4 and (a, t) != (3, 4):
                continue
            allowed = sum(1 << w for w in range(1 << n)
                          if (w % (1 << b)).bit_count() >= a)
            for original in inputs(b):
                table = original & allowed
                base, ans, labels = compile_split(b, a, t, table)
                out, losses, _ = base.run(ans)
                assert not losses
                for x in range(1 << n):
                    encoded = x
                    for j, (s, w) in enumerate(labels):
                        encoded |= int(x & s == s) << (n + 2*j)
                        encoded |= int(x & w == w) << (n + 2*j + 1)
                    assert bit(out, encoded) == bit(table, x)
                record(sizes["base"], base)
                if b > 2 or table == 0 or bit(table, 0):
                    continue
                for style in ["parent", "single"]:
                    pad, wire, _ = compile_split(b, a, t, table, style)
                    value, losses, essential = pad.run(wire)
                    assert not losses and len(essential) == pad.n
                    shift = (1 << (base.n + 1)) if style == "parent" else 0
                    mask = (1 << (1 << base.n)) - 1
                    assert (value >> shift) & mask == out
                    record(sizes[style], pad)
    for kind, counts in sizes.items():
        print(kind, "networks, total assignments, max inputs", *counts)


def record(row, net):
    row[0] += 1
    row[1] += 1 << net.n
    row[2] = max(row[2], net.n)


def adverse():
    # Force both ports of the diagonal pair with the raw block empty.
    # Without raising, the upper branch fails on this new collision.
    raw, ans, _ = compile_split(1, 0, 1, 0b1100, fault="raw")
    out, losses, _ = raw.run(ans)
    assert bit(out, 0b0110) and not bit(out, 0b1110) and 3 in losses
    # The singleton cell has two members. Omit one incident port check,
    # allowing both to be tagged just before the first collision.
    drop, ans, labels = compile_split(2, 1, 2, 0, fault="drop")
    assert labels == [(2, 1), (3, 3)]
    out, losses, _ = drop.run(ans)
    assert bit(out, 0b0010011) and not bit(out, 0b0011011) and 3 in losses
    print("detected both deliberate monotonicity failures")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    adverse()
    verify()
