"""Read-once quotient and coefficient-row projection checks for rank.md."""
from itertools import combinations, product
from random import Random


def rank(vectors):
    basis = {}
    for w in vectors:
        while w:
            s = w.bit_length()
            if s not in basis:
                basis[s] = w
                break
            w ^= basis[s]
    return len(basis)


def has(vectors, target):
    return rank(vectors) == rank([*vectors, target])


def quotient():
    # Normalize the all-first transversal and target to coordinates.
    # Include ambient dimensions not necessarily used by this span.
    totals = []
    for a, dim in [(2, 5), (3, 5), (4, 5)]:
        u = 1 << a
        first = [1 << i for i in range(a)]
        tests = valid = 0
        for alt in product(range(1 << dim), repeat=a):
            tests += 1
            # Check necessary middle-layer conditions before the full layer.
            if any(not has(first+[alt[i]], u) or
                   has(first[:i]+first[i+1:]+[alt[i]], u) for i in range(a)):
                continue
            labels = first+list(alt)
            for S in combinations(range(2*a), a):
                yes = len({j % a for j in S}) < a
                if has([labels[j] for j in S], u) != yes:
                    break
            else:
                valid += 1
                assert all(alt[i] == u ^ first[i] for i in range(a))
                yes = list(alt[:a//2])+first[:(a+1)//2]
                assert rank(first) - rank(yes) == a//2-1
        assert valid == 1
        totals.append((a, tests, valid))
    print("free pairs, normalized systems, valid", totals)


def test_blocks():
    # Compute y0=z0, y1=z1, y2=z0+z1 in three disjoint copies.
    # Order of vertices per copy: free ends, equality branches,
    # parity equation and three permissions.
    links = [(0, 2), (1, 3), (2, 5), (3, 6), (2, 4), (3, 4), (4, 7)]
    L = 3
    edges = []
    tables = []
    for i in range(L):
        # Local *coefficient* rows. An equality of three bits uses two.
        tables += [[0], [0], [0, 3, 5], [0, 3, 5], [0, 7], [0], [0], [0]]
        for a, b in links:
            z = L*8+2*len(edges)//3
            edges += [(8*i+a, z), (z, z+1), (z+1, 8*i+b)]
    relays = len(edges)*2//3
    tables += [[0, 3] for _ in range(relays)]
    hole = len(tables)
    edges += [(hole, hole+1), (hole+2, hole+3)]
    tables += [[], [0, 1], [0], [0]]
    core = len(tables)
    need = [i for i in range(core) for _ in range(4-sum(i in e for e in edges))]
    n = len(need)
    edges += [(i, core+j) for j, i in enumerate(need)]
    edges += [(core+i, core+(i+1) % n) for i in range(n)]
    edges += [(core+i, core+i+n//2) for i in range(n//2)]
    tables += [[0] for _ in range(n)]
    v = len(tables)
    star = [[e for e, link in enumerate(edges) if i in link] for i in range(v)]
    assert all(len(ee) == 4 for ee in star)
    assert len(set(map(frozenset, edges))) == 2*v
    count = sum(map(len, tables))
    for i in [*range(8*L, hole), *range(core, v)]:
        for z in range(16):
            if count == 4*v or len(tables[i]) == 8:
                break
            if z not in tables[i] and (i >= core or z & 3 in (0, 3)):
                tables[i].append(z)
                count += 1
    assert count == 4*v
    rnd = Random(385)
    shift = [rnd.randrange(2) for _ in edges]

    def port(i, z):
        return int(i == v-1) + sum(
            1 << (1+2*e+((z >> j & 1) ^ shift[e]))
            for j, e in enumerate(star[i]))

    baseline = [port(i, z) for i, tab in enumerate(tables) for z in tab]
    # The constant rank is measured on the actual port columns,
    # independently of any assumed local presentation.
    C = rank(baseline)
    total = 0
    ranks = [rank([j+1 for j in range(3) if x >> j & 1]) for x in range(8)]
    for xs in product(range(8), repeat=L):
        cols = baseline+[port(8*i+5+j, 1) for i, x in enumerate(xs)
                         for j in range(3) if x >> j & 1]
        expected = C+sum(ranks[x] for x in xs)
        assert rank(cols) == expected and not has(cols, 1)
        assert rank(cols+[port(hole, 0)]) == expected+1
        assert has(cols+[port(hole, 0)], 1)
        total += 2
    print("order, constant rank, signed inputs", v, C, total)


def repeated():
    # One dummy edge with two copied permissions per cross pair.
    words = 0
    for t in (2, 4, 6, 8, 10):
        fixed = t*(3*t-1)//2
        edges = [(i, j) for i, j in combinations(range(2*t), 2) if i//2 != j//2]
        for subset in combinations(range(2*t), t):
            x = set(subset)
            pairs = {j//2 for j in x}
            live = len(pairs) + (len(pairs) < t)
            extra = sum(i in x or j in x for i, j in edges)
            assert live+extra == fixed + (len(pairs) < t)
            words += 1
    print("repeated-wire control, middle-layer words", words)


if __name__ == "__main__":
    quotient()
    test_blocks()
    repeated()
