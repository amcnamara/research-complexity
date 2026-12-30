"""Fixed matching display. Check the full old projection, including hidden fibers."""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial
from random import Random


def placements(n):
    """Zero-based ports, with all rounding copies in group zero."""
    assert n >= 4
    r = n*(n-3)
    size = 4*((r+3)//4)
    groups = []
    start = 0
    for i in range(n):
        end = start+n-3+(size-r if i == 0 else 0)
        groups.append(tuple(range(start, end)))
        start = end
    assert start == size
    # Record each designated pair as (source row, other row, read edge).
    links = []
    cycle = set()
    for i, g in enumerate(groups):
        for b in g[:-1]:
            links.append((3*b+2, 3*(b+1)+1, None))
        j = (i+1) % n
        e = tuple(sorted((i, j)))
        cycle.add(e)
        links.append((3*g[-1]+2, 3*groups[j][0]+1, e))
    slots = list(map(iter, groups))
    for i, j in combinations(range(n), 2):
        if (i, j) not in cycle:
            links.append((3*next(slots[i]), 3*next(slots[j]), (i, j)))
    spare = [3*b for it in slots for b in it]
    assert len(spare) == size-r
    if spare:
        links.append((*spare, None))
    assert len(links) == 3*size//2
    assert sorted(row for a, b, _ in links for row in (a, b)) == list(range(3*size))
    assert sorted(e for a, b, e in links if e is not None) == list(combinations(range(n), 2))
    return groups, links


def paths(n):
    groups, links = placements(n)
    size = sum(map(len, groups))
    result = []
    # The successor's second port sees the predecessor's third flag, never
    # its product. Deleting the aggregate disconnects that predecessor bit.
    for a, b, _ in links:
        if a % 3 != 0:
            continue

        def half(i):
            pred = 3*((i-1) % size)+2
            return [('y', pred), ('e', pred, 3*i+1), ('y', 3*i+1),
                    ('x', i), ('y', 3*i)]
        result.append(half(a//3)+[('e', a, b)]+half(b//3)[::-1])
    entries = [v for chain in result for v in chain]
    expected = ([('y', j) for j in range(3*size)]+
                [('x', i) for i in range(size)]+[('e', a, b) for a, b, _ in links])
    assert sorted(entries) == sorted(expected)
    assert all(''.join(v[0] for v in chain) == 'yeyxyeyxyey' for chain in result)
    return result


def component():
    # Enumerate both the direct bit/flag product and the trellis language.
    flags = [(0, u, v) for u, v in product((0, 1), repeat=2)]+[(1, 0, 0)]
    direct = set()
    for (a, b, c), (d, e, f), (g, h, i) in product(flags, repeat=3):
        for x, w in product((0, 1), repeat=2):
            direct.add((b, a, c, x, e, d, f, w, h, g, i, c*x, x*e, f*w, w*h))
    transitions = (2, 3, 6, 7)
    generated = set()
    for word in product((0, 1), repeat=11):
        if any(word[j] and word[j+1] for j in range(10) if j not in transitions):
            continue
        generated.add(word+tuple(word[j]*word[j+1] for j in transitions))
    assert generated == direct and len(direct) == 500
    # Each matching uses the row for its source, one arc per selected
    # state, and diagonal edges exactly at all the other states.
    witnesses = set()
    for v in generated:
        path = ['s']+list(enumerate(v[:11]))+['t']
        edges = list(zip(path, path[1:]))+[((j, 1-a), (j, 1-a)) for j, a in enumerate(v[:11])]
        assert len({l for l, r in edges}) == len({r for l, r in edges}) == 23
        witnesses.add(frozenset(edges))
    assert len(witnesses) == 500 and len(set.union(*map(set, witnesses))) == 60
    rng = Random(1203)
    for price in [[0]*15, [0]*11+[-2, 1, 1, -2]] + [
            [rng.randint(-2, 2) for _ in range(15)] for _ in range(60)]:
        def arc(v):
            return sum(price[j]*a for j, a in enumerate(v[:11])) + sum(
                price[11+k] * v[j] * v[j+1] for k, j in enumerate(transitions))
        values = {v: sum(p*x for p, x in zip(price, v)) for v in direct}
        assert {v: arc(v) for v in generated} == values
    print("panel states, perfect matchings, edges, signed prices", len(direct), len(witnesses), 60, 62)


def fiber(z, forbidden, labels):
    def any_pairs(k):
        return sum(factorial(k)//(2**j*factorial(j)*factorial(k-2*j)) *
                   (labels-1)**(k-2*j) for j in range(k//2+1))
    return sum((-1)**i*comb(forbidden, i)*any_pairs(z-2*i) for i in range(forbidden+1))


def small_fibers():
    # Tiny row samples compare all raw records with the closed fiber count.
    rows = range(6)
    all_edges = tuple(combinations(rows, 2))
    mask = ((0, 1), (2, 3))
    for labels in (2, 3):
        count = Counter()
        for k in range(4):
            for matching in combinations(all_edges, k):
                used = {r for e in matching for r in e}
                if len(used) != 2*k:
                    continue
                free = [r for r in rows if r not in used]
                for exits in product(range(labels), repeat=len(free)):
                    displayed = tuple(e for e in matching if e in mask)
                    flags = tuple(r for r, label in zip(free, exits) if label == r % labels)
                    count[displayed, flags] += 1
        assert len(count) == 5**2*2**2
        for (displayed, flags), val in count.items():
            left = set(rows)-set(flags)-{r for e in displayed for r in e}
            bad = sum(set(pair) <= left for pair in mask)
            assert val == fiber(len(left), bad, labels)
        print("labels, displays, raw row records", labels, len(count), sum(count.values()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    for n in range(4, 65):
        paths(n)
    print("layouts through 64 inputs including both rounding cases")
    component()
    small_fibers()
