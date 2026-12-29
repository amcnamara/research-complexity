"""Adversarial checks of command repair and the two-cap packing."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random


def subsets(e):
    return [frozenset(s) for i in range(len(e)+1) for s in combinations(e, i)]


def pack(rng, shared):
    # Two numbered blue roles, five one-bit command addresses.
    # Work in integer units of the common denominator.
    denominator = 3**2 * 2**5

    def cost(s):
        return 3**sum(v < 0 for v in s) * 2**sum(v >= 0 for v in s)

    pool = []
    for a, b in product(range(7), repeat=2):
        for _ in range(2):
            s = {-a-1, -b-8}
            s.update(2*i+rng.randrange(2)
                     for i in rng.sample(range(shared, 5), rng.randint(1, 5-shared)))
            s.update(2*i for i in range(shared))
            pool.append(frozenset(s))
    rng.shuffle(pool)
    above = Counter()
    wt = Counter()
    for e in pool:
        parts = subsets(e)
        amount = min(denominator//cost(t)-above[t] for t in parts)
        assert amount >= 0
        wt[e] += amount
        for t in parts:
            above[t] += amount
    tight = [t for t in above if above[t]*cost(t) == denominator]
    assert all(any(t <= e for t in tight) for e in pool)
    assert all(v <= 2**7*c for c, v in Counter(map(cost, tight)).items())
    checks = 0
    for t in tight:
        if any(i < 0 for i in t):
            continue
        residual = Counter()
        for e, w in wt.items():
            if t <= e:
                for p in subsets(e-t):
                    residual[p] += w
        assert residual[frozenset()] == above[t]
        for p, w in residual.items():
            assert w * cost(p) <= above[t]
            checks += 1
    return len(tight), sum(bool(t) and min(t) >= 0 for t in tight), checks


def audit(rng):
    # Each vertex stands for one block with two labels, one record per label.
    # Accepted proposals use a fixed nonzero index, changing the low bit.
    n = 10
    labels = range(2*n)
    slots = list(product(labels, range(3)))
    perm = [rng.sample(labels, len(labels)) for _ in range(3)]
    original = {x: rng.randrange(3) for x in slots}
    owner = {(x, u): rng.randrange(3) for x, u in product(labels, range(n))}
    level = list(range(n))
    rng.shuffle(level)

    def value(slot, y, lev, owners):
        x, j = slot
        if y is not None and lev[y//2] < lev[x//2] and owners[x, y//2] == j:
            return y
        return -1-j

    proposed = {(x, j): perm[c][x] ^ 1 for (x, j), c in original.items()}
    actual = {s: value(s, y, level, owner) for s, y in proposed.items()}
    blue, red = {}, {}
    if rng.randrange(4) == 0:
        # Force a path and shortcut. The first and last blue use one record.
        blue.update({(0, 0): 2, (2, 0): 4, (4, 0): 6, (0, 1): 6})
    for s in rng.sample([t for t in slots if t not in blue], rng.randrange(1, 9)):
        if rng.randrange(3):
            red[s] = actual[s]
        else:
            blue[s] = rng.choice(labels)
    if not blue or any(y == actual[s] for s, y in blue.items()):
        return "unchanged"
    edges = defaultdict(set)
    routing = {}
    for (x, j), y in {**red, **blue}.items():
        if y >= 0:
            if (x, y//2) in routing:
                return "same record conflict"
            routing[x, y//2] = j
            edges[x//2].add(y//2)
    depth = [0]*n
    for _ in range(n):
        old = depth[:]
        depth = [max((1+old[y] for y in edges[x]), default=0) for x in range(n)]
    if depth != old:
        return "cycle"
    affected = {a//2 for (x, _), y in blue.items() for a in (x, y)}
    for _ in red:
        for s in red:
            pair = {s[0]//2, proposed[s]//2}
            if pair & affected:
                affected.update(pair)
    colors = {original[s] for s in red}
    # Check locality using the entire exposed graph with inverse edges.
    hood = {a//2 for (x, _), y in blue.items() for a in (x, y)}
    for _ in red:
        more = {y for c in colors for i in labels
                for x, y in ((i//2, perm[c][i]//2), (perm[c][i]//2, i//2))
                if x in hood}
        hood.update(more)
    assert affected <= hood
    levels = [depth[x] if x in affected else level[x] for x in range(n)]
    owners = dict(owner)
    owners.update({k: v for k, v in routing.items() if k[0]//2 in affected})
    activated = False
    for s, y in red.items():
        proposal = proposed[s]
        if s[0]//2 in affected and y < 0:
            activated |= value(s, proposal, levels, owners) >= 0
            proposal = None
        assert value(s, proposal, levels, owners) == y
    assert all(value(s, y, levels, owners) == y for s, y in blue.items())
    return "repaired activation" if activated else "ordinary repair"


if __name__ == "__main__":
    rng = Random(941)
    totals = [pack(rng, i % 3) for i in range(80)]
    assert sum(row[1] for row in totals) >= 52
    print("centers, nonempty pure, residual checks",
          *[sum(t) for t in zip(*totals)])
    tally = Counter(audit(rng) for _ in range(20000))
    assert tally["repaired activation"] and tally["cycle"]
    print(sorted(tally.items()))
