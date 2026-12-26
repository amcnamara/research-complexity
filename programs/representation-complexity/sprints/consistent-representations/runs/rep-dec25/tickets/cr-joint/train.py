"""Exact checks for the transition order, signed transports and the error budget.

Run python3 -B train.py. Each input table lists square roots of the
nonnegative weights as positive integers. Omitted entries have weight zero.
Rows and columns are hidden states. Start and end states are both zero.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from random import Random


def prune(train):
    """Discard any entry that occurs on no complete path on any word."""
    ends = {0}
    right = []
    for layer in reversed(train):
        right.append(ends)
        ends = {i for table in layer for i, j in table if j in ends}
    result = []
    starts = {0}
    for layer, live in zip(train, reversed(right)):
        result.append([{(i, j): w for (i, j), w in t.items()
                        if i in starts and j in live} for t in layer])
        starts = {j for t in result[-1] for _, j in t}
    return result


def features(t):
    split = any((i, 0) in t and (i, 1) in t for i in (0, 1))
    merge = any((0, i) in t and (1, i) in t for i in (0, 1))
    through = any((0, i) in t and (1, 1-i) in t for i in (0, 1))
    return split, merge, through


def levels(train):
    """Color all events at one time before updating the live splits."""
    live = height = 0
    colors = []
    for layer in train:
        flags = [features(t) for t in layer]
        current = [1 + live if merge else int(split) for split, merge, _ in flags]
        height = max([height] + current)
        if not any(through for _, _, through in flags):
            live = 0
        for c, (split, _, _) in zip(current, flags):
            if split:
                live = max(live, c)
        colors.append(current)
    return height, colors


def q(pair):
    a, b = pair
    return (a & b).bit_count() % 2


def xor(u, v):
    return (u[0] ^ v[0], u[1] ^ v[1])


@lru_cache(None)
def generators(height):
    """Small dimensions only. Find real signed shifts by pairwise differences."""
    d = next(d for d, rho in [(1, 1), (2, 2), (4, 4), (8, 8), (16, 9)]
             if rho >= height)

    def extend(chosen, pool):
        if len(chosen) >= height:
            return chosen
        while len(chosen) + len(pool) >= height:
            u, pool = pool[0], pool[1:]
            found = extend(chosen + [u], [v for v in pool if q(xor(u, v))])
            if found:
                return found
        return None

    family = extend([(0, 0)], [u for u in product(range(d), repeat=2) if q(u)])
    assert family and all(q(xor(u, v)) for u, v in combinations(family, 2))
    return d, family


def lift(train):
    h, colors = levels(train)
    d, units = generators(h)
    tagged = [[{(i, j): (w, units[c-1] if c and i != j else (0, 0))
                for (i, j), w in table.items()} for table, c in zip(layer, row)]
              for layer, row in zip(train, colors)]
    return h, d, tagged


def mass(word):
    p = {0: 1}
    for table in word:
        out = defaultdict(int)
        for (i, j), (w, _) in table.items():
            out[j] += p.get(i, 0) * w*w
        p = out
    return p.get(0, 0)


def amplitude(word, v):
    """One common D-vector, updated by signed shifts."""
    states = {0: v}
    for table in word:
        out = defaultdict(lambda: [0]*len(v))
        for (i, j), (w, (a, b)) in table.items():
            if i in states:
                for z, x in enumerate(states[i]):
                    out[j][z ^ a] += (-1)**q((z, b)) * x * w
        states = out
    return states.get(0, [0]*len(v))


def energy(v):
    return sum(x*x for x in v)


def all_bad(word):
    """Sum weights of ordered pairs with at least one excursion and none good."""
    zero = (0, 0)
    states = {(0, 0, zero, False): 1}
    for table in word:
        out = defaultdict(int)
        for (i, j, delta, seen), weight in states.items():
            for (a, u), (w, s) in table.items():
                if a != i:
                    continue
                for (b, v), (t, r) in table.items():
                    if b != j:
                        continue
                    new = xor(delta, xor(s, r))
                    if u == v and i != j and q(new):
                        continue
                    key = (u, v, new if u != v else zero, seen or u != v)
                    out[key] += weight * w * t
        states = out
    return states.get((0, 0, zero, True), 0)


def compare_runs(word):
    """Independent path expansion and enumeration of all single excursions."""
    runs = [([0], 1, [])]
    for table in word:
        runs = [(p + [j], scale*w, tags + [s])
                for p, scale, tags in runs
                for (i, j), (w, s) in table.items() if i == p[-1]]
    runs = [r for r in runs if r[0][-1] == 0]
    assert sum(scale**2 for _, scale, _ in runs) == mass(word)
    bad = 0
    intervals = set()
    for (p, x, tags), (s, y, other) in combinations(runs, 2):
        excursions = []
        delta = (0, 0)
        for i, (a, b) in enumerate(zip(tags, other)):
            if p[i] == s[i]:
                start = i
            delta = xor(delta, xor(a, b))
            if p[i] != s[i] and p[i+1] == s[i+1]:
                excursions.append((start, i, q(delta)))
                delta = (0, 0)
        assert excursions
        if len(excursions) == 1:
            intervals.add(excursions[0][:2])
        if not any(good for _, _, good in excursions):
            bad += 2*x*y
    assert bad == all_bad(word)
    return bad, intervals


def table(mask):
    return {(i, j): 1 + 2*i + j for i, j in product(range(2), repeat=2)
            if mask >> (2*i+j) & 1}


def test(train, rng):
    train = prune(train)
    height, d, tagged = lift(train)
    edges = set()
    total = 0
    for letters in product(*(range(len(row)) for row in train)):
        word = [row[x] for row, x in zip(tagged, letters)]
        bad, intervals = compare_runs(word)
        edges.update(((i, letters[i]), (j, letters[j])) for i, j in intervals)
        assert bad == 0
        v = [rng.randrange(-4, 5) for _ in range(d)]
        assert energy(amplitude(word, v)) == energy(v)*mass(word)
        total += 1
    # Recover all comparabilities and maximum chain independently from path pairs.
    flags = {(i, x): features(t) for i, layer in enumerate(train)
             for x, t in enumerate(layer)}
    expected = {(a, b) for a, (s, _, _) in flags.items() for b, (_, m, _) in flags.items()
                if s and m and a[0] < b[0] and
                all(any(features(t)[2] for t in train[k]) for k in range(a[0]+1, b[0]))}
    assert edges == expected
    dp = {}
    for b, (s, m, _) in flags.items():
        if s or m:
            dp[b] = 1 + max([dp[a] for a, z in edges if z == b] or [0])
    assert height == max(dp.values(), default=0)
    return total


def check():
    rng = Random(322759)
    words = 0
    for first, b, c, last in product((0, 1, 2, 3), range(16), range(16), (0, 1, 4, 5)):
        words += test([[table(m)] for m in (first, b, c, last)], rng)
    for _ in range(200):
        words += test([[table(rng.randrange(16)) for _ in range(2)] for _ in range(5)], rng)
    for n in range(2, 10):
        full = prune([[table(15)] for _ in range(n)])
        assert levels(full)[0] == n
        words += test(full, rng)
    print("Exact words, all comparabilities, height and output energy:", words)

    # Arbitrarily long common support, consecutive windows selected by letters.
    window = prune([[table(3), table(5), table(9)] for _ in range(80)])
    h, d, tagged = lift(window)
    assert (h, d) == (2, 2)
    one_word = [row[i % 2] for i, row in enumerate(tagged)]
    assert 2**40 <= mass(one_word) == energy(amplitude(one_word, [1, 0]))
    print("Overlapping windows: height", h, "dimension", d, "paths", 2**40)

    # Adverse example: the only ambiguity persists across two internal sites.
    # Tag the two arriving hidden bits, so that one differing bit alone tests good.
    i = (1, 1)
    z = (0, 0)
    fail = [{(0, 0): (1, z), (0, 1): (1, i)},
            {(0, 0): (1, z), (1, 1): (1, i)},
            {(0, 0): (1, z), (1, 0): (1, z)}]
    assert compare_runs(fail) == (2, {(0, 2)})
    assert mass(fail) == 2 and energy(amplitude(fail, [1, 0])) == 0
    print("One-site-only failure: mass 2, squared norm 0")

    # Bad pairs may have arbitrarily small mass. The absolute error can attain it.
    rare = [{**fail[0], (0, 0): (1000, z)}, *fail[1:]]
    assert all_bad(rare) == mass(rare) - energy(amplitude(rare, [1, 0])) == 2000
    assert mass(rare) == 1000001

    nonzero = small = 0
    for _ in range(600):
        word = [{ij: (v, (rng.randrange(4), rng.randrange(4)))
                 for ij, v in table(rng.randrange(1, 16)).items()} for _ in range(7)]
        bad, _ = compare_runs(word)
        v = [2, 0, -3, 1]
        p = mass(word)
        assert abs(energy(amplitude(word, v)) - p*energy(v)) <= bad*energy(v)
        nonzero += bad > 0
        small += 0 < bad < p
    assert small > 0
    print("600 perturbations. Positive budget:", nonzero, "strictly below mass:", small)


if __name__ == "__main__":
    check()
