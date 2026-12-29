"""Small synthetic tables for the two prefix passes, never a list input to the test.

The simulator enumerates possible payloads only to specify the pick oracle's
finite truth tables. All observations use individual bits and checked candidates.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from random import Random

TAGS = "PXQRY"
FILL = "AB"
VIEWS = ("PX", "QY", "PXQR", "PQRY")


def subsets(items, sizes):
    for size in sizes:
        for sub in combinations(items, size):
            yield frozenset(sub)


@lru_cache(None)
def words(m):
    return tuple(map("".join, product("01", repeat=m)))


@lru_cache(None)
def experiments(view):
    def fill(s):
        return s.union(FILL[:3-len(s)])

    out = []
    for s in subsets(TAGS, (1, 2, 3)):
        seen = s.intersection(view)
        if s != seen:
            for tag in sorted(seen):
                out.append((tag, fill(s), fill(seen)))
    assert len(out) == (16 if len(view) == 4 else 18)
    return tuple(out)


def named(tag, x, y, j, k):
    m = len(x)
    zero = "0"*m
    p, q = x[:j].ljust(m, "0"), y[:k].ljust(m, "0")
    return tag, *{"P": (p, zero), "X": (x, zero), "Q": (zero, q),
                  "Y": (zero, y), "R": (p, q), "A": (x, y), "B": (x, y)}[tag]


class Picks:
    def __init__(self, seed, order=None):
        self.rng = Random(seed)
        self.order = order
        self.table = {}
        self.off = defaultdict(set)
        self.exact = defaultdict(set)

    def bit(self, block, probe, code):
        assert probe in block
        if len(block) == 3:
            if block not in self.table:
                if self.order:
                    self.table[block] = min(block, key=lambda w: (self.order.index(w[0]), w))
                else:
                    self.table[block] = self.rng.choice(sorted(block))
            self.exact[block].add(code)
            assert self.table[block] in block
            return str(int(probe == self.table[block]))
        key = block, code
        if key not in self.table:
            self.table[key] = frozenset(w for w in sorted(block) if self.rng.randrange(2))
        self.off[block].add(self.table[key])
        return str(int(probe in self.table[key]))


class Trial:
    def __init__(self, picks, anchor, side, targets, syntax):
        self.pick = picks
        self.a, self.m, self.side = anchor, len(anchor), side
        self.g = targets
        self.code = (syntax, anchor, side)
        self.weak_cache = {}
        self.direct = self.tests = self.inner = 0

    def grid(self, j, k, supplied):
        weak = supplied is not None
        view = VIEWS[self.side + 2*int(weak)]
        width = j if self.side else k

        def spell(tag, target):
            args = (target, self.a) if self.side else (self.a, target)
            return named(tag, *args, j, k)

        # Finite oracle simulation. List the entire accepted payload set
        # separately for each tag before applying the coordinate switch.
        visible = {tag: spell(tag, (supplied or "").ljust(self.m, "0")) for tag in view}
        hidden = defaultdict(dict)
        for tag in TAGS+FILL:
            if tag in view:
                continue
            if tag in FILL or tag == ("X" if self.side else "Y"):
                for w in sorted(self.g):
                    if not weak or w.startswith(supplied):
                        hidden[tag][spell(tag, w)] = w
            else:
                assert not weak and tag in ("PR" if self.side else "QR")
                for p in words(width):
                    for bit in "01":
                        w = self.weak(p+bit)
                        if w is not None and w in self.g and w.startswith(p+bit):
                            hidden[tag][spell(tag, w)] = w
                            break

        actual = next(iter(self.g)) if len(self.g) == 1 else None
        legal = (actual is not None and
                 (actual.startswith(supplied) if weak else
                  self.weak(actual[:width+1]) == actual))
        for n, (tag, first, second) in enumerate(experiments(view)):
            stream = ""
            for i in range(self.m):
                block = set(visible[t] for t in first if t in visible)
                for t in hidden:
                    for payload, target in hidden[t].items():
                        if t in (first, second)[int(target[i])]:
                            block.add(payload)
                if legal:
                    expected = (first, second)[int(actual[i])]
                    assert block == {spell(t, actual) for t in expected}
                code = self.code, j, k, supplied, n, i
                stream += self.pick.bit(frozenset(block), visible[tag], code)
                if weak:
                    self.inner += 1
                else:
                    self.direct += 1
            for w in (stream, stream.translate(str.maketrans("01", "10"))):
                if not weak:
                    self.tests += 1
                if w in self.g:
                    return w
        return None

    def weak(self, supplied):
        if supplied in self.weak_cache:
            return self.weak_cache[supplied]
        before = self.inner
        value = None
        if len(supplied) == self.m:
            if supplied in self.g:
                value = supplied
        else:
            for i in range(self.m):
                j, k = (len(supplied), i) if self.side else (i, len(supplied))
                value = self.grid(j, k, supplied)
                if value is not None:
                    break
        assert self.inner-before <= 16*self.m**2
        self.weak_cache[supplied] = value
        return value

    def run(self):
        result = self.weak("")
        if result is None:
            for j, k in product(range(self.m), repeat=2):
                result = self.grid(j, k, None)
                if result is not None:
                    break
        assert self.direct <= 18*self.m**3 and self.tests <= 36*self.m**2
        assert result is None or result in self.g
        return result


def observe(w, accepted, pick):
    m = len(w)
    found = set()
    for side, i, bit in product((0, 1), range(m), "01"):
        targets = frozenset(t for t in accepted if t != w and t[i] == bit)
        trial = Trial(pick, w, side, targets, (accepted, i, bit))
        got = trial.run()
        if got is not None:
            assert got in accepted and got != w
            found.add(got)
    return found


def local(w, edges, cap):
    if w not in edges:
        return 0
    active = {w}
    pending = [w]
    while pending:
        v = pending.pop()
        for u in sorted(edges[v] - active):
            active.add(u)
            if len(active) > cap:
                return 0
            pending.append(u)
    back = {w}
    for _ in range(cap):
        back |= {u for u in active if edges[u] & back}
    return int(back == active and min(active) == w)


def terminal():
    total = 0
    for n in range(1, 5):
        pairs = tuple(combinations(range(n), 2))
        for directions in product((1, 2, 3), repeat=len(pairs)):
            edges = {v: set() for v in range(n)}
            for (a, b), d in zip(pairs, directions):
                if d & 1:
                    edges[a].add(b)
                if d & 2:
                    edges[b].add(a)
            assert sum(local(w, edges, n) for w in edges) == 1
            total += 1
    return total


def synthetic(m, families, seed, order=None):
    pick = Picks(seed, order)
    stats = Counter()
    for accepted in families:
        edges = {w: observe(w, accepted, pick) for w in sorted(accepted)}
        bits = [local(w, edges, 3) for w in words(m)]
        for w, s in zip(words(m), bits):
            if w not in accepted:
                assert not s
                continue
            for sign in (-1, 1):
                copies = [sign]+[1 if s > sign else -1]*abs(s-sign)
                assert sum(copies) == s and len(copies) <= 3
        if 1 <= len(accepted) <= 3:
            for w, v in combinations(sorted(accepted), 2):
                assert v in edges[w] or w in edges[v]
                stats["pairs"] += 1
            assert sum(bits) == 1
        stats["sets"] += 1
    stats["repeated triples"] = sum(len(v) > 1 for v in pick.exact.values())
    stats["disagreeing off-size blocks"] = sum(len(s) > 1 for s in pick.off.values())
    return stats


def boundary():
    # Prefix names and fillers precede both full singleton names.
    # Every true proper prefix misses in both supplied-prefix passes.
    x, y = "0101", "1010"
    pick = Picks(1, "PQRABXY")
    flags, output = [], []
    for side, (a, b) in enumerate(((x, y), (y, x))):
        t = Trial(pick, a, side, frozenset({b}), "boundary")
        h = [int(t.weak(b[:i]) == b) for i in range(len(b)+1)]
        assert h == [0]*len(b)+[1]
        flags.append(h)
        output.append(t.run())
    assert any(output)
    return flags, output


def moduli():
    count = 0
    for s in subsets(range(16), range(1, 5)):
        for y in s:
            assert any(all(u == y or y % d != u % d for u in s)
                       for d in range(1, 4*4*len(s)+1))
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions are required")
    print("terminal graphs", terminal())
    print("prefix transitions, recovered words", boundary())
    count = Counter()
    for m in range(4):
        sizes = range(len(words(m))+1) if m < 3 else (0, 1, 2, 3, 8)
        for seed, order in [(3, None), (37, "PQRABXY")]:
            count += synthetic(m, subsets(words(m), sizes), seed, order)
    assert count["disagreeing off-size blocks"] and count["repeated triples"]
    print("synthetic", dict(count))
    print("isolated targets", moduli())
