"""Check the cell code and the stable-direction count on finite data."""
from collections import Counter
from itertools import product
from math import log2

from selection import Check, guesses, toggle


def entropy(events):
    counts = Counter(events)
    n = sum(counts.values())
    return sum(v*log2(n/v) for v in counts.values())/n


def cells(words, response):
    # Only the four-bit truth tables of the finite check are used.
    # Split mixed cells by the first unfixed variable.
    groups = [words]
    for j in range(len(words[0])):
        children = []
        for group in groups:
            if len({response[x] for x in group}) == 1:
                children.append(group)
            else:
                children.extend([[x for x in group if x[j] == v] for v in (0, 1)])
        groups = children
    assert Counter(x for group in groups for x in group) == Counter(words)
    return groups


def audit(mode, n=4):
    g = Check(n)
    menu = guesses(n, mode)
    words = list(product((0, 1), repeat=n))
    selected = {x: next(a for a in menu if x[:len(a)] == a) for x in words}
    examples = predicates = stable = free_bits = in_cells = 0
    for cap in (1, 2, n):
        marks = sorted(g.cuts([g.root], cap))
        paths = g.paths(marks)
        charged = Counter()
        for shift in range(n):
            def record(x, a):
                _, inst = g.matched(x, shift, a)
                return tuple(inst[k] for k in marks)
            reports = {x: (a, record(x, a)) for x, a in selected.items()}
            encoded = {}
            point_free = partitions = 0
            for a, r in set(reports.values()):
                table = {x: record(x, a) == r for x in words}
                groups = cells(words, table)
                partitions = max(partitions, len(groups))
                predicates += 1
                for k, group in enumerate(groups):
                    assert len({table[x] for x in group}) == 1
                    live = [j for j in range(n) if len({x[j] for x in group}) > 1]
                    assert len(group) == 1 << len(live)
                    in_cells += 1
                    for x in group:
                        if reports[x] != (a, r):
                            continue
                        free = tuple(x[j] for j in live)
                        key = a, r, k, free
                        assert key not in encoded
                        encoded[key] = x
                        examples += 1
                        point_free += len(free)
                        left, ka = g.matched(x, shift, a)
                        y = x[shift:]+x[:shift]
                        for j in range(n):
                            xx = toggle(x, j)
                            if not table[xx]:
                                assert j not in live
                                continue
                            stable += 1
                            i = (j-shift) % n
                            middle, _ = g.inputs(xx, y, shift, a)
                            right, _ = g.matched(xx, shift, a)
                            h = next(h for h in marks if left[h] != middle[h])
                            src = g.gates[h][1]
                            v = abs(src[ka[h]-1]) if ka[h] else next(
                                abs(w) for w in src if left[abs(w)] != middle[abs(w)])
                            first = next(t for t in paths[v] if left[t] != middle[t])
                            second = next(t for t in paths[v] if middle[t] != right[t])
                            assert first == j+1 or j+1 in map(abs, g.gates[first][1])
                            assert second == n+i+1 or n+i+1 in map(abs, g.gates[second][1])
                            charged[v, first, second] += 1
            assert len(encoded) == len(words)
            free_bits += point_free
            assert entropy(reports.values())+log2(partitions)+point_free/len(words) >= n-1e-10
        assert all(hits <= 16*(1 << n) for hits in charged.values())
        assert len(charged) <= sum(len(v)**2 for v in paths.values())
    assert free_bits <= stable
    print(mode, examples, "codes", predicates, "predicates", in_cells,
          "cells", free_bits, "free", stable, "stable")
    g.inputs.cache_clear()


if __name__ == "__main__":
    for tag in ("none", "first", "full"):
        audit(tag)
