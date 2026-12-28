"""Finite exact tests for archive.md. Positions are suffix-relative."""
from collections import Counter
from dataclasses import dataclass
from functools import cache
from itertools import product
from random import Random


@dataclass(frozen=True)
class Field:
    q: int
    high: int
    lowpart: int
    reverse: bool

    @property
    def Q(self):
        return 1 << self.q

    def times(self, x, y):
        acc = 0
        for _ in range(self.q):
            if y & 1:
                acc ^= x
            x <<= 1
            if x >= self.Q:
                x ^= self.Q + self.lowpart
            y >>= 1
        return acc

    @cache
    def value(self, u, x):
        cs = [(u >> shift) % self.Q for shift in range(0, self.high, self.q)]
        out = 0
        for a in (cs if self.reverse else reversed(cs)):
            out = self.times(out, x) ^ a
        return out

    def at(self, p):
        u, x = divmod(p, self.Q)
        return self.Q*x + self.value(u, x)


def split(lo, hi):
    """Cover [lo,hi) by aligned intervals [a,a+2^j)."""
    while lo < hi:
        j = (hi-lo).bit_length()-1
        if lo:
            j = min(j, (lo & -lo).bit_length()-1)
        yield lo, j
        lo += 1 << j


@cache
def solve(first, second, x, y, z, a, j):
    """Intersect two affine fibers on a dyadic interval by column reduction."""
    def f(t):
        return first.value(t, x)*first.Q + second.value(t, x)

    base = f(a)
    pool = {}
    for i in range(j):
        v, selector = f(a ^ (1 << i)) ^ base, 1 << i
        while v and v.bit_length() in pool:
            w, mask = pool[v.bit_length()]
            v ^= w
            selector ^= mask
        if v:
            pool[v.bit_length()] = v, selector
    goal, u = (y*first.Q + z) ^ base, a
    while goal:
        if goal.bit_length() not in pool:
            return None
        v, mask = pool[goal.bit_length()]
        u ^= mask
        goal ^= v
    assert a <= u < a+(1 << j) and f(u) == y*first.Q + z
    return u


