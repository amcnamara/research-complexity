"""Cross-sum, private allocation, and matching controls for small games."""

from itertools import product
from math import sqrt


def records(tag, leaves):
    # Controls have one primitive per bit. The first bit and the second bit
    # can be different functions of the same data after substitution.
    return ("public", tag, leaves)


def sizes(tree):
    if isinstance(tree, int):
        return 0, 0, 0, 0
    gate, _, children = tree
    costs, depths, sizes_, loads = zip(*(sizes(t) for t in children))
    if gate == "public":
        return 2+max(costs), 1+max(depths), 2+sum(sizes_), 2+max(loads)
    return (sum(costs), max(depths), sum(sizes_),
            sqrt(sum(t*t for t in loads)))


def response(tree, z):
    if isinstance(tree, int):
        return tree, {}
    gate, tag, sub = tree
    if gate == "public":
        a, b = z[tag], z[tag+1]
        val, out = response(sub[2*a+b], z)
        for i, bit in enumerate((a, b)):
            prefix = z[tag:tag+i]
            out[tag+i, prefix, bit if val else 1-bit] = 1.
        return val, out
    force = int(gate == "or")
    vals, vecs = zip(*(response(c, z) for c in sub))
    loads = [sizes(t)[-1] for t in sub]
    if not all(loads):
        j = loads.index(0)
        return (force, {}) if vals[j] == force else (vals[1-j], vecs[1-j])
    whole = sizes(tree)[-1]
    pick = force in vals
    targets = [vals.index(force)] if pick else [0, 1]
    out = {}
    for j in targets:
        scale = sqrt(whole/loads[j]) if pick else sqrt(loads[j]/whole)
        out.update({a: scale*t for a, t in vecs[j].items()})
    return (force if pick else 1-force), out


def audit(tree):
    s, r, d, w = sizes(tree)
    assert d <= 4**r*s and w*w <= 2*r*s+1e-9
    yes = []
    no = []
    for z in product((0, 1), repeat=d):
        val, vec = response(tree, z)
        assert sum(t*t for t in vec.values()) <= w+1e-9
        (yes if val else no).append((z, vec))
    for (x, u), (y, v) in product(yes, no):
        a = sum(u[t]*v[t] for t in u.keys() & v.keys() if x[t[0]] != y[t[0]])
        assert abs(a-1) < 1e-9
    return len(yes)*len(no)


def vectors():
    count = pairs = 0
    for left in product((0, 1), repeat=4):
        for right in product((0, 1), repeat=4):
            for g in ("or", "and"):
                pairs += audit((g, None, [records(0, left), records(2, right)]))
                count += 1
    for table in product((0, 1), repeat=4):
        for other in product((0, 1), repeat=3):
            for pos in range(4):
                children = list(other)
                children.insert(pos, records(2, table))
                pairs += audit(records(0, children))
                count += 1
    for g, h, constant in product(("and", "or"), ("and", "or"), (0, 1)):
        low = records(0, (0, 1, 1, 0))
        high = records(2, (1, records(4, (1, 0, 0, 1)), 1, 0))
        leaf = records(6, (0, 1, 0, 0))
        pairs += audit((g, None, [
            (h, None, [leaf, (g, None, [constant, low])]), high]))
        count += 1
    return count, pairs


def hall():
    # Arbitrary kept relations on three points per side with uniform laws.
    # Compare a maximum matching and a largest forbidden rectangle.
    from itertools import permutations
    count = 0
    for graph in product((0, 1), repeat=9):
        matched = max(sum(graph[3*i+j] for i, j in enumerate(perm))
                      for perm in permutations(range(3)))
        forced = max(sum(rows)-sum(any(rows[i] and graph[3*i+j] for i in range(3))
                                   for j in range(3))
                     for rows in product((0, 1), repeat=3))
        assert forced == 3-matched
        count += 1
    return count


if __name__ == "__main__":
    print("trees and unequal-output cross sums", vectors())
    print(hall(), "three-by-three relations")
