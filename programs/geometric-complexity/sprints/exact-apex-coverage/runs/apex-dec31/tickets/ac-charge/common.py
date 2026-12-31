"""Only the maps on prices. Compare all orders before and after a perturbation."""

from collections import defaultdict
from random import Random

from collapse import collapse, price
from suppliers import Physical
from transport import fields, tuples


def controls(k, family):
    net = Physical()
    scales = {}
    for group in family:
        h = frozenset([min(group)])
        costs = []
        for s in fields(k):
            if not s.intersection(group) or s == h:
                continue
            if len(s) == 1:
                costs.append((s, h))
            elif s.issubset(group):
                costs.append((net.add(s, net.add(h, h)), "zero"))
            else:
                costs.append((s, "zero"))
        # |u-v| = 2 max(u,v) - u - v
        high = net.total(net.times(2, net.join(u, v)) for u, v in costs)
        low = net.total(net.add(u, v) for u, v in costs)
        scales[group] = net.join(net.add(h, low), high)
    return net, scales


def apply_map(k, net, scales, a, y):
    table = net.evaluate(y)
    gaps = {i: table[net.gates[i][1]]-table[net.gates[i][2]] for i in net.maxima}
    beta = {g: max(0, gaps[i]) for g, i in scales.items()}
    new = {s: y[s]-(1 if len(s) == 1 else -2)*sum(v for g, v in beta.items() if s.issubset(g))
           for s in fields(k)}
    return (a-sum(beta.values()), new), {i for i, v in gaps.items() if v}, beta


def run():
    k = 5
    index = defaultdict(list)
    for gs in tuples(set(range(k))):
        index[tuple(sorted(gs))].append(gs)
    rng = Random(113)
    steps = comparisons = positive = 0
    for family, orders in index.items():
        net, scales = controls(k, family)
        offset = {s: rng.randint(-5, 5) for s in fields(k)}
        reference = None
        for gs in orders:
            reached = set()
            for j, group in enumerate(gs):
                a, y = price(k, gs[:j+1])
                result, strict, _ = apply_map(k, net, scales, a, y)
                assert result == (0, dict.fromkeys(y, 0))
                assert strict == reached | {scales[group]}
                reached = strict
                steps += 1
            assert len(reached) == len(family)
            scale = 10**6
            pert = {s: scale*y[s]+offset[s] for s in y}
            fixed, strict, _ = apply_map(k, net, scales, scale*a+3, pert)
            universal = collapse(k, scale*a+3, pert)
            data = (fixed, universal, strict)
            if reference is not None:
                assert data == reference
                comparisons += 1
            reference = data
        for _ in range(3):
            # Includes coincident and very different positive weights.
            weights = {g: rng.choice([1, 1, 2, 17, 1776]) for g in family}
            y = {s: sum(v for g, v in weights.items() if s.issubset(g))*(1 if len(s) == 1 else -2)
                 for s in fields(k)}
            a = sum(weights.values())
            result, strict, beta = apply_map(k, net, scales, a, y)
            assert result == (0, dict.fromkeys(y, 0))
            assert beta == weights and strict == set(scales.values())
            pert = {s: scale*y[s]+offset[s] for s in y}
            assert apply_map(k, net, scales, scale*a+3, pert)[0] == reference[0]
            positive += 1
    print("families, orders, truncations, order matches, positive weights",
          len(index), sum(map(len, index.values())), steps, comparisons, positive)


if __name__ == "__main__":
    run()
