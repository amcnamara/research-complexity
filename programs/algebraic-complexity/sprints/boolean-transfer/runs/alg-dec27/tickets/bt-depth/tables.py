"""Small private-table checks for (8). Python standard library only."""
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations, product
from math import comb, prod


def moment_control():
    m, q = 4, 8
    trials = 0
    for w in range(1, 9):
        for labels in (lambda i, j: (q*i+j)//w, lambda i, j: (m*j+i)//w):
            counts = Counter(labels(i, j) for i in range(m) for j in range(q))
            pairs = sum(comb(b, 2) for b in counts.values())
            assert max(counts.values()) <= w
            total = even = 0
            for a in product(range(q), repeat=m):
                selected = tuple(labels(i, j) for i, j in enumerate(a))
                total += 2 ** (m-len(set(selected)))
                # Independently count even subsets of size 0, 2 and 4.
                even += 1 + sum(x == y for x, y in combinations(selected, 2))
                even += all(v % 2 == 0 for v in Counter(selected).values())
            assert total == even
            assert Q(total, q**m) <= 1 + Q(pairs, q*q) + Q(comb(pairs, 2), q**4)
            trials += q**m
    print("private occupancy samples", trials)


# Shifted count on K4. A role holds 4 binary address bits and 16 data bits.
vertices = range(4)
edges = tuple(combinations(vertices, 2))
roles = frozenset(range(len(edges)))
inc = [frozenset(i for i, e in enumerate(edges) if v in e) for v in vertices]
charge = (-1, 1, 1, 1)
r, q, b = 4, 16, 2


def outer_products():
    """Terms before expansion of the separate groups."""
    cut, sign = frozenset(), 1
    for v in vertices:
        left = sorted(cut - inc[v])
        groups = [tuple(left[i:i+b]) for i in range(0, len(left), b)]
        for pattern in product((-1, 1), repeat=len(inc[v])):
            if prod(pattern) == charge[v]:
                continue
            star = tuple(sorted(inc[v]))
            fixed = dict(zip(star, pattern))
            fixed_sign = sign * prod(fixed[i] for i in cut & inc[v])
            for parity in product((-1, 1), repeat=len(groups)):
                factors = [(star, [pattern])]
                for group, value in zip(groups, parity):
                    factors.append((group, [x for x in product((-1, 1), repeat=len(group))
                                            if prod(x) == value]))
                padding = roles - inc[v] - cut
                assert sum(len(g) for g, _ in factors) + len(padding) == len(roles)
                assert padding.union(*(set(g) for g, _ in factors)) == roles
                yield fixed_sign * prod(parity), factors, padding
        cut = cut ^ inc[v]
        sign *= charge[v]


def list_products(group, accept):
    # Index listed products by the raw address bits they pin.
    listed = {}
    for locs in product(range(q), repeat=len(group)):
        guards = tuple((a >> j) & 1 for a in locs for j in range(r))
        assert guards not in listed
        listed[guards] = [tuple(zip(group, locs, signs)) for signs in accept]
    return listed


def grouped_control():
    terms = list(outer_products())
    compiled = {}
    leaves = 0
    for _, factors, padding in terms:
        leaves += len(padding) * (q+r)*2
        for group, accept in factors:
            key = group, tuple(accept)
            if key not in compiled:
                listed = list_products(group, accept)
                assert sum(map(len, listed.values())) <= (2*q)**len(group)
                compiled[key] = listed
            # Count as separate occurrences, including unused unaries.
            leaves += q**len(group) * len(accept) * len(group) * (r + 1 + 2*(q-1))
    k = len(edges)*(r+q)
    assert leaves <= 2*k*4*2**(2+3)*(2*q)**3
    trials = 0
    for word in product((-1, 1), repeat=6):
        count = sum(prod(word[i] for i in star) != c for star, c in zip(inc, charge))
        for salt in range(3):
            addr = [(salt*i+salt) % q for i in range(6)]
            data = [[word[i] if j == addr[i] else (-1)**(salt+j+i)
                     for j in range(q)] for i in range(6)]
            selected = Counter()
            for sign, factors, _ in terms:
                value = 1
                for group, accept in factors:
                    guards = tuple((addr[i] >> j) & 1 for i in group for j in range(r))
                    active = compiled[group, tuple(accept)][guards]
                    value *= sum(all(data[i][a] == z for i, a, z in pins)
                                 for pins in active)
                selected[sign] += value
            # Identity for every shift by comparing constant and linear parts.
            assert sum(selected.values()) == count
            assert selected[1] - selected[-1] == 1
            trials += 1
    print("private formula", len(terms), "outer terms", leaves, "leaves",
          trials, "words (both coefficients)")


if __name__ == "__main__":
    moment_control()
    grouped_control()
