"""Check the batched identity on pinned port lists. Run with python3 -B."""
import subprocess
import sys
from functools import cache
from itertools import product
from pathlib import Path

PRIOR = Path(__file__).resolve().parents[1] / "bit-extensions"
PIN = "e7a6e1022d2f5b177171755b88a02fbf47236524"
check = (PRIOR / "check.py").relative_to(Path.cwd())
assert check.read_bytes() == subprocess.check_output(["git", "show", f"{PIN}:{check}"])
sys.path.insert(0, str(PRIOR))
# check also compares the two generator files against the published bytes.
from check import Ledger, Row, encode, gate_table, gates, lifted, patterns, ports, word


def rank(rows):
    pivots = {}
    for row in rows:
        v = row - {-1}
        while v:
            i = max(v)
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return len(pivots)


@cache
def source_table(shape):
    """Check all local rows, allowing either value before this step."""
    tables = []
    delta = word()
    local = set()
    for left, right in shape:
        labels, table = patterns(left, right)
        tables.append((labels, dict(table)))
        local.update(labels)
        for p in left + right:
            delta ^= word(*lifted(p))
    assert delta - {-1}
    for bits in product((0, 1), repeat=len(local)):
        value = dict(zip(sorted(local), bits))
        value[-1] = 1
        odd = sum(value[x] for x in delta) % 2
        for old in (0, 1):
            difference = old - (old ^ odd)
            assert difference == (2*old-1)*odd
            if difference:
                assert any(tuple(value[x] for x in labels) in table
                           for labels, table in tables)


class Proof(Ledger):
    def __init__(self, last_input):
        super().__init__(last_input)
        self.forms = {}
        self.readings = []
        self.expected = word(-1)

    def xor(self, a, b):
        y = super().xor(a, b)
        assert a != b
        self.forms[y] = self.forms.get(a, word(a)) ^ self.forms.get(b, word(b))
        return y

    def pack(self, state):
        row, path = sorted(state), []
        while len(row) > 1:
            parents = [self.xor(a, b) for a, b in zip(row[::2], row[1::2])]
            path.extend(parents)
            row = parents + (row[-1:] if len(row) % 2 else [])
        return (row[0] if row else 0), path

    def toggle(self, y):
        lhs, rhs = word(y), self.args[y]
        after = self.state ^ lhs ^ rhs
        local = (lhs | rhs) - {-1}
        # The other coordinates enter both expressions through one parity.
        outside = self.state - local - {-1}
        extra = word(self.raw + len(self.args) + 1) if outside else word()
        small = sorted(local | extra)
        codes = [encode((w - outside) ^ (extra if w & outside else word()), small)
                 for w in (self.state, after, lhs, rhs)]
        mass = gate_table(len(small), *codes) << max(0, len(outside)-1)
        self.record(local | outside, mass, after)

    def source(self, batch_head, partial, group, b):
        assert self.state == word(batch_head) ^ partial
        assert len(partial - {-1}) <= 4*b
        aliases = {-1: -1, 0: 0}
        delta = word()
        local = set()

        def rename(side):
            nonlocal delta
            for p in side:
                labels = word(*lifted(p))
                delta ^= labels
                local.update(labels - {-1})
                aliases.setdefault(p, len(aliases)-1)
            return tuple(aliases[x] for x in side)

        source_table(tuple((rename(left), rename(right)) for left, right in group))
        domain = local | (self.state - {-1})
        assert len(domain) <= 4*b + 9
        assert {x for x in domain if x > self.raw} == (word(batch_head) - {-1})
        assert delta - {-1}
        # Nonconstant affine discrepancy is odd on exactly half the domain.
        mass = 1 << (len(domain)-1)
        self.original += mass
        self.record(domain, mass, self.state ^ delta)
        return partial ^ delta


def physical(x, t, m):
    """Move the t lowest bits, in reverse order, to the top."""
    hi = 0
    for k in range(t):
        hi = 2*hi + ((x >> k) & 1)
    return (hi << (m-t)) + (x >> t)


