"""Replay supplied bank rows and test small selector and ranking instances."""
from collections import Counter
from itertools import combinations, product
from math import comb, isqrt
from random import Random


def pairs(n, s, t):
    for size in range(t, s+1):
        for a in combinations(range(n), size):
            for b in combinations(a, t):
                yield frozenset(a), frozenset(b)


def selectors(n, s, t):
    """Remove uncovered pairs by an exact conditional-mean row, ties to 0."""
    if n <= s:
        return [frozenset([i]) for i in range(n)]
    bad = list(pairs(n, s, t))
    result = []
    while bad:
        def score(prefix, length):
            free = set(range(length, n))
            total = 0
            for a, b in bad:
                chosen = a & prefix
                count = len(a & free)
                if len(chosen) == 1 and chosen <= b:
                    total += (s-1)**count * s**(s-count)
                elif not chosen and count:
                    total += len(b & free) * (s-1)**(count-1) * s**(s-count)
            return total

        mask = set()
        start = score(mask, 0)
        for i in range(n):
            if score(mask | {i}, i+1) > score(mask, i+1):
                mask.add(i)
        assert score(mask, n) >= start > 0
        result.append(frozenset(mask))
        bad = [(a, b) for a, b in bad if len(mask & a) != 1 or not mask & b]
    return result


def peel(reads, levels):
    active = set(range(len(reads)))
    rev = []
    for cap, masks in levels:
        # Use the active set at the start of the level for all isolations.
        assigned = {}
        for mask in masks:
            hit = mask & active
            if len(hit) == 1:
                i, = hit
                if reads[i] <= cap and i not in assigned:
                    assigned[i] = (mask, reads[i])
        rev.extend(assigned.values())
        active.difference_update(assigned)
    assert not active
    return list(reversed(rev))


