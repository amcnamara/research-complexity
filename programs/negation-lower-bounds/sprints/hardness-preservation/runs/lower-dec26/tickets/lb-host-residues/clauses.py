"""Exhaustive prefix tests for overlapping local count clauses under biased bits."""

from collections import Counter, defaultdict
from itertools import product

U = tuple(range(5))
ALL = tuple(product((0, 1), repeat=len(U)))


def value(term, x):
    support, accepts = term
    return sum(x[i] for i in support) in accepts


def possible(term, seen):
    support, accepts = term
    lower = sum(seen.get(i, 0) for i in support)
    upper = lower + sum(i not in seen for i in support)
    return any(lower <= v <= upper for v in accepts)


def evaluate(atoms, x):
    seen = {}
    for a in atoms:
        if not possible(a, seen):
            continue
        seen.update((i, x[i]) for i in a[0] if i not in seen)
        if value(a, x):
            return True, tuple(seen)
    return False, tuple(seen)


def test(atoms, stats):
    paths = {}
    for x in ALL:
        ok, walked = evaluate(atoms, x)
        assert ok == any(value(t, x) for t in atoms)
        assert len(set(walked)) == len(walked)
        paths[x] = walked
    for W in (2, 3, 4):
        # Truncate with answer false, enumerate the literal clauses of false paths.
        false_paths = set()
        for x, walk in paths.items():
            if len(walk) > W or not evaluate(atoms, x)[0]:
                false_paths.add(tuple((i, x[i]) for i in walk[:W]))
        for x in ALL:
            truncated = all(any(x[i] != bit for i, bit in path) for path in false_paths)
            assert truncated == (len(paths[x]) <= W and evaluate(atoms, x)[0])
            stats['truncations'] += 1
        for z in ALL:
            live = {i for i in U if z[i]}
            fixed = set(U) - live
            groups = defaultdict(list)
            for x in ALL:
                groups[tuple(x[i] for i in sorted(fixed))].append(x)
            for xs in groups.values():
                expected = {x: evaluate(atoms, x)[0] for x in xs}
                for s in range(1, W+1):
                    hits = [x for x in xs if len(set(paths[x][:W]) & live) >= s]
                    long = [x for x in xs if len(paths[x]) > W]
                    if hits or long:
                        # First bad prefix must appear on a cylinder of live
                        # mass at least min(rho, 1-rho)^s for both biases.
                        event = hits if hits else long
                        stats['live prefixes' if hits else 'long only'] += 1
                        for one in (1, 3):
                            num = sum(one**k * (4-one)**(len(live)-k)
                                      for x in event for k in [sum(x[i] for i in live)])
                            assert num * 4**s >= 4**len(live)
                            stats['mass inequalities'] += 1
                    else:
                        # Only false paths compatible with the exterior matter.
                        for path in false_paths:
                            if all(i in live or xs[0][i] == bit for i, bit in path):
                                assert sum(i in live for i, _ in path) < s
                                stats['compatible false paths'] += 1
                        for x in xs:
                            assert expected[x] == all(any(x[i] != bit for i, bit in path)
                                                      for path in false_paths)
                        stats['good restrictions'] += 1


def main():
    supports = ((0, 1, 2), (2, 3), (1, 3, 4), (0, 4), (2,), (0, 1, 4))
    modes = ((0,), (1,), (0, 2), (1, 3), (2,), (3,))
    catalogue = tuple(zip(supports, modes, strict=True))
    stats = Counter()
    for i, j in product(range(len(catalogue)), repeat=2):
        test((catalogue[i], catalogue[j], catalogue[(i+j+1) % len(catalogue)]), stats)
    assert len(stats) == 6 and min(stats.values()) > 0
    print('overlapping clauses', len(catalogue)**2, dict(stats))


if __name__ == '__main__':
    main()
