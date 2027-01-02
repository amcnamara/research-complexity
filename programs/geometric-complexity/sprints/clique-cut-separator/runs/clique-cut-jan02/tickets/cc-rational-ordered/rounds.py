"""Exact tests of the completion and list construction in rounds.md."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from controls import moments  # noqa: E402


def all_choices(items, l):
    return [frozenset(x) for x in combinations(sorted(items), l)]


def update(law, regions):
    out = defaultdict(Q)
    for old, w in law.items():
        choices = [all_choices(r-old, l) for r, l in regions]
        for lists in product(*choices):
            rate = w
            for opts in choices:
                rate /= len(opts)
            out[old.union(*lists)] += rate
    return dict(out)


def miss(h, z, subset):
    if len(subset) == 1:
        return 1-h[subset[0]]
    i, j = subset
    return 1-h[i]-h[j]+z[i, j]


def ratio(subset, regions):
    q = Q(1)
    for r, u, l in regions:
        for j in range(len(r.intersection(subset))):
            q *= Q(len(r)-u-l-j, len(r)-u-j)
    return q


def inverse(n, law, regions):
    old = moments(law, n)
    layout = []
    for r, l in regions:
        counts = {len(r & x) for x in law}
        assert len(counts) == 1 and max(counts) <= l and len(r) >= 4*l
        layout.append((r, max(counts), l))
    new = update(law, regions)
    newmom = moments(new, n)
    checks = 0
    for d in (1, 2):
        for pair in combinations(range(n), d):
            assert miss(*newmom, pair)/ratio(pair, layout) == miss(*old, pair)
            checks += 1
    return new, checks


def coupled_groups():
    # One old label per group. All three depend on a common hidden sign.
    regions = [frozenset(range(4*i, 4*i+4)) for i in range(3)]
    old = {frozenset(min(g)+j for g in regions): Q(1, 2) for j in range(2)}
    true, checked = inverse(12, old, [(g, 1) for g in regions])
    pools = [all_choices(g, 2) for g in regions]
    # Two independent uniforms modulo 6 and their sum.
    mix = defaultdict(Q)
    for i, j in product(range(6), repeat=2):
        selected = [sets[p] for sets, p in zip(pools, (i, j, (i+j) % 6))]
        comp = update(old, [(g, 1) for g in selected])
        support = set.union(set().union(*old), *selected)
        h, _ = moments(comp, 12)
        assert support == {i for i, x in enumerate(h) if x}
        assert min(h[i] for i in support) >= Q(1, 2)
        for a, w in comp.items():
            mix[a] += w/36
    assert moments(mix, 12) == moments(true, 12)
    assert mix != true
    return checked, len(mix), len(true)


def nested():
    law = {frozenset({i}): Q(1, 2) for i in (0, 1)}
    law, first = inverse(9, law, [(frozenset(range(4)), 1)])
    law, second = inverse(9, law, [(frozenset(range(9)), 2)])
    h, _ = moments(law, 9)
    assert sum(h) == 4
    return first+second, len(law)


def rare():
    for b in (2, 3, 5, 8):
        for r in range(64*b, 1280*b):
            s = r//(32*b)
            l = s-s//2
            assert Q(l, r-s//2) >= Q(1, 128*b)
    return sum(1216*b for b in (2, 3, 5, 8))


def cycle():
    n, s = 16, 5
    layer = frozenset(range(n))
    law = {frozenset({i, (i+1) % n}): Q(1, n) for i in layer}
    completed, cells = inverse(n, law, [(layer, s-2)])
    uniform = Q(1, comb(n, s))
    mixed = {a: (completed.get(a, Q())+uniform)/2 for a in all_choices(layer, s)}
    h, z = moments(mixed, n)
    assert set(h) == {Q(s, n)} and len(set(z.values())) == 2
    # Extrema identify the cycle without tie decisions. All pairs could
    # have been offered as seeds before the completion.
    assert {frozenset(e) for e, value in z.items() if value == max(z.values())} == set(law)
    return cells


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Dependent old labels, readings and two support sizes", coupled_groups())
    print("Nested readings and mask count", nested())
    print("Rare floor checks", rare())
    print("Perturbed cycle inversion readings", cycle())
