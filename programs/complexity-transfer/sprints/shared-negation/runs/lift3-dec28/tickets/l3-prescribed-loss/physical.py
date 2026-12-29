"""Test one chain witnessing all allowed arcs and price the selector itself."""

from itertools import combinations, islice, product
from pathlib import Path
import sys

from packing import matchings, packing, groups, labels, color

# Published binary gate harness at 212b39e6d. It records positive ancestors
# separately from the weight on the increasing raw chain.
sys.path.append(str(Path(__file__).resolve().parent.parent / 'l3-omitted-arcs'))
from selector import realize


def fixtures(k, pairs):
    """Linear number of rows to keep when shortening the list."""
    assert k
    mate = dict(pairs).get(0)
    ends = dict(pairs)
    rows = {(0,)*k, (0,)+(1,)*(k-1),
            tuple(int(p == 0 or p == mate) for p in range(k))}
    for i in range(1, k):
        rows.add(tuple(int(p != 0 and p != i and p != ends.get(i))
                       for p in range(k)))
        rows.add(tuple(int(0 < p <= i) for p in range(k)))
    assert len(rows) <= 2*k+1
    return rows


def payload(k, pairs):
    """Most frequent signature on the surviving starts, free elsewhere."""
    mate = dict(pairs).get(0)
    omit = tuple((i, j) for i, j in pairs if i)
    slots = groups(omit, packing(k, omit)[0])
    lab = labels(omit, slots)
    parts = {}
    for x in range(1 << len(omit)):
        parts.setdefault(color(x, lab), []).append(x)
    starts = {i: 1 << (len(omit)-p-1) for p, (i, _) in enumerate(omit)}
    free = sorted(set(range(k)) - {0, mate} - starts.keys())
    rows = max(parts.values(), key=len)
    for x in rows:
        fixed = {i: int(bool(b & x)) for i, b in starts.items()}
        fixed[0] = 1
        if mate is not None:
            fixed[mate] = 1
        for y in product((0, 1), repeat=len(free)):
            fixed.update(zip(free, y))
            yield tuple(fixed[p] for p in range(k))


def check_rows(words, pairs):
    k = len(words[0])
    assert words == sorted(set(words)) and all(len(w) == k for w in words)
    assert all(set(column) == {0, 1} for column in zip(*words))
    hits = set()
    for x, y in combinations(words, 2):
        first = None
        for j, (a, b) in enumerate(zip(x, y)):
            if a < b:
                if first is not None:
                    break
                first = j
            if a > b:
                assert first is not None
                hits.add((first, j))
    assert hits == set(combinations(range(k), 2)) - set(pairs)
    return len(hits)


def run():
    trials = weights = arcs = 0
    for r in range(6):
        for paired in matchings(tuple(range(2*r))):
            for shift in (0, 1):
                k = 2*r+shift
                if not k:
                    continue
                pairs = tuple((i+shift, j+shift) for i, j in paired)
                needed = fixtures(k, pairs)
                seed = sorted(needed)
                arcs += check_rows(seed, pairs)
                words = sorted(needed | set(payload(k, pairs)))
                check_rows(words, pairs)
                # Use only the designated rows. Vary the final-bin size.
                g = 3
                P = g*(len(seed)-1) + trials % g
                realize(P, g, seed, set(pairs), exact=True)
                weights += P+1
                trials += 1
    print("exact selector orders, weights, allowed and witnessed arcs",
          trials, weights, arcs)


def collision():
    for p in (0, 1):
        # The nested test as the remaining matching, with or without a mate.
        pairs = tuple([(i+1, i+21) for i in range(12)] +
                      [(13, 14), (15, 18), (16, 19), (17, 20)])
        if p:
            pairs = ((0, 33),) + pairs
        k = 33+p
        P, g = 498, 5
        length = 1+P//g
        seed = fixtures(k, pairs)
        extra = (w for w in payload(k, pairs) if w not in seed)
        words = sorted(seed | set(islice(extra, length-len(seed))))
        hits = check_rows(words, pairs)
        cost = realize(P, g, words, set(pairs), exact=True)
        print("NOTs, absent, witnessed, designated, bins, gate count",
              k, len(pairs), hits, len(seed), len(words), cost)


if __name__ == "__main__":
    run()
    collision()
