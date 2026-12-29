"""Finite truth-table checks. No evaluation of search or oracle instances."""
from itertools import product


def top(levels):
    r = max(i for i, mask in enumerate(levels) if mask)
    return r, levels[r]


def probe(levels, start, first):
    k = len(levels)-1
    bit = lambda i: start ^ (i % 2)
    hit = [any(m & (1 << bit(i)) for m in levels[i:]) for i in range(first, k+1)]
    nested = [any(hit[i:]) for i in range(len(hit))]
    active = sum(nested)
    assert nested == [True]*active + [False]*(len(hit)-active)
    return (bit(first) ^ 1) ^ (active % 2)


def trials():
    total = dual = empty = mixed = gaps = 0
    for k in range(8):
        for zero in (1, 2, 3):
            for tail in product(range(4), repeat=k):
                levels = (zero,)+tail
                r, mask = top(levels)
                if mask == 3:
                    continue
                correct = mask-1
                total += 1
                mixed += 3 in levels[:r]
                gaps += 0 in levels[:r]
                for start in range(2):
                    assert probe(levels, start, 0) == correct
                    dual += 1
                    empty += not any(m & (1 << (start ^ (i % 2)))
                                     for i, m in enumerate(levels))
                    if zero & (1 << start):
                        assert probe(levels, start, 1) == correct
    print("admissible, two orientations, empty, mixed, gaps",
          total, dual, empty, mixed, gaps)


def max_changes(k, table, actual):
    """Maximum over all increasing chains inside actual, including jumps."""
    value = lambda a: (table >> a) & 1
    best = {0: 0}
    for b in range(1, 1 << k):
        if b & ~actual:
            continue
        best[b] = max(c + (value(a) != value(b))
                      for a, c in best.items() if not a & ~b)
    last = max(best.values())
    assert (value(0) ^ (last % 2)) == value(actual)
    return value(0), last, value(actual)


def combine():
    pairs = both = mixed = 0
    for k in range(4):
        cache = {}
        for t, a in product(range(1 << (1 << k)), range(1 << k)):
            profile = max_changes(k, t, a)
            cache[profile] = cache.get(profile, 0)+1
        for x, y in product(cache, repeat=2):
            for visible in (1, 2, 3):
                branch = [z for i, z in enumerate((x, y)) if visible & (1 << i)]
                if len({z[2] for z in branch}) > 1:
                    continue
                levels = [0]*(k+1)
                for b, last, answer in branch:
                    for i in range(last+1):
                        levels[i] |= 1 << (b ^ (i % 2))
                r, mask = top(levels)
                assert mask == 1 << answer
                for vote in (0, 1):
                    if levels[0] & (1 << vote):
                        assert probe(levels, vote, 1) == answer
                count = cache[x]*cache[y]
                pairs += count
                if visible == 3:
                    both += count
                    if levels[0] == 3:
                        mixed += count
                        assert r > 0
    print("paired profiles with multiplicity, both visible, mixed base",
          pairs, both, mixed)


if __name__ == "__main__":
    trials()
    combine()
