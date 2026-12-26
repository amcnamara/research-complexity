"""Check useful entries, prefix preservation and the ordered tree injection."""

from collections import defaultdict
from itertools import chain, combinations, product
from random import Random


def trace(term, verts):
    return frozenset(e for e in term if e <= verts)


def subsets(items, bound):
    return [frozenset(s) for k in range(bound + 1) for s in combinations(items, k)]


def tree(terms):
    ends = [frozenset(chain.from_iterable(t)) for t in terms]

    def build(ids, core):
        groups = []
        used = set()
        for i in ids:
            petal = ends[i] - core
            if not petal:
                break
            if petal & used:
                continue
            used.update(petal)
            children = []
            for z in sorted(petal):
                extended = core | {z}
                parts = defaultdict(list)
                for j in ids:
                    if z in ends[j]:
                        parts[trace(terms[j], extended)].append(j)
                children.extend(build(js, extended) for js in parts.values())
            groups.append((petal, children))
        return ids, core, groups

    return build(list(range(len(terms))), frozenset())


def check(terms, cases):
    root = tree(terms)
    checks = stops = groups_skipped = 0
    for data, inputs in cases:
        projected = [trace(t, data) for t in terms]
        useful = {i for i, t in enumerate(projected)
                  if all(not s <= t for s in projected[:i])}
        actual = set()
        for x in inputs:
            first = kept = None
            for i, t in enumerate(projected):
                if t <= x:
                    if first is None:
                        first = i
                    if i in useful and kept is None:
                        kept = i
                assert first == kept
                checks += 1
            if first is not None:
                actual.add(first)
        assert actual == useful
        found = set()

        def visit(node):
            nonlocal groups_skipped
            ids, core, groups = node
            here = [i for i in ids if i in useful and trace(projected[i], core) == projected[i]]
            assert len(here) <= 1
            found.update(here)
            for j, (petal, children) in enumerate(groups):
                if not petal & data:
                    groups_skipped += len(groups) - j
                    break
                for child in children:
                    visit(child)

        visit(root)
        assert useful == found
        stops += len(found)
    return checks, stops, groups_skipped


def family(v, randomized):
    edges = [frozenset(e) for e in combinations(range(v), 2)]
    cases = []
    for data in combinations(range(v), v // 2):
        data = frozenset(data)
        live = trace(edges, data)
        cases.append((data, subsets(live, len(live))))
    if randomized:
        rng = Random(74873)
        terms = [t for t in subsets(edges, 4) if len(set(chain.from_iterable(t))) <= 4]
        lists = [rng.choices(terms, k=12) for _ in range(250)]
    else:
        lists = list(product(subsets(edges, 2), repeat=3))
    result = [0, 0, 0]
    for seq in lists:
        result = [a + b for a, b in zip(result, check(seq, cases))]
    return len(lists), len(lists) * len(cases), *result


if __name__ == "__main__":
    print("lists, restrictions, prefix comparisons, useful entries, groups skipped")
    print("four vertices", family(4, False))
    print("six vertices", family(6, True))