def ranking_check():
    # Tiny dyadic blocks, deliberately tight caps and quotas to force pruning.
    letters = [(u, v, a) for u in range(3) for v in range(2)
               for a in range(3) if a != 1 or v == 0]

    def cost(c):
        return 3 + sum(c)

    def dp(prefix):
        def node(offset, size):
            if size == 1:
                alphabet = [prefix[offset]] if offset < len(prefix) else letters
                return Counter((cost(c), int(c[0] > 0), int(c[0] > 1)) for c in alphabet)
            left = node(offset, size//2)
            right = node(offset + size//2, size//2)
            out = Counter()
            for (x, i, j), a in left.items():
                for (y, k, l), b in right.items():
                    if size == 2 and i+k <= 1:
                        out[x+y, 0, j+l] += a*b
                    elif size == 4 and j+l <= 1:
                        out[x+y, 0, 0] += a*b
            return out
        return node(0, 4)

    truth = Counter()
    for row in product(letters, repeat=4):
        if any(sum(c[0] > 0 for c in row[j:j+2]) > 1 for j in (0, 2)):
            continue
        if sum(c[0] > 1 for c in row) > 1:
            continue
        truth[sum(map(cost, row)), 0, 0] += 1
    assert dp(()) == truth
    for key in truth:
        assert sum(dp((c,))[key] for c in letters) == truth[key]
    return sum(truth.values()), len(truth)


class Bank:
    def __init__(self, k, blocks):
        self.k = k
        self.cells = [dict() for _ in range(k)]
        self.head = [0]*k
        self.start, self.end = 0, blocks*(16*k+16)+32
        self.ticks = self.triples = self.bits = 0

    def joint(self, fields):
        # All omitted tapes require a stationary blank triple.
        row = [fields.get(i, (0, 0, 0)) for i in range(self.k)]
        unary = []
        for h, mem, (u, v, a) in zip(self.head, self.cells, row, strict=True):
            assert mem.get(h, 0) == u and h+a >= 0
            for z in (u, v, a+1):
                unary.append("1"*z + "0")
        for i, (u, v, a) in enumerate(row):
            self.cells[i][self.head[i]] = v
            self.head[i] += a
        self.ticks += 1
        self.triples += self.k
        charge = sum(4+u+v+a for u, v, a in row)
        assert len("".join(unary)) == charge
        self.bits += charge

    def walk(self, i, target):
        while self.head[i] != target:
            self.joint({i: (0, 0, 1 if self.head[i] < target else -1)})

    def lookup(self, data, plan):
        k, width = self.k, isqrt(self.k)
        assert width**2 == k
        visits = Counter(t for mask, _ in plan for t in mask)
        assert len(plan) <= k and len(visits) == k
        center = [self.end-8 if s < 0 else self.start+16*visits[t]-8
                  for t, (_, _, s) in enumerate(data)]
        done = [0]*k
        for mask, v in plan:
            for t in mask:
                done[t] += 1
                last = done[t] == visits[t]
                p = center[t] if last else self.start+16*done[t]-8
                self.walk(t, p)
                if last:
                    for e in (-1, 1):
                        self.walk(t, p+4*e)
                        self.joint({t: (0, 1, -e)})
                        self.walk(t, p)
            self.joint({t: (0, v, 1) for t in mask})
        assert self.head == [p+1 for p in center]
        self.joint({t: (0, 0, -1) for t in range(k)})
        self.joint(dict(enumerate(data)))
        for t, (_, _, s) in enumerate(data):
            e = 1 if s >= 0 else -1
            self.walk(t, center[t]+4*e)
            self.joint({t: (1, 0, -e)})
            self.walk(t, center[t]+2*e)
        parked = self.head.copy()
        before = [dict(m) for m in self.cells]
        for t, (_, v, s) in enumerate(data):
            if s == 0:
                assert v == 0
                continue
            self.walk(t, center[t]+s)
            other = [i for i in range(k) if i % width != t % width]
            line = [i for i in range(k) if i // width == t // width]
            self.joint({i: (0, v, s) for i in other})
            self.joint({i: (0, 0, -s) for i in line})
            self.joint({i: (v, v, s) for i in line})
            self.joint({i: (0, 0, -s) for i in other})
            self.joint({i: (v, 0, 0) for i in other})
            self.walk(t, parked[t])
            assert parked == self.head
            for mem, prev in zip(self.cells, before, strict=True):
                assert all(u == prev.get(h, 0) for h, u in mem.items())
        self.start += 16*k
        self.end -= 16
        assert self.start <= self.end
        for t in range(k):
            self.walk(t, self.start)
            assert all(not v or p < self.start or p > self.end
                       for p, v in self.cells[t].items())


def main():
    print("admissible tuples and weight classes", ranking_check())
    total = 0
    for n, s, t in [(7, 3, 1), (8, 4, 2), (9, 4, 1)]:
        masks = selectors(n, s, t)
        for a, b in pairs(n, s, t):
            assert any(len(a & m) == 1 and m & b for m in masks)
            total += 1
        assert len(masks) <= 1024*s*(n.bit_length()+1)
    print("isolated subset pairs", total)

    for s, guess in product((-1, 0, 1), repeat=2):
        for v in [0, 1, 2, 127]:
            if not s and v:
                continue
            e = 1 if guess >= 0 else -1
            offset = s+4*e-guess
            assert {-4: 1, 0: v, 4: 1}.get(offset, 0) == (s == guess)

    # Use tiny synthetic levels to force collisions and overwritten dummies.
    rng = Random(618)
    k = 4
    rows = [(0, 1, 0, 127), (2, 0, 1, 0), (1, 2, 3, 0), (0, 0, 0, 0)]
    singleton = [frozenset([i]) for i in range(k)]
    groups = [frozenset([0, 1]), frozenset([2, 3]), frozenset(range(k))]
    layouts = [(0, singleton), (2, groups), (127, singleton)]
    count = overlaps = ticks = 0
    for moves in product((-1, 0, 1), repeat=k):
        bank = Bank(k, len(rows))
        for reads in rows:
            data = [(u, 0 if not s else rng.choice((0, 1, 127)), s)
                    for u, s in zip(reads, moves, strict=True)]
            plan = peel(reads, layouts)
            overlaps += sum(len(m) for m, _ in plan)-k
            bank.lookup(data, plan)
            count += 1
        ticks += bank.ticks
    assert overlaps > 0
    print("lookups, earlier dummy deposits, bank ticks", count, overlaps, ticks)
    for a in range(1, 20):
        h = 2*a
        n0 = 1 << (h-1).bit_length()
        top = h - (n0.bit_length()-1)
        assert (h+top)//(top+1) <= 2
        for ell in range(top+1):
            t = (h+ell)//(ell+1)
            assert t <= 2*((h+ell+1)//(ell+2))
            assert comb(n0 << ell, t) <= 2**(3*(ell+1)*t)


if __name__ == "__main__":
    main()
