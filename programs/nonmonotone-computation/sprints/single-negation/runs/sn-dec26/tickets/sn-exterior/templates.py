"""Adverse tests on the hand-proved table invariants in proof.md."""
from collections import Counter
from itertools import product
from random import Random

from exterior import Positive, closure, compile_marked, profile, rebuild, supports


def candidate(rng, style, index):
    c = Positive(8)
    if style == "apart":
        left = c.fold("|", range(2, 5))
        right = c.fold("|", range(5, 8))
        blocks = [1 << i | 1 << (i + 3) for i in range(3)]
    else:
        left = c.fold("|", range(2, 6))
        right = left if style == "same" else c.add("|", left, 6)
        blocks = [3, 12]
    v = c.add("&", left, right)
    # A private row cone may reuse labels from the product and from both tags.
    pool = list(range(2, 10))
    for _ in range(4):
        pool.append(c.add(rng.choice("&|"), rng.choice(pool), rng.choice(pool)))
    flag = c.add("|", 8, pool[-1])
    row_end = flag
    paths = [c.add("&", flag, v)]
    if index % 3 != 0:
        paths.append(c.add("&", c.add("&", v, v), 9))
    if index % 5 == 0:
        paths.append(c.add("&", v, c.add("|", 9, pool[-2])))
    if index % 7 == 0:
        paths.append(c.add("&", left, 9))
    root = c.add("&", c.fold("|", paths), 1)
    # Put the NOT at the final AND and OR in the private positive completion
    # as in exterior.py. Its always-rejected branch is omitted from the tables.
    forbidden = [x | rng.choice([0, 64, 64, 128]) for x in blocks]
    for _ in range(index % 4):
        forbidden.append(sum(1 << i for i in rng.sample(range(8), rng.choice([2, 3, 4]))))
    guard = closure(c.n, forbidden)

    def keep(x):
        return not guard[x]

    cols = {i for i in c.gates if i <= v or i > row_end}
    counts = profile(c, root, keep)
    misses = {i: counts[i][2] for i, (op, l, r) in c.gates.items()
              if op == "&" and l in cols and r in cols and counts[i][2]}
    if misses == {v: 1}:
        return c, root, keep, left, right, v, cols


def splice(c, root, v, keep, T):
    """Enumerate all choices of occurrences to cut, or avoid K at every V."""
    possible = [set(), {(0, 0)}] + [{(1 << i, 0)} for i in range(c.n)]
    avoid = [set(), {0}] + [{1 << i} for i in range(c.n)]
    for i, (op, l, r) in c.gates.items():
        if op == "|":
            possible.append(possible[l] | possible[r])
            avoid.append(avoid[l] | avoid[r])
        else:
            possible.append({(a | b, k + h) for (a, k), (b, h) in product(possible[l], possible[r])})
            avoid.append({a | b for a in avoid[l] for b in avoid[r]})
        if i == v:
            possible[i].add((0, 1))
            avoid[i] = {a for a in avoid[i] if not keep(T | a)}
    return possible[root], {a for a in avoid[root] if keep(a)}


def check(instance, stats):
    c, root, keep, left, right, v, cols = instance
    marked, output, ep, j0, uses, T, tables, w = compile_marked(c, root, keep, cols, v)
    proof = supports(c, root)[0]
    good = {a for a in proof[v] if keep(T | a)}
    possible, safe = splice(c, root, v, keep, T)
    assert uses <= possible
    zero = closure(c.n, j0)
    assert all(zero[a] for a in safe)
    stats["avoiding"] += len(safe)
    # Test all independent good fills of all marked support/count pairs.
    for e, k in uses:
        for fills in product(good, repeat=k):
            word = e
            for piece in fills:
                word |= piece
            assert word in proof[root] and keep(word)
            stats["fills"] += 1
        stats["multiple"] += k > 1

    truth = closure(c.n, (z for z in proof[root] if keep(z)))
    m = closure(c.n, good)
    c0 = bytearray(zero[x] or (truth[x] and not keep(x)) for x in range(1 << c.n))
    ext = closure(c.n, ep)
    assert all(truth[x] == (c0[x] or ext[x] and m[x]) for x in range(1 << c.n))

    def guard(x, y):
        return not keep(x | y) or (not keep(T | x) and c0[x | y])

    for e, a in product(ep, proof[v]):
        assert guard(a, e) == (a not in good)
    stats["instances"] += 1
    if not ep:
        return
    out, top, accept, v2, _, _, chosen, _ = rebuild(
        c, left, right, cols, marked, output, tables, keep, guard)
    after = profile(out, top, accept)
    for i, (_, l, r) in out.gates.items():
        assert after[i][int(i in chosen)] <= w
        assert i in chosen or (l not in chosen and r not in chosen)
        if l in chosen and r in chosen:
            assert after[i][2] == int(i == v2)
    stats["rebuilt"] += 1


if __name__ == "__main__":
    rng = Random(261226)
    for name in ("apart", "same", "nested"):
        tally = Counter()
        for number in range(300):
            sample = candidate(rng, name, number)
            if sample:
                check(sample, tally)
        assert tally["rebuilt"] and tally["multiple"] and tally["avoiding"]
        print(name, dict(tally))
