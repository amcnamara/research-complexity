"""Fixed-slot label compiler on the three clock subfamilies in tight.md."""
from itertools import product
from pathlib import Path
import sys

base = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(base / "bit-fixed-depth"))
from wider import Wider, bits, tiles


def parity(net, xs, radix, odd=1, use_and=True):
    """Both polarities of a subblock share their children. The top
    connector is omitted at nonroots, so every use pays for its port list."""
    memo = {}

    def clauses(items, target, top_and):
        key = (items, target, top_and)
        if key in memo:
            return memo[key]
        if len(items) == 1:
            return (items[0] if target else net.neg(items[0]),)
        group = (len(items)+radix-1)//radix
        parts = [items[i:i+group] for i in range(0, len(items), group)]
        inner = net.any if top_and else net.all
        gates = []
        for pattern in product((0, 1), repeat=len(parts)):
            if (sum(pattern) % 2 == target) == top_and:
                continue
            ports = [v for sub, bit in zip(parts, pattern)
                     for v in clauses(sub, bit ^ top_and, not top_and)]
            gates.append(inner(*ports))
        memo[key] = tuple(gates)
        return memo[key]

    if len(xs) == 1:
        return xs[0] if odd else net.neg(xs[0])
    outer = net.all if use_and else net.any
    return outer(*clauses(tuple(xs), odd, use_and))


class Scheme:
    """The public clock schedule. Every gate is XOR or a copy. Slots
    0,...,N-1 refer to D, subsequent slots to earlier tape entries."""
    def __init__(self, m, k, t, exponent=None):
        self.m, self.k, self.t = m, k, t
        b = 1 << k
        w = (m-1).bit_length()
        row = 2*w+4
        self.n = 2*m*row
        self.radix = max(2, w.bit_length()-1)
        if exponent is None:
            exponent = 1
            while self.radix**exponent < 2*k+1:
                exponent += 1
        self.exponent = exponent
        self.block = self.radix**exponent-1
        H = 1+(t-1).bit_length()
        free = iter(i for i in range(1, m) if i < b or i >= 3*b)
        self.clock = [next(free) for _ in range(H+3)]
        flag, _ = next(free), next(free)
        self.cut = row*flag + 2*w+1
        self.mask = row*m + 2*w+3
        self.bank = {i: (i % b).bit_count() % 2 for i in range(b, 3*b)}
        self.tape, self.placed = [], {}

        def append(args):
            assert all(0 <= j < self.n+len(self.tape) for j in args)
            self.tape.append(args)
            return self.n+len(self.tape)-1

        pins = []
        for _ in range(t):
            i = next(free) if H > 1 else 0
            names = [row*i+u+j for u in (0, w) for j in range(k)]
            prev = []
            for start in range(0, 2*k, self.block):
                prev = [append(prev+names[start:start+self.block])]
            self.placed[i] = prev[0]
            pins.extend(prev)
        for level in range(2, H+1):
            level_values = []
            for j in range(0, len(pins), 2):
                i = next(free) if level < H else 0
                self.placed[i] = append(pins[j:j+2])
                level_values.append(self.placed[i])
            pins = level_values
        assert pins == [self.placed[0]]
        self.q = len(self.tape)
        self.width = m + 2*self.q + 2

    def moves(self, net, addr, data):
        q, m = self.q, self.m
        x, result, timer, (a, b) = (addr[:m], addr[m:m+q], addr[m+q:-2], addr[-2:])
        assert len(timer) == q and len(data) == self.n
        cut, mask = data[self.cut], data[self.mask]
        AND, OR, no = net.all, net.any, net.neg
        table = data + result
        expected = [parity(net, [table[j] for j in args], self.radix) for args in self.tape]
        ok = [OR(no(t), prev) for t, prev in zip(timer[1:], timer)]
        ok.extend(net.same(r, AND(t, e)) for r, t, e in zip(result, timer, expected))
        ready = timer[-1]
        empty = no(OR(*x))
        sink = [0]*m
        for i in self.clock:
            sink[i] = 1
        for i, v in self.bank.items():
            sink[i] = v
        for i, src in self.placed.items():
            sink[i] = table[src]
        first, detached = list(sink), list(sink)
        first[self.clock[-2]] = first[self.clock[-1]] = no(cut)
        detached[self.clock[-1]] = 0
        detached[0] = AND(sink[0], mask)
        valid = AND(*ok)
        chain = AND(valid, no(a), no(b), empty)
        end = AND(valid, ready, no(a), b, net.eq(x, first))
        src = AND(valid, ready, a, no(b), cut, net.eq(x, detached))
        dst = AND(valid, ready, a, b, cut, net.eq(x, sink))
        step = AND(chain, no(ready))
        last = AND(chain, ready)
        back = AND(chain, timer[0])
        longer = [1]+timer[:-1]
        shorter = timer[1:]+[0]
        grow = [0]*m+[AND(t, e) for t, e in zip(longer, expected)]+longer+[0, 0]
        trim = [0]*m+[AND(t, r) for t, r in zip(shorter, result)]+shorter+[0, 0]

        def complete(word, tag):
            return word+result+[1]*q+tag

        def select(cases):
            flag = OR(*(f for f, _ in cases))
            chosen = [OR(AND(no(flag), cur), *(AND(f, y[i]) for f, y in cases))
                      for i, cur in enumerate(addr)]
            return flag, chosen

        return (select([(step, grow), (last, complete(first, [0, 1])),
                        (src, complete(sink, [1, 1]))]),
                select([(back, trim), (end, complete([0]*m, [0, 0])),
                        (dst, complete(detached, [1, 0]))]))


