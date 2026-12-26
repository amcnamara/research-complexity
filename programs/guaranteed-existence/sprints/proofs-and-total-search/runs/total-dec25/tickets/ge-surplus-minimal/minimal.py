"""Private assignments in parallel, signed-coordinate images and local price checks.

A tuple of signed integers denotes the *violation*, with positive meaning one.
Import the published two-switch witness constructor, which also tests its cases.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ge-unary-minimal'))
from guard import Guard  # noqa: E402

OFF = ('0100', '0010', '0001', '0000', '1011', '1010')


def source_board(n):
    holes = [[] for _ in range(n)]
    sources = []
    for i in range(2*n):
        row = [3*i+j+1 for j in range(3)]
        sources.append(tuple(-x for x in row))
        sources.extend(combinations(row, 2))
        for j, x in enumerate(row):
            holes[(i+j) % n].append(x)
    for col in holes:
        sources.extend(combinations(col, 2))
    return sources


def literal(word, x):
    return word[abs(x)] if x > 0 else -word[-x]


def edge(p, q, t, a, b, c, d):
    return ((p, -q, t), (-t, -a, b), (-a, -b, c), (-b, -c, d),
            (-b, -c, -d), (-t, a, d), (-t, a, -d))


def parts(q):
    return [q[:2], *[(x,) for x in q[2:-2]], q[-2:]]


class Family:
    def __init__(self, raw):
        g = self.guard = Guard(raw)
        self.one = g.n+1
        image = self.image = [0, *range(1, g.n+1)] + [self.one]*(g.N-g.n)
        self.triples = []
        self.groups = {}
        for key, src in g.sources.items():
            q = tuple(sorted(src, key=abs))
            if key[0] == 'main':
                x, *rest = raw[key[1]]
                q = (x, g.a, g.gs[key[1]], *rest)
            start = len(self.triples)
            if len(q) == 2:
                z = self.fresh(self.one)
                self.triples.extend([(*q, -z), (*q, z)])
                self.groups[key] = (start, [], [z])
            elif len(q) == 3:
                self.triples.append(q)
                self.groups[key] = (start, [q], [])
            else:
                blocks = parts(q)
                if key[0] != 'main':
                    stop = next(i for i, u in enumerate(blocks)
                                if -self.one in [literal(image, x) for x in u])
                aux = [self.fresh(q[0] if key[0] == 'main' else
                                  self.one if i < stop else -self.one)
                       for i in range(len(blocks)-1)]
                for i, block in enumerate(blocks):
                    self.triples.append((*aux[max(i-1, 0):i], *block,
                                         *[-z for z in aux[i:i+1]]))
                self.groups[key] = (start, blocks, aux)
        v, m = len(image)-1, len(self.triples)
        lengths = Counter(x for q in self.triples for x in q)
        assert len(lengths) == 2*v
        hubs = {g.a, g.b, g.h}
        assert max(k for x, k in lengths.items() if abs(x) not in hubs) <= 16
        self.middle = [None]*m
        self.owner = list(range(m))
        self.edges = []
        prev = {}
        for i, src in enumerate(self.triples):
            new = []
            for x in src:
                r = x
                if x in prev:
                    p = prev[x]
                    r = self.fresh(literal(image, x))
                    t, a, b, c, d = (self.fresh(self.one) for _ in range(5))
                    self.edges.append((len(self.middle), p, r, t, a, b, c, d))
                    self.middle.extend(edge(p, r, t, a, b, c, d))
                    self.owner.extend([i]*7)
                new.append(r)
                prev[x] = r
            self.middle[i] = tuple(new)
        assert len(self.edges) == 3*m-2*v
        self.size0 = len(image)-1
        cap = Counter(abs(x) for q in self.middle for x in q)
        assert len(cap) == self.size0 and set(cap.values()) <= {2, 3, 4}
        hosts = {}
        for i, q in enumerate(self.middle):
            for x in q:
                hosts.setdefault(abs(x), i)
        need = defaultdict(Counter)
        for x, k in cap.items():
            if k < 4:
                need[hosts[x]][x] = 4-k
        self.final = []
        self.origin = []
        self.replacements = []
        for i, clause in enumerate(self.middle):
            self.replace(i, clause, need[i])
        self.size = len(image)-1
        assert self.size == 30*m-15*v
        assert len(self.final)*3 == 4*self.size
        assert {len(set(map(abs, q))) for q in self.final} == {3}
        assert set(Counter(abs(x) for q in self.final for x in q).values()) == {4}
        assert len(set(map(frozenset, self.final))) == len(self.final)
        self.check_projection()
        print("switch", g.N, len(g.sources), "split", v, m, "edges", len(self.edges),
              "inputs", self.size, "private clauses", len(self.final))

    def fresh(self, value):
        self.image.append(value)
        return len(self.image)-1

    def replace(self, i, clause, need):
        x = next((x for x in clause if need[abs(x)]), None)
        if x is None:
            self.final.append(clause)
            self.origin.append(i)
            return
        need[abs(x)] -= 1
        y, z = (w for w in clause if w != x)
        a = self.fresh(-literal(self.image, x))
        b = self.fresh(-literal(self.image, y))
        limits = [len(self.final)]
        self.replacements.append((x, y, a, b, limits))
        for left, right, test in [(-a, -b, z), (-a, b, y), (a, -b, x), (a, b, x)]:
            self.replace(i, (left, right, test), need)
            limits.append(len(self.final))

    def check_projection(self):
        images = []
        for src in self.final:
            s = {literal(self.image, x) for x in src}
            if -self.one in s or any(-x in s for x in s):
                continue
            images.append(frozenset(s - {self.one}))
        assert Counter(images) == Counter(map(frozenset, self.guard.raw))

    def private_batch(self, begin, end):
        """Bit j stores a full assignment isolating final clause begin+j."""
        full = (1 << (end-begin))-1
        bits = [0]*(self.size+1)
        middle, high = [0]*len(self.middle), [0]*len(self.triples)

        def bit(x):
            return bits[x] if x > 0 else full ^ bits[-x]

        def conjunction(xs):
            value = full
            for x in xs:
                value &= bit(x)
            return value

        for i in range(begin, end):
            k = self.origin[i]
            middle[k] |= 1 << (i-begin)
            high[self.owner[k]] |= 1 << (i-begin)
        for key, (start, blocks, _) in self.groups.items():
            test = sum(high[start:start+(len(blocks) or 2)])
            if test:
                for x in self.guard.private[key]:
                    if x > 0:
                        bits[x] |= test
        for start, blocks, aux in self.groups.values():
            if not blocks:
                bits[aux[0]] = high[start+1]
            else:
                # Descend at the selected block or at the first mismatch.
                live = full
                for j, z in enumerate(aux):
                    live &= conjunction(blocks[j]) & ~high[start+j]
                    bits[z] = live
        for i, src in enumerate(self.triples):
            assert conjunction(src) == high[i]
        for i, p, q, t, a, b, c, d in self.edges:
            bits[q] = bit(p) & ~sum(middle[i:i+7])
            bits[t] = full ^ sum(middle[i+1:i+7])
            for j, z in enumerate((a, b, c, d)):
                bits[z] = bits[t] | sum(middle[i+1+k] for k, w in enumerate(OFF) if w[j] == '1')
        for i, src in enumerate(self.middle):
            assert conjunction(src) == middle[i]
        for x, y, a, b, bounds in self.replacements:
            mark = [max(0, min(k-begin, end-begin)) for k in bounds]
            intervals = [(1 << u)-(1 << l) for l, u in zip(mark, mark[1:])]
            outside = full ^ sum(intervals)
            bits[a] = (outside & bit(-x)) | intervals[2] | intervals[3]
            bits[b] = (outside & bit(-y)) | intervals[1] | intervals[3]
        for i, src in enumerate(self.final):
            assert conjunction(src) == (1 << (i-begin) if begin <= i < end else 0), i

    def witnesses(self):
        for i in range(0, len(self.final), 4096):
            self.private_batch(i, min(len(self.final), i+4096))


def local():
    # Verify the first failed link partition on all bounded side paths.
    paths = 0
    for k in range(16):
        for v in product((0, 1), repeat=k):
            word = (1, *v)
            total = int(all(word))
            for i in range(k):
                if all(word[:i+1]) and not word[i+1]:
                    assert word[i] and not word[i+1]
                    total += 1
            assert total == 1
            paths += 1
    # A bare sum of failed links overcharges a second drop.
    assert sum(x > y for x, y in zip((1, 0, 1), (0, 1, 0))) == 2
    for w in product((0, 1), repeat=5):
        word = [None, 1, 0, *w]
        failures = [all(word[abs(x)] == (x > 0) for x in q)
                    for q in edge(1, 2, 3, 4, 5, 6, 7)]
        assert failures[0] if w[0] else any(failures[1:])
    print("path words", paths, "link words", 32)


if __name__ == '__main__':
    local()
    for n in (3, 4):
        raw = source_board(n)
        f = Family(raw)
        assert f.size == 12795*n
        f.witnesses()
        print("all clause deletions and all signed projections checked", n)
