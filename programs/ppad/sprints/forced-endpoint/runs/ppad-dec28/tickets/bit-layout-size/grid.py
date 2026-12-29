"""Replace the lookup, carry and comparison subcircuits of the pinned generator."""
from pathlib import Path
import sys
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'bit-shallow-labels'))
from layout import Layout, bits, description
from routers import packed, sorted_reads


def exclusive(op, vec, radix):
    """All exclusive prefixes of an associative gate with an empty identity."""
    if len(vec) <= radix:
        return [op(*vec[:i]) for i in range(len(vec))]
    blocks = [vec[i:i+radix] for i in range(0, len(vec), radix)]
    prior = exclusive(op, [op(*b) for b in blocks], radix)
    return [op(t, *block[:i]) for t, block in zip(prior, blocks)
            for i in range(len(block))]


class Grid(Layout):
    def __init__(self, m, digit=1, policy=None):
        self.digit, self.policy = digit, policy
        self.radix = 1 << digit
        self.names, self.banks = [], {}
        super().__init__(m, 2)

    def add(self, op, args):
        # Keep even a port list with repetitions encodable in one ID field.
        # Extra constant gates charge at most one per listed input.
        while len(args) > self.start + len(self.gates):
            self.gates.append(('or', (0,)))
        return super().add(op, args)

    def subtract(self, x, c):
        signs = bits(c, len(x))
        equal = self.literals(x, c)
        terms = [[] for _ in x]
        for j, flag in enumerate(signs):
            if flag:
                same = exclusive(self.all, equal[j+1:], self.radix)
                for k, e in enumerate(same, j+1):
                    terms[k].append(self.all(self.neg(x[j]), e))
        result = []
        for a, negated, choices in zip(x, signs, terms):
            t = self.same(a, self.any(*choices))
            result.append(t if negated else self.neg(t))
        return result

    def lt(self, x, y):
        eq = [self.same(a, b) for a, b in zip(x, y)]
        high = exclusive(self.all, eq[::-1], self.radix)[::-1]
        return self.any(*(self.all(self.neg(a), b, test)
                          for a, b, test in zip(x, y, high)))

    def decode(self, name):
        self.names.append(name)
        return len(self.names)-1

    def select(self, slot, z):
        bank, index = divmod(slot, self.m)
        key = bank, tuple(z)
        if key not in self.banks:
            names = self.names[bank*self.m:(bank+1)*self.m]
            w = len(names[0])
            width = ((w+self.digit-1)//self.digit)*self.digit
            length = 1 << width
            table = z + [0]*(length-self.m)
            calls = [[1]+q+[0]*(width-w) for q in names]
            calls.extend([[0]*(width+1)]*(length-self.m))
            if self.policy is None:
                result = sorted_reads(self, table, calls)
            else:
                result = packed(self, table, calls, self.digit, self.policy)
            self.banks[key] = result
        return self.banks[key][index]

    def costs(self):
        # The previous layout's 32-level assertion is specific to its own
        # implementation. The new depth depends on the selected read router.
        hits = Counter(self.outputs)
        coord = [-1, -1] + [0]*(2*self.q) + [-1]*self.n
        params = [-1]*(self.start-self.n) + [0]*self.n
        depth = [0]*self.start
        wires = 0
        for kind, src in self.gates:
            assert src and max(src) < len(depth)
            assert kind != 'not' or len(src) == 1
            hits.update(src)
            depth.append(1+max(depth[k] for k in src))
            for trace in (coord, params):
                at = max(trace[i] for i in src)
                trace.append(at+1 if at >= 0 else -1)
            wires += len(src)
        assert all(hits[i] == 1 for i in range(self.start-self.n, self.start))
        width = len(depth).bit_length()
        gates = len(self.gates)
        header = sum(2*(x+1).bit_length()-1 for x in
                     (self.m, self.local, self.n, gates, width))
        size = header + self.n + 2*width + (2+width)*gates + width*wires
        return dict(gates=gates, wires=wires, bits=size, fanout=max(hits.values()),
                    depth=max(depth[i] for i in self.outputs),
                    coord=max(coord[i] for i in self.outputs),
                    data=max(params[i] for i in self.outputs))
