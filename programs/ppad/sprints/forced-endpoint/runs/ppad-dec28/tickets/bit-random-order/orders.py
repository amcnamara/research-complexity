"""Test the two fixed laws, exceptions, cut grouping and physical support."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]
PARENT = HERE.parent / 'bit-random-rim'
BASE = 'd2a853179732c090d5645f446848306d4bd276ee'
module = PARENT / 'products.py'
assert module.read_bytes() == subprocess.check_output(
    ['git', 'show', BASE+':'+str(module.relative_to(ROOT))], cwd=ROOT)
sys.dont_write_bytecode = True
sys.path.insert(0, str(PARENT))
from products import Products, THROUGH, NEGATIVE, ROWS, independence  # noqa: E402


def colour(edges, degree):
    classes = []
    for u, v in edges:
        for group in classes:
            if all((a, v) not in edges and (u, b) not in edges for a, b in group):
                group.append((u, v))
                break
        else:
            classes.append([(u, v)])
    assert len(classes) <= 2*degree**2
    assert Counter(e for group in classes for e in group) == Counter(edges)
    for group in classes:
        vertices = {v for e in group for v in e}
        assert len(vertices) == 2*len(group)
        assert set(group) == {e for e in edges if set(e) <= vertices}
    return list(map(tuple, classes))


def background(group):
    return [sum(digits) for digits in product(*[(0, 1 << u, 1 << v) for u, v in group])]


@lru_cache(None)
def accounting(group):
    # In units of 1 / 3^s. Include one copy per possible planted position.
    s = len(group)
    bg = background(group)
    base = Counter({x: s for x in bg})
    planted, oriented, drift = Counter(), Counter(), Counter()
    for x in bg:
        drift[x] = 3*sum((x >> v) & 1 for u, v in group) - s
        for u, v in group:
            planted[x | (1 << u) | (1 << v)] += 1
            oriented[(x & ~(1 << u)) | (1 << v)] += 1
    assert sum(drift.values()) == 0
    assert sum(z*z for z in drift.values()) == 2*s*3**s
    assert sum(planted.values()) == sum(base.values()) == s*3**s
    # Coefficients of each possible response. No scan or special output needed.
    assert set(oriented) <= set(bg)
    for x in bg:
        assert oriented[x] - base[x] == drift[x]
    return base, planted


def laws(classes):
    level = max(map(len, classes))
    result = [Counter(), Counter()]
    for group in classes:
        for out, dist in zip(result, accounting(group)):
            for x, count in dist.items():
                out[x] += count * 3**(level-len(group))
    assert set(result[0]).isdisjoint(result[1])
    assert all(sum(d.values()) == sum(map(len, classes))*3**level for d in result)
    return result


def cuts(classes, edges, n, degree):
    # The tiny cycle tests exact accounting. At block size two charge the
    # actual internal count. The asymptotic expansion estimate is separate.
    totals = Counter()
    examples = 0
    for order in permutations(range(n)):
        pos = {v: i for i, v in enumerate(order)}
        oriented = [tuple(tuple(sorted(e, key=pos.get)) for e in group) for group in classes]
        for original, timed in zip(classes, oriented):
            assert accounting(original) == accounting(timed)
        for block, repeat in [(1, None), (2, None), (2, order[0])]:
            groups = defaultdict(list)
            bad = internal = 0
            for c, pairs in enumerate(oriented):
                for u, v in pairs:
                    same = pos[u]//block == pos[v]//block
                    internal += same
                    if same or repeat in (u, v):
                        bad += 1
                    else:
                        end = (1+pos[u]//block)*block
                        groups[c, end].append((u, v))
            assert bad <= internal + degree*(repeat is not None)
            assert len(groups) <= len(classes)*(n//block)
            assert bad+sum(map(len, groups.values())) == len(edges)
            for (_, end), pairs in groups.items():
                # Any extra probe of repeat is placed at the end.
                assert all(pos[u] < end <= pos[v] and repeat not in (u, v)
                           for u, v in pairs)
                examples += (len(pairs) > 1)
            totals[block, repeat is not None, internal] += 1
    assert examples and sum(totals.values()) == 3*40320
    print('block size, repeat, internal edges', dict(sorted(totals.items())))
    print('groups with multiple pairs', examples)


def addresses(graph, distributions, n):
    assert all(independence(graph, x) == (j == 0)
               for j, dist in enumerate(distributions) for x in dist)
    total = 0
    for cap in (2, 3):
        for r, row in enumerate(ROWS):
            if cap == 2 and r in THROUGH:
                continue
            origin, _, labels, _ = graph.sample(r, 0, 0, cap)
            flips = [graph.sample(r, 1 << i, 0, cap)[0] ^ origin for i in range(n)]
            assert len(set(flips)) == n and all(t.bit_count() == 1 for t in flips)
            for j, dist in enumerate(distributions):
                for x in dist:
                    word, full, obs, valid = graph.sample(r, x, 0, cap)
                    assert valid and full == ((j == 0) ^ (r in NEGATIVE))
                    assert obs ^ labels == (row if j else 0)
                    assert word ^ origin == sum(f for i, f in enumerate(flips) if x >> i & 1)
                    total += 1
    print('true addresses over both support sets', total)


if __name__ == '__main__':
    core = [(i, 4+j) for i in range(4) for j in (i, (i+1) % 4)] * 2
    assert set(Counter(i for e in core for i in e).values()) == {4}
    classes = colour(core, 4)
    fixed = laws(classes)
    print('class sizes', list(map(len, classes)), 'support sizes', list(map(len, fixed)))
    addresses(Products(10, core + [(8, i) for i in range(4, 8)]), fixed, 8)
    cuts(classes, core, 8, 4)
