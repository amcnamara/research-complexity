"""Small diagnostics for generation-limited conditional samples."""
from itertools import product, combinations
from math import comb, sqrt, ceil
from random import Random


def splices():
    count = 0
    for n, b, g in product(range(1, 7), range(1, 7), range(4)):
        explicit = set()
        for k in range(1, min(g+1, n, b)+1):
            for ids in combinations(range(b), k):
                for cuts in combinations(range(1, n), k-1):
                    explicit.add(tuple(ids[sum(t >= u for u in cuts)] for t in range(n)))
        formula = sum(comb(b, k)*comb(n-1, k-1) for k in range(1, g+2))
        assert len(explicit) == formula
        # Enumerate the repeated-prefix genealogy separately.
        seen = {(i,)*n for i in range(b)}
        for _ in range(g):
            seen |= {word[:k]+(i,)*(n-k) for word in seen
                     for k in range(n+1) for i in range(word[-1]+1, b)}
        assert seen == explicit
        count += len(seen)
    print("owner counts across 144 settings", count)


class Oracle:
    def __init__(self, rng):
        self.rng = rng
        self.words = [tuple(w) for w in product(range(2), repeat=8)
                      if sum(w) % 3 != 1]
        self.options = {}
        for w in self.words:
            for t in range(len(w)):
                self.options.setdefault(w[:t], []).append(w)
        self.seen = {}
        self.count = self.maxgen = 0

    def draw(self, addr, g):
        if g:
            assert self.seen[addr] < g
        else:
            assert not addr
        w = self.rng.choice(self.options[addr])
        for t in range(len(w)+1):
            self.seen[w[:t]] = min(self.seen.get(w[:t], g), g)
        self.count += 1
        self.maxgen = max(self.maxgen, g)
        return w[len(addr):]


def replay():
    # Two original addresses of successive lengths. Compare the suffix
    # of the first with a forced 1 followed by the second suffix.
    rng = Random(7)
    O = Oracle(rng)
    a, b = (0,), (1, 0)
    def new_addresses():
        O.seen.clear()
        while a not in O.seen or b not in O.seen:
            O.draw((), 0)
    p = {w[len(a):]: 1/len(O.options[a]) for w in O.options[a]}
    q = {(1,)+w[len(b):]: 1/len(O.options[b]) for w in O.options[b]}
    target = sum(sqrt(s*q.get(w, 0)) for w, s in p.items())
    def mass(word, anchor, fixed, size=3, K=64):
        common = 0
        prob = 1.
        for j, t in enumerate(range(0, len(word), size), 1):
            sub = word[t:t+size]
            hits = 0
            for _ in range(K):
                sample = fixed + O.draw(anchor, j)
                hits += sample[:len(sub)] == sub
            if not hits:
                return 0.
            prob *= hits/K
            anchor += sub[len(fixed):]
            common += len(sub)
            fixed = ()
        assert common == len(word)
        return prob
    results = []
    for _ in range(1500):
        new_addresses()
        word = O.draw(a, 1) if rng.randrange(2) else (1,)+O.draw(b, 1)
        # Index the two independent streams by generation. Each uses
        # only its own preceding witnesses for all later blocks.
        x = mass(word, a, ())
        y = mass(word, b, (1,))
        results.append(2*sqrt(x*y)/(x+y) if x+y else 0.)
    observed = sum(results)/len(results)
    assert O.maxgen == ceil(7/3) and abs(target-observed) < .04
    print("calls", O.count, "generation", O.maxgen, "score", observed, "target", target)


if __name__ == "__main__":
    splices()
    replay()
