"""Check the two cuts in replay.md for arbitrary replacement bits up to the cut."""
from itertools import product
from functools import cache


class Net:
    """Nonnegative indices are physical gates. Negative ones are inputs."""

    def __init__(self):
        self.gates = []

    def add(self, op, *args):
        assert all(i < len(self.gates) for i in args)
        self.gates.append((op, args))
        return len(self.gates)-1

    def xor(self, a, b):
        return self.add("and", self.add("or", a, b),
                        self.add("not", self.add("and", a, b)))

    def any_of(self, indices):
        v = indices[0]
        for j in indices[1:]:
            v = self.add("or", v, j)
        return v

    def trace(self, inputs, fixed):
        v = {-1-i: x for i, x in enumerate(inputs)}
        for i, (op, args) in enumerate(self.gates):
            v[i] = fixed[i] if i in fixed else boolean(op, [v[j] for j in args])
        return v

    def predecessors(self):
        cones = []
        for _, args in self.gates:
            cones.append(frozenset().union(*(cones[a] | {a} for a in args if a >= 0)))
        return cones

    def monitor(self, output):
        n = len(self.gates)
        assert n > 0 and output < n
        r = self.any_of(list(range(n)))
        z = self.add("and", r, self.add("not", r))
        copy = {-1-i: -1-i for i in range(3)}
        differences = []
        for i in range(n):
            op, args = self.gates[i]
            args = [copy[j] for j in args]
            args[0] = self.add("or", args[0], z)
            copy[i] = self.add(op, *args)
            differences.append(self.xor(i, copy[i]))
        alarm = self.any_of(differences)
        root = self.xor(copy[output], alarm)
        assert len(self.gates) == 9*n + 4 and root == len(self.gates)-1
        cones = self.predecessors()
        assert cones[root] == set(range(root))
        assert cones[z] >= set(range(n))
        assert all(z in cones[j] for j in range(z+1, root+1))
        return z, root


def boolean(op, args):
    if op == "not":
        return 1 - args[0]
    if op == "and":
        return min(args)
    assert op == "or"
    return max(args)


def check(net, out):
    n = len(net.gates)
    z, root = net.monitor(out)
    cones = net.predecessors()
    originals = frozenset(range(n))

    # Count all order prefixes that stop with the last original gate.
    # Histories with the same frozen set give the same hybrid values.
    cuts = set()

    @cache
    def prefixes(done):
        if originals <= done:
            assert z not in done
            cuts.add(done)
            return 1
        return sum(prefixes(done | {j}) for j in range(root+1)
                   if j not in done and cones[j] <= done)

    count = prefixes(frozenset())
    traces = 0
    for inputs in product((0, 1), repeat=3):
        start = net.trace(inputs, {})
        assert start[root] == start[out]
        for cut in cuts:
            for row in product((0, 1), repeat=len(cut)):
                v = net.trace(inputs, dict(zip(sorted(cut), row)))
                violated = any(v[j] != boolean(op, [v[a] for a in args])
                               for j, (op, args) in enumerate(net.gates[:n]))
                assert violated == any(v[j] != start[j] for j in originals)
                assert v[root] == (start[out] ^ violated)
                traces += 1
    print(f"gates={n} output={out} order-prefixes={count} cuts={len(cuts)} traces={traces}")


if __name__ == "__main__":
    single = Net()
    check(single, single.add("or", -1, -1))

    for output in (4, -2, 0):
        diamond = Net()
        g = diamond.add("and", -1, -2)
        left = diamond.add("and", g, -3)
        right = diamond.add("and", diamond.add("not", g), -3)
        diamond.add("or", left, right)
        check(diamond, output)