def replay(n, copies):
    m = (8*n-1).bit_length()
    M = 1 << m
    d = m.bit_length()-1
    b = 1 << d
    first = 2*n*n + 1
    R = copies*(2*m-1)
    S = (R+1)*M//2
    L = copies*((m+d-1)//d + (m+d-2)//d) + 1
    G = L*M//b
    stream = gates(n, copies)
    proof = Proof(2*(first-1 + R*M))
    prev = Row(proof, [-1]*(2*n+1) + [0]*(M-2*n-1))
    target = [j for j in range(1, 2*n+1) for _ in range(2)] + [0]*(M-4*n)
    rows = list(zip(ports(M), [*range(m), *reversed(range(m-1))], strict=True))
    slabs = [half[i:i+d] for half in (rows[:m], rows[m:]) for i in range(0, len(half), d)]
    head, path, r = -1, [], 0
    steps = 0
    for slab in slabs*copies + [[]]:
        lo = min([m-d] + [t for _, t in slab]) if slab else 0
        mask = (b-1) << lo
        batches = {x: [] for x in range(M) if not x & mask}
        current = prev.ports
        for cells, t in slab:
            before = min(r % (2*m-1), 2*m-1-r % (2*m-1))
            r += 1
            after = min(r % (2*m-1), 2*m-1-r % (2*m-1))
            pi, po = ({physical(x, j, m): x for x in range(M)} for j in (before, after))
            out = [first + (r-1)*M + physical(x, after, m) for x in range(M)]
            for i, j, k, l in cells:
                a, c = pi[i], pi[j]
                assert a ^ c == 1 << t and {a, c} == {po[k], po[l]}
                assert (a & ~mask) == (c & ~mask)
                switch = (current[a], current[c]), (out[po[k]], out[po[l]])
                assert next(stream) == (*switch, 1)
                batches[a & ~mask].append([switch])
            current = out
        if not slab:
            for x in range(0, M, 2):
                assert target[x] == target[x+1]
                pair = [((current[i],), (target[i],)) for i in (x, x+1)]
                for comparison in pair:
                    assert next(stream) == (*comparison, 1)
                batches[x & ~mask].append(pair)
        nxt = Row(proof, current) if slab else None
        words = [prev, nxt] if nxt else [prev]
        expression = word(prev.p[-1])
        assert head == prev.p[-1] and not path
        for key, batch in batches.items():
            partial = word()
            for group in batch:
                partial = proof.source(head, partial, group, b)
                steps += 1
            proof.expected ^= partial
            touched = [(row, key | (i << lo)) for row in words for i in range(b)]
            ends = word(*(z for row, i in touched for z in lifted(row.ports[i])))
            assert ends == partial
            for row, i in touched:
                if row.decode:
                    proof.toggle(row.decode[i])
            for y in reversed(path):
                proof.toggle(y)
            for row, i in touched:
                for y in row.moves[i]:
                    proof.toggle(y)
                expression ^= word(row.p[i], row.p[i+1])
            assert proof.state == expression and len(expression) <= 4*b+5
            head, path = proof.pack(expression)
            for y in path:
                proof.toggle(y)
            assert proof.state == word(head)
            form = proof.forms.get(head, word(head))
            assert proof.expected == form
            if head:
                proof.readings.append(form)
        prev = nxt
    assert steps == S and not proof.state and next(stream)[-1] == 2
    assert len(proof.readings) == rank(proof.readings) == G-1
    hub = word(proof.raw+1)  # Original variable from the next link, outside these forms.
    masked = [row ^ hub for row in proof.readings]
    redundant = [u ^ v for u, v in zip(masked, masked[1:])]
    assert rank([hub] + masked + redundant) == G
    assert all(y in proof.uses for y in proof.args)
    assert rank(proof.forms.values()) == (L-1)*M
    assert len(proof.args) <= 3*(L-1)*M + (4*b+4)*G
    assert max(proof.depth.values()) <= 1+2*m+(4*b+4).bit_length()
    assert proof.moves-S <= 8*(L-1)*M + 2*(4*b+4)*G
    assert proof.width <= 12*b+16 and proof.original <= S << (4*b+9)
    assert proof.mass <= proof.moves << proof.width
    print(n, copies, d, S, G-1, (L-1)*M, len(proof.args), max(proof.depth.values()),
          proof.moves, proof.width, proof.original, proof.mass)


if __name__ == "__main__":
    print("n copies d steps r all-r gates depth moves width original total")
    for size in ((1, 1), (2, 2), (3, 1), (17, 1), (1, 512)):
        replay(*size)
    print("local tables", source_table.cache_info().currsize, gate_table.cache_info().currsize)
