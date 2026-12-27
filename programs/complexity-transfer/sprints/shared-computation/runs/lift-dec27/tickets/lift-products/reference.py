"""Exhaust the path reduction at one zero on the cubic graph K4."""
from collections import Counter
from itertools import combinations

edges = list(combinations(range(4), 2))
stars = [sum(1 << i for i, uv in enumerate(edges) if v in uv) for v in range(4)]
masks = range(1 << len(edges))
def parity(x):
    return x.bit_count() % 2
def bits(x):
    return [1 << i for i in range(x.bit_length()) if x >> i & 1]

def test(a, ref, y, counts):
    # Exception at vertex zero. The fixed charge there is zero.
    actual = a & y
    if parity(actual & stars[0]):
        counts['exception'] += 1
        return
    q = ref ^ y
    leaves = q & stars[0]
    checks = []
    for v, star in enumerate(stars[1:], 1):
        support = star & q
        assert parity(a & star & ref)
        if support == star:
            if not (y & star):
                assert not parity(actual & star)
                counts['empty'] += 1
                return
            parts = [(star & ref, 1), (star & y, 1)]
            counts['splits'] += 1
        else:
            parts = [(support, 0)]
        for mask, charge in parts:
            assert mask.bit_count() <= 2
            checks.append((v, mask & ~leaves, charge ^ parity(a & mask & leaves)))
    assert sum(t for _, _, t in checks) % 2
    incidence = {e: [] for e in bits(q & ~leaves)}
    for i, (v, mask, charge) in enumerate(checks):
        for e in bits(mask):
            incidence[e].append(i)
        if parity(mask & a) != charge:
            assert not parity(actual & stars[v])
    assert all(len(pair) == 2 for pair in incidence.values())
    todo = set(range(len(checks)))
    while todo:
        # Start a path at a free end, or use an arbitrary cycle opening.
        i = min(todo, key=lambda j: (checks[j][1].bit_count(), j))
        first = 0 if checks[i][1].bit_count() < 2 else min(bits(checks[i][1]))
        walk, boundary = [], [first]
        while i in todo:
            todo.remove(i)
            walk.append(i)
            e = checks[i][1] ^ boundary[-1]
            boundary.append(e)
            if not e:
                break
            u, v = incidence[e]
            i = u ^ v ^ i
        assert boundary[-1] == first
        if sum(checks[j][2] for j in walk) % 2 == 0:
            continue
        counts['cycle' if first else 'path'] += 1
        lo, hi = 0, len(walk)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            left = sum(checks[j][2] for j in walk[lo:mid]) % 2
            if left != parity(a & boundary[lo]) ^ parity(a & boundary[mid]):
                hi = mid
            else:
                lo = mid
        v, mask, charge = checks[walk[lo]]
        assert parity(a & mask) != charge and not parity(actual & stars[v])
        return
    raise AssertionError('No odd component')

counts = Counter()
total = 0
for a in masks:
    for ref in masks:
        if all(parity(a & ref & s) for s in stars[1:]):
            for y in masks:
                test(a, ref, y, counts)
                total += 1
assert total == sum(counts[t] for t in ['exception', 'empty', 'path', 'cycle'])
print(total, dict(sorted(counts.items())))
