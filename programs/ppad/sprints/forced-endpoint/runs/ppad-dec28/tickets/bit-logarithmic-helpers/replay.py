"""Run python3 -B from the repository root. All arithmetic here is exact."""
from collections import Counter
from functools import cache
from itertools import permutations, product
from math import factorial
from pathlib import Path
import subprocess
import sys

PIN = "ab31d097a0f201e4a3538f630ba4c8fdc12df86e"
SOURCE = Path("programs/guaranteed-existence/sprints/proofs-and-total-search/"
              "runs/total-dec25/tickets/ge-unary-sparse-cost")
for name in ("cost.py", "slice.py"):
    path = SOURCE / name
    assert path.read_bytes() == subprocess.check_output(["git", "show", f"{PIN}:{path}"])
sys.path.insert(0, str(SOURCE.resolve()))
from cost import gates, table
from slice import ports


def subsets(u):
    i = u
    while True:
        yield i
        if i == 0:
            break
        i = (i-1) & u


@cache
def coefficients(k):
    b = 1 << k
    d = factorial(b-1)
    m = b//2 - 1
    c = []
    for t in range(m+1):
        denom = 1 + 2*(m ^ t)
        assert d % denom == 0
        c.append(d//denom - sum(c[u] for u in subsets(t) if u != t))
    assert min(c) > 0 and sum(c) == d
    for i in range(m+1):
        assert (2*i+1)*sum(c[u] for u in subsets(m ^ i)) == d
    if b <= 8:
        # Token 0 is distinguished. The other b-2 tokens go in blocks 2,4,8,...
        recorded = Counter()
        for order in permutations(range(b-1)):
            mask = 0
            for j in order:
                if not j:
                    break
                mask |= 1 << ((j+1).bit_length()-2)
            recorded[mask] += 1
        assert [recorded[i] for i in range(m+1)] == c
    return c, d


class Circuit:
    """Evaluate each binary gate once, carrying its depth."""
    zero = (0, 0)
    one = (1, 0)

    def __init__(self):
        self.count = self.depth = 0

    def gate(self, a, b, table):
        self.count += 1
        depth = max(a[1], b[1])+1
        self.depth = max(self.depth, depth)
        return (table >> (2*a[0]+b[0])) & 1, depth

    def xor(self, a, b):
        return self.gate(a, b, 6)

    def mux(self, choose, a, b):
        return self.xor(b, self.gate(choose, self.xor(a, b), 8))

    def add(self, a, b, subtract=False):
        assert len(a) == len(b)
        carry = self.one if subtract else self.zero
        out = []
        for x, y in zip(a, b):
            if subtract:
                y = self.xor(y, self.one)
            u = self.xor(x, y)
            out.append(self.xor(u, carry))
            carry = self.gate(self.gate(x, y, 8), self.gate(u, carry, 8), 14)
        return out + [carry]

    def leaf(self, left, right):
        def weight(word):
            values = [[x] for x in word]
            while len(values) > 1:
                values = [self.add(x, y) for x, y in zip(values[::2], values[1::2])]
            return values[0]

        parity = left + right
        while len(parity) > 1:
            parity = [self.xor(x, y) for x, y in zip(parity[::2], parity[1::2])]
        a, b = weight(left), weight(right)
        pos, neg = self.add(a, b, True), self.add(b, a, True)
        sign = self.xor(pos[-1], self.one)
        bits = [self.mux(sign, y, x) for x, y in zip(pos[1:-2], neg[1:-2])]
        return parity[0], [sign] + bits

    def join(self, left, right):
        p, x = left
        q, y = right
        return self.xor(p, q), [self.mux(p, a, b) for a, b in zip(x, y)]


def number(register):
    return (1-2*register[0][0]) * (1+sum(x[0] << j for j, x in enumerate(register) if j))


def leaf_checks():
    tests = 0
    for k in range(1, 11):
        c, d = coefficients(k)
        b = 1 << k
        if k <= 4:
            circuit = Circuit()
            for x, y in product(range(b+1), repeat=2):
                p, z = circuit.leaf(*[[(int(i < count), 0) for i in range(b)]
                                      for count in (x, y)])
                assert p[0] == (x-y) % 2 and len(z) == k
                if p[0]:
                    assert number(z) == x-y
                    tests += 1
        for j in range(1, b, 2):
            for diff in (-j, j):
                # Both signs are printed, the same output is used in every term.
                value = sum(s*diff*w for s in (-1, 1) for mask, w in enumerate(c)
                            if s*diff > 0 and not (mask & (j//2)))
                assert value == d
    print("reciprocals through b=1024, odd leaf weight pairs", tests)


def inverse_labels(m, layer):
    # After a split move its low bit to the front. Undo splits after the centre.
    t = min(layer, 2*m-1-layer)
    out = []
    for p in range(1 << m):
        x = p & ((1 << (m-t))-1)
        for j in range(t-1, -1, -1):
            x = 2*x + ((p >> (m-1-j)) & 1)
        out.append(x)
    return out


@cache
def lookup(shape, half):
    # Verify the full lifted pattern for every valuation of this type.
    rows = dict(table(shape, half))
    for valuation in product((0, 1), repeat=2*shape.count(1)):
        it = iter(valuation)
        word = [next(it) ^ next(it) if i == 1 else -i for i in shape]
        diff = sum(word[:half])-sum(word[half:])
        assert rows.get(valuation, 0) == diff
    return rows, len(rows), 2*sum(map(abs, rows.values()))


def raw_pair(name):
    # Two fixed original bits at each nonconstant physical site.
    return ((name*331 >> 5) ^ (name >> 3)) & 1, ((name*91 >> 7) ^ name) & 1


def run(n, copies, k=None):
    K = (n-1).bit_length()
    if k is None:
        k = K.bit_length()-1
    b = 1 << k
    assert b <= K
    m = (8*n-1).bit_length()
    M = 1 << m
    S = copies*(2*m-1)*M//2
    L = copies*((m+k-1)//k + (m+k-2)//k)+1
    G = L*M//b
    c, d = coefficients(k)
    net = Circuit()
    inputs = [-1]*(2*n+1)+[0]*(M-2*n-1)
    targets = [j for j in range(1, 2*n+1) for _ in range(2)] + [0]*(M-4*n)
    labels = [inverse_labels(m, j) for j in range(2*m)]
    rows = ports(M)
    stream = gates(n, copies)
    mass = terms = switches = 0
    parent = []
    previous = None
    leaves = []
    traces = []
    total = 0

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def decode(x):
        if x <= 0:
            return -x, 0
        a, b0 = raw_pair(x)
        return net.xor((a, 0), (b0, 0))

    def price(left, right):
        nonlocal mass, terms
        plus, minus, scalar = next(stream)
        assert scalar == 1 and (plus, minus) == (left, right)
        names = left + right
        shape = tuple(min(x, 1) for x in names)
        tab, count, cost = lookup(shape, len(left))
        bits = tuple(t for x in names if x > 0 for t in raw_pair(x))
        terms += count*b
        mass += cost
        return tab.get(bits, 0)

    def slab(active):
        nonlocal inputs, previous, switches, total
        start = inputs
        directions = [min(j, 2*m-2-j) for j in active]
        lo = min([m-k]+directions) if active else 0
        mask = (b-1) << lo
        cells = {x: [] for x in range(M) if x & mask == 0}
        for j, direction in zip(active, directions):
            after = [0]*M
            for u, v, p, q in rows[j]:
                a, h = labels[j][u], labels[j][v]
                y, z = labels[j+1][p], labels[j+1][q]
                assert a ^ h == 1 << direction and {a,h} == {y,z}
                assert a & ~mask == h & ~mask
                # The generator assigns fresh names in physical position order.
                base = 2*n*n+1 + switches//(M//2)*M
                after[y], after[z] = base+p, base+q
                cells[a & ~mask].append(price((inputs[a], inputs[h]), (after[y], after[z])))
                switches += 1
            inputs = after
        if not active:
            for x in range(M):
                assert targets[x] == targets[x ^ 1]
                cells[x & ~mask].append(price((inputs[x],), (targets[x],)))
            inputs = targets
        current = [None]*M
        for key, changes in cells.items():
            i = len(parent)
            parent.append(i)
            indices = [key | (y << lo) for y in range(b)]
            for x in indices:
                current[x] = i
                if previous is not None:
                    parent[root(previous[x])] = root(i)
            left = [decode(start[x]) for x in indices]
            right = [decode(inputs[x]) for x in indices]
            leaf = net.leaf(left, right)
            delta = sum(changes)
            assert delta == sum(x[0] for x in left)-sum(x[0] for x in right)
            assert delta % 2 == leaf[0][0]
            if delta % 2:
                assert number(leaf[1]) == delta
            total += delta
            traces.append(changes)
            leaves.append(leaf)
        previous = current

    for _ in range(copies):
        for half in (range(m), range(m, 2*m-1)):
            for j in range(0, len(half), k):
                slab(half[j:j+k])
    slab([])
    assert next(stream)[2] == 2 and switches == S
    assert total == 2*n+1-2*sum(a ^ b0 for a, b0 in map(raw_pair, range(1, 2*n+1)))
    assert len(leaves) == G and len({root(i) for i in range(G)}) == 1
    # Build left-parity gates and the common register. Re-evaluate the fixed
    # path literals using just the affine bits, independently of the register.
    def build(lo, hi, path):
        if hi-lo == 1:
            paths[lo] = path
            return leaves[lo]
        mid = (lo+hi)//2
        idx = len(readings)
        readings.append(None)
        x = build(lo, mid, path+[(idx, 1)])
        y = build(mid, hi, path+[(idx, 0)])
        readings[idx] = x[0][0]
        return net.join(x, y)

    readings, paths = [], {}
    parity, out = build(0, G, [])
    assert len(readings) == G-1 and parity[0] == 1
    chosen = [i for i, path in paths.items() if all(readings[j] == v for j, v in path)]
    assert len(chosen) == 1
    trace = traces[chosen[0]]
    shared = number(out)
    assert shared == sum(trace)
    answer = sum(s*e*w for e in trace for s in (-1, 1) for u, w in enumerate(c)
                 if s*shared > 0 and not (u & (abs(shared)//2)))
    assert answer == d
    assert terms <= b*(256*S+16*M) and mass <= 1024*S+32*M
    assert net.count <= 64*b*G and net.depth <= 20*(k*k+G.bit_length())
    print(n, copies, K, b, S, G-1, terms, mass, net.count, net.depth, shared)


if __name__ == "__main__":
    leaf_checks()
    print("n copies K b S rank terms mass binary_gates depth signed_output")
    for size in ((3, 1), (9, 1), (17, 2), (129, 1), (9, 512)):
        run(*size)
    print("local tables", lookup.cache_info().currsize)
