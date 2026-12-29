"""Replay the charged parity construction on the pinned switched chain.

Run from the checkout root. The objects checked are pointwise identities and
their costs. All Boolean values of each local support are tested, even wrong
helper settings. The circuit is fixed before the local truth-table checks.
"""
import subprocess
import sys
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path

PIN = 'ab31d097a0f201e4a3538f630ba4c8fdc12df86e'
OLD = Path('programs/guaranteed-existence/sprints/proofs-and-total-search/'
           'runs/total-dec25/tickets/ge-unary-sparse-cost')
for file in ('cost.py', 'slice.py'):
    assert (OLD / file).read_bytes() == subprocess.check_output(
        ['git', 'show', f'{PIN}:{OLD / file}'])
sys.path.insert(0, str(OLD.resolve()))
from cost import gates, patterns
from slice import ports

# In XOR words zero is absent and -1 means constant one. Positive names
# stand for independent Boolean coordinates of the augmented cube.
def word(*names):
    w = set()
    for a in names:
        if a:
            w.symmetric_difference_update([a])
    return frozenset(w)


def lifted(port):
    return (2*port-1, 2*port) if port > 0 else (port,)


def encode(w, domain):
    # Extra high bit is the constant one when evaluating a word.
    return sum(1 << i for i, x in enumerate(domain + [-1]) if x in w)


def value(mask, x):
    return (mask & x).bit_count() % 2


@cache
def gate_table(k, before, after, lhs, rhs):
    mass = 0
    for x in range(1 << k, 2 << k):
        diff = value(before, x) - value(after, x)
        assert bool(diff) == (value(lhs, x) != value(rhs, x))
        mass += abs(diff)
    assert mass == 1 << (k-1)
    return mass


class Ledger:
    def __init__(self, last_input):
        self.raw = last_input
        self.args = {}
        self.depth = {-1: 0, 0: 0}
        self.fanout = Counter()
        self.uses = Counter()
        self.moves = self.width = self.mass = self.original = 0
        self.state = word(-1)

    def xor(self, a, b):
        y = self.raw + len(self.args) + 1
        assert max(a, b) < y
        self.args[y] = word(a, b)
        self.depth[y] = 1 + max(self.depth.get(a, 0), self.depth.get(b, 0))
        self.fanout.update(x for x in (a, b) if x > 0)
        return y

    def pack(self, w):
        assert len(w) <= 5
        if not w:
            return 0, []
        head, *tail = sorted(w)
        path = []
        for b in tail:
            head = self.xor(head, b)
            path.append(head)
        return head, path

    def record(self, domain, mass, after):
        self.width = max(self.width, len(domain))
        self.moves += 1
        self.mass += mass
        self.uses.update(dict.fromkeys(domain, mass))
        self.state = after

    def toggle(self, y):
        # A single defining equation is the difference modulo two.
        lhs, rhs = word(y), self.args[y]
        after = self.state ^ lhs ^ rhs
        domain = sorted((self.state | lhs | rhs) - {-1})
        assert len(domain) <= 11
        codes = [encode(w, domain) for w in (self.state, after, lhs, rhs)]
        self.record(domain, gate_table(len(domain), *codes), after)

    def source(self, h, group):
        # One switch, or two consecutive comparisons with equal targets.
        assert self.state == word(h)
        assert h <= 0 or h > self.raw
        tables = []
        delta = word()
        names = set()
        for left, right in group:
            labels, entries = patterns(left, right)
            tables.append((labels, dict(entries)))
            names.update(labels)
            for port in left + right:
                delta ^= word(*lifted(port))
        after = self.state ^ delta
        domain = sorted(names | (self.state - {-1}))
        assert len(domain) <= 9 and len(set(domain) - names) <= 1
        before, end = encode(self.state, domain), encode(after, domain)
        mass = 0
        for mask in range(1 << len(domain), 2 << len(domain)):
            diff = value(before, mask) - value(end, mask)
            if diff:
                val = {a: mask >> i & 1 for i, a in enumerate(domain)}
                assert any(tuple(val[a] for a in labels) in table
                           for labels, table in tables)
                mass += abs(diff)
        self.original += mass
        self.record(domain, mass, after)