class Compressed(Wider):
    """Use the parent arithmetic and port convention with the shorter tape."""
    def __init__(self, plan):
        self.plan = plan
        self.m, self.n, self.local = plan.width, plan.n, 2
        self.q = q = self.m+7
        self.start = 2+2*q+self.n
        self.gates, self.negations = [], {}
        x, y = list(range(2, 2+q)), list(range(2+q, 2+2*q))
        AND, OR, no = self.all, self.any, self.neg
        data = [no(no(k)) for k in range(self.start-self.n, self.start)]
        offset = 24 << self.m
        u, v = self.subtract(x, offset), self.subtract(y, 1)
        inside = no(OR(*u[-3:], *v[-3:]))
        on_base = self.match(y, 0)
        right = self.lt(bits(offset+7, q), x)
        i, j = u[4:-3], v[4:-3]
        (out, s), _ = plan.moves(self, j[::-1], data)
        _, (inc, p) = plan.moves(self, i[::-1], data)
        lt, gt = self.lt(i, j), self.lt(j, i)
        low, high = self.lt(i, s[::-1]), self.lt(s[::-1], i)
        below, above = self.lt(j, p[::-1]), self.lt(p[::-1], j)
        inlet = self.match(i+j, 0)
        sides = [(OR(inlet, AND(inc, above, no(lt))), AND(inc, lt, no(above))),
                 (AND(out, no(low), lt), AND(out, no(lt), low)),
                 (AND(inc, no(gt), below), AND(inc, no(below), gt)),
                 (AND(out, gt, no(high)), AND(out, high, no(gt)))]
        offsets = {(i, j): self.match(u[:4]+v[:4], i+16*j)
                   for i, j in product(range(16), repeat=2)}
        active = {1: [], 2: []}
        for pattern in product((-1, 0, 1), repeat=4):
            if sum(pattern) and sum(map(abs, pattern)) != 1:
                continue
            hit = AND(*(gate if w == code else no(gate)
                        for w, pair in zip(pattern, sides) for code, gate in zip((1, -1), pair)))
            tile = tiles.tile(pattern)
            for color in active:
                active[color].append(AND(hit, OR(*(sel for pt, sel in offsets.items()
                                                   if tile[pt] == color))))
        self.outputs = [OR(AND(on_base, test), AND(inside, OR(*active[color])))
                        for color, test in ((1, no(right)), (2, right))]
