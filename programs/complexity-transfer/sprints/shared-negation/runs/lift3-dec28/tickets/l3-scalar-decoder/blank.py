"""Four centers incident to one query row. Test mixed-wire readout on a local model."""

from itertools import product

# Each center presents its two bit permissions. Row 4 is the shared neighbor.
FULL = (1 << 16)-1


class Net:
    def __init__(self, modes):
        self.ops = []
        self.anc = []
        a = [[self.add("port", i, b) for b in range(2)] for i in range(4)]
        j = [self.add("port", 4, b) for b in range(16)]
        results = []
        for i, mode in enumerate(modes):
            y = [self.fold("or", [p for k, p in enumerate(j) if k >> i & 1 == b])
                 for b in range(2)]
            if mode == 0:
                results.append(self.fold("or", [self.add("and", a[i][b], y[b])
                                                for b in range(2)]))
                continue
            live = self.add("or", *a[i])
            available = self.add("or", *y)
            x = a[i]
            if mode == 2:
                # Queried literals masked on the genuine blanked run.
                mask = self.add("not", live, live)
                x = [self.add("or", p, mask) for p in x]
            if mode == 3:
                # The literal is already mixed before it joins the pure query bit.
                x = [self.add("and", p, available) for p in x]
            results.append(self.fold("and", [live, available,
                self.add("or", x[0], y[1]), self.add("or", x[1], y[0])]))
        self.out = self.fold("and", results)

    def add(self, op, x, y):
        self.ops.append((op, x, y))
        self.anc.append({x} if op == "port" else self.anc[x] | self.anc[y])
        return len(self.ops)-1

    def fold(self, op, items):
        z = items[0]
        for x in items[1:]:
            z = self.add(op, z, x)
        return z

    def run(self, rows, frozen=True):
        values = []
        for op, x, y in self.ops:
            if op == "port":
                v = rows[x] >> y & 1
            elif op == "not":
                v = 0 if frozen else 1-values[x]
            elif op == "or":
                v = values[x] | values[y]
            else:
                v = values[x] & values[y]
            values.append(v)
        return values

    def lists(self, i, b):
        rows = [3]*4+[sum(1 << k for k in range(16) if k >> i & 1 != b)]
        rows[i] = 1 << b
        vals = self.run(rows)
        assert not vals[self.out]
        first, second = set(), set()
        for g, (op, x, y) in enumerate(self.ops):
            if len(self.anc[g]) < 2:
                continue
            pure = [u for u in (x, y) if self.anc[u] == {4}]
            if op == "and" and any(not vals[u] for u in pure):
                first.add(g)
            if op == "or" and pure and not vals[g]:
                second.add(g)
        return first, second


def checks():
    n = errors = 0
    for modes in product(range(4), repeat=4):
        net = Net(modes)
        banks = {(i, b): net.lists(i, b) for i in range(4) for b in range(2)}
        assert sum(len(a)+len(b) for a, b in banks.values()) <= 16*len(net.ops)
        for k in range(16):
            match = [1 << (k >> i & 1) for i in range(4)]+[1 << k]
            p = net.run(match, frozen=False)
            assert p[net.out] and p == net.run(match)
            empty = [0]*4+[1 << k]
            frozen, actual = net.run(empty), net.run(empty, frozen=False)
            assert not actual[net.out]
            for (i, b), (left, right) in banks.items():
                def read(trace):
                    return any(p[g] for g in left) or any(trace[g] for g in right)
                desired = k >> i & 1 == b
                assert read(frozen) == desired
                if read(actual) != desired:
                    assert modes[i] == 2
                    errors += 1
                n += 1
    assert errors
    print('shared-neighbor indicators and genuine-blank errors', n, errors)


if __name__ == '__main__':
    checks()