def prefix(ledger, a):
    """For each boundary i give the gates taking P_i XOR a_i to P_(i+1)."""
    if len(a) == 1:
        return [0, a[0]], [[]]
    pair = [ledger.xor(u, v) for u, v in zip(a[::2], a[1::2], strict=True)]
    parent, advance = prefix(ledger, pair)
    p, moves = [0], []
    for j, b in enumerate(pair):
        odd = ledger.xor(parent[j], a[2*j])
        p.extend([odd, parent[j+1]])
        moves.extend([[odd], [odd, b] + advance[j]])
    assert sum(map(len, moves)) < 3*len(a)
    return p, moves


class Row:
    def __init__(self, ledger, ports):
        self.ports = ports
        if all(x <= 0 for x in ports):
            self.p, self.moves, self.decode = [0], [[] for _ in ports], {}
            for x in ports:
                self.p.append(-((-self.p[-1]) ^ (-x)))
        else:
            assert min(ports) > 0
            self.decode = [ledger.xor(*lifted(x)) for x in ports]
            self.p, self.moves = prefix(ledger, self.decode)


def replay(n, copies):
    m = (8*n-1).bit_length()
    M = 1 << m
    rows = ports(M) * copies
    R, S = len(rows), (len(rows)+1)*M//2
    stream = gates(n, copies)
    ledger = Ledger(2*(2*n*n + R*M))
    prev = Row(ledger, [-1]*(2*n+1) + [0]*(M-2*n-1))
    head, path = -1, []
    for r in range(R+1):
        # Match actual generator order. The last round pairs comparisons.
        target = [j for j in range(1, 2*n+1) for _ in range(2)] + [0]*(M-4*n)
        start = 2*n*n + r*M + 1
        nxt = Row(ledger, list(range(start, start+M))) if r < R else None
        cells = rows[r] if nxt else [(i, i+1, i, i+1) for i in range(0, M, 2)]
        current = word(prev.p[-1])
        assert head == prev.p[-1] and not path
        for a, b, c, d in cells:
            left = prev.ports[a], prev.ports[b]
            touched = [(prev, a), (prev, b)]
            if nxt:
                group = [(left, (nxt.ports[c], nxt.ports[d]))]
                touched.extend([(nxt, c), (nxt, d)])
            else:
                assert target[c] == target[d]
                group = [((left[0],), (target[c],)), ((left[1],), (target[d],))]
            for x, y in group:
                assert next(stream) == (x, y, 1)
            ledger.source(head, group)
            for row, i in touched:
                if row.decode:
                    ledger.toggle(row.decode[i])
            for y in reversed(path):
                ledger.toggle(y)
            for row, i in touched:
                for y in row.moves[i]:
                    ledger.toggle(y)
                current ^= word(row.p[i], row.p[i+1])
            assert ledger.state == current
            head, path = ledger.pack(current)
            for y in path:
                ledger.toggle(y)
            assert ledger.state == word(head)
        prev = nxt
    assert ledger.state == word() and next(stream)[-1] == 2
    assert len(ledger.args) <= 3*R*M+4*S
    assert max(ledger.depth.values()) <= 2*m+5
    assert ledger.moves <= 25*S and ledger.mass <= 2048*ledger.moves
    assert ledger.original <= 512*S
    assert 64*max(copies-2, 0)*(2*m-1)*M//2 <= ledger.original
    print('n copies steps gates depth fanout moves width source-mass mass max-uses',
          n, copies, S, len(ledger.args), max(ledger.depth.values()),
          max(ledger.fanout.values()), ledger.moves, ledger.width,
          ledger.original, ledger.mass, max(ledger.uses.values()))


def flags():
    # (3) on consistent inputs and its failure on inconsistent settings.
    for length in range(1, 9):
        for actual in product(range(2), repeat=length):
            prefix_value = answer = 0
            for v in actual:
                answer += v*(1-prefix_value)
                prefix_value |= v
            assert answer == int(any(actual))
            assert sum(v*(1-0) for v in actual) == sum(actual)
    print('flags on (1, 1), consistent 1, zero-restricted 2')


if __name__ == '__main__':
    flags()
    for pair in ((1, 1), (2, 3), (3, 1), (1, 512)):
        replay(*pair)
    print('distinct local gate tests', gate_table.cache_info().currsize)
