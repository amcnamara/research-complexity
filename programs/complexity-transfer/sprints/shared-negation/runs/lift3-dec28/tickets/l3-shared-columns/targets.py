"""Small controls for the joint shifted-target construction."""

from itertools import combinations, product
from math import comb


def all_sums(vectors):
    values = {0}
    for item in vectors:
        values |= {s ^ item for s in values}
    return values


def tiny_queries():
    # Triangle of groups with crossing edge coordinates 0, 1, 2.
    incidence = (3, 6, 5)
    menus = [tuple(z for z in range(8) if z & row == z) for row in incidence]
    label = {(i, z): (8 << i) | z for i in range(3) for z in menus[i]}
    tau = 56
    assert len(all_sums(label.values())) == 64
    patterns = empty = distinct = evaluations = 0
    for flags in product(range(16), repeat=3):
        lists = [{z for j, z in enumerate(menus[i]) if flags[i] >> j & 1}
                 for i in range(3)]
        live = all(lists)
        enabled = {(i, z) for i in range(3) for z in lists[i] if live}
        space = all_sums(label[col] for col in enabled)
        patterns += 1
        empty += not live
        # Three distinct points already span the entire affine plane.
        hull = [set(menus[i]) if len(row) >= 3 else row for i, row in enumerate(lists)]

        def compatible(choices):
            return any(all(x & incidence[i] in choices[i] for i in range(3))
                       for x in range(8))

        assert compatible(hull) == (tau in space)
        answers = {}
        for (i, z), u in label.items():
            modified = hull.copy()
            modified[i] = {z ^ a ^ b for a, b in product(hull[i], repeat=2)}
            assert len(modified[i]) == len(hull[i])
            answers[i, z] = live and compatible(modified)
            assert answers[i, z] == (tau ^ u in space)
            evaluations += 1
        for i in range(3):
            assert any(answers[t] for t in enabled if t[0] == i) == (tau in space)
        distinct += len(set(answers.values())) > 1
    assert distinct
    return patterns, empty, evaluations, distinct


def scores():
    def token(rank, t, good):
        # Leave only the required hit on a true input. On a false input
        # give every unmatched test the most favorable possible answer.
        return max([0] + [j + 1 for j in range(min(rank, t) + 1)
                          if (j == rank) == good])

    hits = misses = 0
    for gap in range(7):
        for ranks in product(range(3), repeat=gap+1):
            for protected in range(3):
                total = protected + sum(ranks)
                threshold = total + gap + 1
                assert protected + sum(token(r, total, True) for r in ranks) >= threshold
                hits += 1
                for surplus in range(min(total, gap) + 1):
                    t = total - surplus
                    assert protected + sum(token(r, t, False) for r in ranks) < t + gap + 1
                    misses += 1
    return hits, misses


def unions():
    # For each queried group, check the child unions available
    # after splitting a largest bin, including reuse of surviving nodes.
    checked = edges = 0
    for g in range(1, 7):
        for n in range(g+1, 15):
            bins = [frozenset(range(i, n, g+1)) for i in range(g+1)]
            nodes = {frozenset(range(n))}
            internal = 0
            while len(bins) < n:
                whole = max(bins, key=len)
                bins.remove(whole)
                mid = len(whole) // 2
                items = sorted(whole)
                bins += [frozenset(items[:mid]), frozenset(items[mid:])]
                fresh = set()
                for node in nodes:
                    if whole.isdisjoint(node):
                        fresh.add(node)
                        continue
                    inside = [b for b in bins if b <= node]
                    assert len(inside) == g+2
                    internal += 1
                    for i in node:
                        children = [node - b for b in inside if i not in b]
                        assert len(children) == g+1 and all(i in v for v in children)
                        fresh.update(children)
                        edges += len(children)
                nodes = {frozenset.union(*s) for s in combinations(bins, g+1)}
                assert fresh == nodes
            assert internal == comb(n-1, g+1)
            assert len(nodes) == comb(n, g+1)
            checked += 1
    return checked, edges


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("list triples, dead, evaluations, mixed answers", tiny_queries())
    print("required hits and misses", scores())
    print("hierarchies and child queries", unions())