def witness(old, new, coord, target, lo, hi):
    Q = old.Q
    x, y = divmod(coord, Q)
    xx, z = divmod(target, Q)
    if x != xx:
        return None
    for a, j in split((lo+Q-1-x)//Q, (hi+Q-1-x)//Q):
        u = solve(old, new, x, y, z, a, j)
        if u is not None:
            p = u*Q+x
            assert lo <= p < hi
            return p
    return None


@dataclass
class Record:
    f: Field
    size: int
    table: dict
    literal: dict
    pairs: tuple

    def bit(self, p):
        assert 0 <= p < self.size
        if p in self.literal:
            return self.literal[p]
        return self.table[self.f.at(p)]

    def decode(self):
        return tuple(self.bit(p) for p in range(self.size))

    def fast(self, raw):
        # Provisional extensions can be discarded even on internal conflicts.
        table = self.table.copy()
        for i, bit in enumerate(raw, self.size):
            c = self.f.at(i)
            if table.setdefault(c, bit) != bit:
                return None
        return Record(self.f, self.size+len(raw), table, self.literal, self.pairs)


def positions(pairs, g):
    return {b*g+j for e in pairs for b in e for j in range(g)}


def rebuild(old, raw, trial, pairs, g, r, stats):
    """No source access to the former prefix except old.table and old.literal."""
    literal = old.literal.copy()
    literal.update(enumerate(raw, old.size))
    total = old.size+len(raw)
    assert old.size % g == len(raw) % g == 0
    while len(pairs) <= r:
        stats["full searches"] += 1
        hidden = positions(pairs, g)
        sites = {}
        for p in sorted(literal.keys() - hidden):
            sites.setdefault((trial.at(p), literal[p]), p)
        # Ordinary intervals where the old table applies.
        prev = 0
        for right in sorted(({p for p in hidden if p < old.size}
                             | old.literal.keys() | {old.size})):
            if right > prev:
                for coord, bit in old.table.items():
                    x = coord // trial.Q
                    for z in range(trial.Q):
                        target = x*trial.Q+z
                        if (target, bit) in sites:
                            continue
                        pos = witness(old.f, trial, coord, target, prev, right)
                        if pos is not None:
                            sites[(target, bit)] = pos
            prev = right+1

        def get(i):
            return old.bit(i) if i < old.size else raw[i-old.size]

        clash = next((c for c, b in sites if b == 0 and (c, 1) in sites), None)
        if clash is None:
            table = {c: b for c, b in sites}
            return Record(trial, total, table, {p: get(p) for p in hidden}, pairs)
        a, b = sites[clash, 0], sites[clash, 1]
        assert get(a) != get(b) and trial.at(a) == trial.at(b)
        assert a not in hidden and b not in hidden
        stats["self" if a//g == b//g else "distinct"] += 1
        stats["removed old"] += min(a,b) < old.size
        pairs += ((a//g, b//g),)
    return None


def extend(old, raw, candidates, g, r, stats, restart=False):
    start = 0 if restart else candidates.index(old.f)
    if not restart:
        quick = old.fast(raw)
        if quick is not None:
            stats["fast"] += 1
            return quick
    for j in range(start, len(candidates)):
        pairs = old.pairs if not restart and j == start else ()
        got = rebuild(old, raw, candidates[j], pairs, g, r, stats)
        if got is not None:
            stats["changed model"] += got.f != old.f
            if not restart and j == start:
                assert len(got.pairs) > len(pairs)
            return got
        stats["eliminated"] += 1
    return None


def exercise(word, candidates, g, r, stats, guaranteed):
    """Start with no errors allowed and upgrade inside a large batch."""
    k = candidates[0].Q**2
    K = k*2
    rec = Record(candidates[0], 0, {}, {}, ())
    small = True
    before = stats["full searches"]
    while rec.size < len(word):
        t = rec.size+(k if small else K)
        raw = word[rec.size:t]
        ans = extend(rec, raw, candidates, g, 0 if small else r, stats)
        if small and ans is None:
            small = False
            end = min(((t+K-1)//K)*K, len(word))
            stats["switch first" if t < end else "switch last"] += 1
            ans = extend(rec, word[rec.size:end], candidates, g, r, stats, True)
        if ans is None:
            assert rec.decode()+word[rec.size:] == word and not guaranteed
            stats["fallback"] += 1
            return
        rec = ans
        assert rec.decode() == word[:rec.size]
        assert len(rec.pairs) <= r and len(rec.literal) <= 2*g*r
    assert stats["full searches"]-before <= len(candidates)*(2*r+5)
    allfit = any(all(word[i] == word[j] for i in range(len(word)) for j in range(i)
                     if f.at(i) == f.at(j)) for f in candidates)
    assert small == allfit
    stats["exact" if small else "wide"] += 1


def test():
    stats = Counter()
    rng = Random(917)
    for q in (1, 2, 3):
        Q = 1 << q
        high = q+2
        choices = [Field(q, high, low, rev) for low in range(Q)
                   for rev in (False, True)]
        n = 1 << (high+q)
        for _ in range(4000):
            f, g = rng.choices(choices, k=2)
            a, b = sorted(rng.sample(range(n+1), 2))
            p, u = rng.randrange(n), rng.randrange(n)
            x, y = f.at(p), g.at(u)
            got = witness(f, g, x, y, a, b)
            assert (got is not None) == any(
                f.at(v) == x and g.at(v) == y for v in range(a, b))
            if got is not None:
                assert f.at(got) == x and g.at(got) == y
            stats["affine tests"] += 1
        for g in (1, Q):
            for _ in range(90):
                f = rng.choice(choices)
                seed = [rng.randrange(2) for _ in range(Q**2)]
                word = [seed[f.at(i)] for i in range(n)]
                r = rng.randrange(4)
                for b in rng.sample(range(n//g), r):
                    for j in range(g):
                        word[b*g+j] ^= rng.randrange(2)
                exercise(tuple(word), choices, g, r, stats, True)
    # All length-eight strings. Keep the set hitting every conflict under
    # a particular model as the independent coverage test.
    choices = [Field(1, 2, l, rev) for l in range(2) for rev in (False, True)]
    for word in product(range(2), repeat=8):
        for g in (1, 2):
            eligible = any(len({i//g for i in range(8) if word[i] != seed[f.at(i)]}) <= 1
                           for f in choices for seed in product(range(2), repeat=4))
            exercise(word, choices, g, 1, stats, eligible)
    for key in ("switch first", "switch last", "removed old", "eliminated",
                "changed model", "exact", "wide", "fallback"):
        assert stats[key] > 0
    print(dict(stats))


if __name__ == "__main__":
    test()
