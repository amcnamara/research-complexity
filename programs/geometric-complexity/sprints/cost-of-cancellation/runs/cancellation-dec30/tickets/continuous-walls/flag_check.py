"""Integer checks on constant terminal labels, all ideals and several flags."""
from fractions import Fraction
from itertools import permutations, product


def rank(rows):
    basis = {}
    for row in rows:
        v = list(map(Fraction, row))
        for j in range(len(v)):
            x = v[j]
            if not x:
                continue
            if j not in basis:
                basis[j] = [y/x for y in v]
                break
            v = [a-x*b for a, b in zip(v, basis[j])]
    return len(basis)


def verify():
    p = 3
    first = (0, 1, 3, 4)
    vertices = range(2*p)
    edges = list(product(range(p), range(p, 2*p)))
    count = ideals = 0
    masks = {0: [], 1: []}
    for row in permutations(first):
        order = row+(2, 5)
        cost = 0
        for split, label in enumerate(order[:-1]):
            prefix = set(order[:split+1])
            previous = prefix-{label}
            response = []
            for edge in edges:
                early, late = sorted(edge, key=order.index)
                amounts = {early: 0, late: 2} if early in previous else {early: 1, late: 1}
                value = sum(v for a, v in amounts.items() if a in prefix)-2*set(edge).issubset(prefix)
                assert value == (early == label)
                cost += value
                response.append(value)
                count += 1
            if label in masks:
                masks[label].append(tuple(response[label*p:(label+1)*p]))
        assert cost == len(edges)
        runs = []
        for label in order:
            if not runs or (runs[-1][0] < p) != (label < p):
                runs.append([])
            runs[-1].append(label)
        for subset in product([0, 1], repeat=2*p):
            tight = all(subset[max(edge, key=order.index)] <= subset[min(edge, key=order.index)]
                        for edge in edges)
            run_form = any(all(subset[a] for group in runs[:i] for a in group)
                           and all(not subset[a] for group in runs[i+1:] for a in group)
                           for i in range(len(runs)))
            assert tight == run_form
            ideals += 1
    # The union of these 24 selectors has a deletion margin at every
    # nonreserved left label. Check the worst hyperplane by its generators.
    margins = []
    for rows in masks.values():
        assert rank(rows) == p
        margins.append(min(sum(rank([*pair, r]) > rank(pair) for r in rows)
                           for pair in product(set(rows), repeat=p-1)))
        # Independently count misses by integer determinants in 3D.
        def det(u, v, w):
            return sum(u[j]*(v[(j+1) % 3]*w[(j+2) % 3] -
                             v[(j+2) % 3]*w[(j+1) % 3]) for j in range(3))
        misses = [sum(det(u, v, w) != 0 for w in rows)
                  for u, v in product(set(rows), repeat=2)]
        assert margins[-1] == min(k for k in misses if k > 0)
    assert min(margins) >= len(rows)/32
    print("steps times edges", count, "ideal tests", ideals, "least misses", margins)


if __name__ == "__main__":
    verify()
