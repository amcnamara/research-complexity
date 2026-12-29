"""Try cross-list witnesses, prefix decoding and both partner polarities."""
from collections import Counter
from itertools import product
from random import Random

from pool import forecast, pairings, predicts, trajectory

stats = Counter()


def experiment(k, pairs, cut, c, e, seed, toy=False):
    n = 1 << k
    order = sorted(pairs, key=lambda p: -p[1])
    early, late = order[:cut], order[cut:]
    size = 1+seed % (len(late)-1)
    tests = {(): {}}
    partners = {}
    for a, (i, j) in enumerate(early):
        partners[j] = {late[(a+seed+t) % len(late)] for t in range(size)}
        tests[j,] = {j: (i, c)}
        for u, v in partners[j]:
            tests[j, v] = {j: (i, c), v: (u, e)}
    path = (lambda q, t: special(q, t, c, e)) if toy else (lambda q, t: trajectory(q, k, t))
    length = 2 if toy else n
    cols = {key: [path(x, trial) for x in range(length)] for key, trial in tests.items()}
    chain = []
    for q in (range(length) if seed % 2 else reversed(range(length))):
        if not chain or all(col[q][0] != col[chain[-1]][0] for col in cols.values()):
            chain.append(q)
    chain.sort()
    assert all(col[x][0] < col[y][0] for x, y in zip(chain, chain[1:])
               for col in cols.values())
    flip = 0 if e else n-1
    mask = -early[-1][1]
    on_prefix, entries, doubles = {}, {}, {}
    for q in chain:
        for _, j in early:
            w, eff = cols[j,][q]
            if j not in eff:
                continue
            z = w ^ flip
            assert z not in entries
            entries[z] = q, j
            prefix = z & mask
            if prefix in on_prefix:
                stats["repeated pool prefixes"] += 1
            assert on_prefix.setdefault(prefix, j) == j
            for _, v in partners[j]:
                w2, hits = cols[j, v][q]
                assert j in hits
                if v in hits:
                    assert w2 not in doubles
                    doubles[w2] = q, j, v

    # Witnesses range over the entire pool. Eligibility uses a prefix alone.
    rules = {p: forecast(entries, *p) for p in late}
    local = {(j, p): forecast([w for w, (_, v) in entries.items() if v == j], *p)
             for _, j in early for p in partners[j]}
    erased = set(entries)
    hits = errors = mass = count = 0
    for z in range(n):
        j = on_prefix.get(z & mask)
        multi = 1
        for u, v in late:
            active = (u, v) in partners.get(j, set())
            fire = predicts(rules[u, v], z, v)
            multi *= (3 if z & v else 1) if active and fire else 2
            if z not in entries:
                continue
            q, first = entries[z]
            assert j == first
            if not active:
                if fire and not z & v:
                    stats["unassigned errors avoided"] += 1
                continue
            if u & mask:
                stats["sources in observed prefix"] += 1
            count += bool(z & u and z & v)
            if not fire:
                if z & u and z & v:
                    assert z ^ u not in erased
                    erased.add(z ^ u)
                continue
            if not predicts(local[j, (u, v)], z, v):
                stats["forecasts requiring other lists"] += 1
            if z & v:
                hits += 1
                continue
            w2, changed = cols[j, v][q]
            assert changed == {j, v} and doubles[w2] == (q, j, v)
            errors += 1
        mass += multi
    assert mass == n << len(late)
    assert errors <= n and hits <= n+2*errors and count <= 4*n
    stats["pools"] += 1
    stats["first changes"] += len(entries)
    stats["assigned forecast errors"] += errors
    stats["double changes"] += len(doubles)
    stats["assigned double bits"] += count


def special(x, tests, c, e):
    # Four sources, then their respective targets, then a raw copy.
    # Dualize all gates and raw order if the late intervention is zero.
    flip = 1-e
    raw, first = x ^ flip, c ^ flip
    src = [first, first, raw, 0]
    outputs = [1-b for b in src]
    def target(i, a):
        if i == 0 and not first:
            return a & outputs[2]
        if i == 1:
            return (a | outputs[2]) if first else (raw & a)
        return a
    tgt, changed = [], set()
    for i, a in enumerate(outputs):
        j = 1 << (4-i)
        val = target(i, a)
        if j in tests:
            power, const = tests[j]
            assert power == 1 << (8-i)
            new = target(i, const ^ flip)
            if new != val:
                changed.add(j)
                val = new
        tgt.append(val)
    w = sum((b ^ flip) << (8-j) for j, b in enumerate(src+tgt+[raw]))
    return w, changed


if __name__ == "__main__":
    rng = Random(23017)
    for k, cut in ((8, 2), (10, 2), (10, 3)):
        candidates = list(pairings([1 << i for i in reversed(range(k))]))
        if k == 10:
            candidates = rng.sample(candidates, 50)
        for seed, pairs in enumerate(candidates):
            for c, e in product((0, 1), repeat=2):
                experiment(k, pairs, cut, c, e, seed)
    pairs = [(1 << (8-j), 1 << (4-j)) for j in range(4)]
    print("ordinary search assigned errors", stats["assigned forecast errors"])
    for c, e in product((0, 1), repeat=2):
        before = stats.copy()
        experiment(9, pairs, 2, c, e, 1, True)
        for name in ("forecasts requiring other lists", "assigned forecast errors"):
            assert stats[name] > before[name]
    assert stats["unassigned errors avoided"]
    for key, val in sorted(stats.items()):
        print(key, val)
