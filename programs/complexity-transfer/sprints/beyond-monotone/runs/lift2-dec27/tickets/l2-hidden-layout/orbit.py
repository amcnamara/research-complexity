"""Finite probes of the unlabelled route and one-bit gate-count argument."""
from functools import reduce
from operator import and_, or_
from itertools import product


def orbit():
    # Complete cube on a root, fork, two attached endpoints of a single edge.
    stars = [(0,), (0, 1, 2), (1, 3), (2, 3)]
    count = 1 << 18
    full = (1 << count) - 1
    truth = [(full // ((1 << (1 << j)) + 1)) << (1 << j) for j in range(18)]
    lists = [truth[:2], truth[2:10], truth[10:14], truth[14:18]]

    def project(s, a):
        return sum(((a >> e) & 1) << j for j, e in enumerate(s))

    def permute(p, flip):
        return [[row[b ^ project(s, flip)] for b in range(len(row))]
                for s, row in zip(stars, p)]

    positive = reduce(or_, (reduce(and_, (row[project(s, a)] for s, row in zip(stars, lists)))
                             for a in range(16)))
    nonempty = reduce(and_, (reduce(or_, row) for row in lists))
    negative = 0
    for slopes in range(16):
        for rhs in range(16):
            if not rhs.bit_count() % 2:
                continue
            valid = full
            for u, (s, row) in enumerate(zip(stars, lists)):
                for a, entry in enumerate(row):
                    if (a & project(s, slopes)).bit_count() % 2 != (rhs >> u) & 1:
                        valid &= ~entry
            negative |= valid
    assert not positive & negative

    def maps(p):
        fixed, old, both = [], [], []
        for i in (1, 2):
            reach = [0, 0]
            err = alert = p[0][0]
            for idx, port in enumerate(p[1]):
                a, b = idx & 1, (idx >> i) & 1
                reach[b] |= p[0][a] & port
                if a != b:
                    err |= port
                if a and not b:
                    alert |= port
            row = p[i + 1]
            for b in (0, 1):
                fixed.append(alert | row[1 + 2*b])
                old.append(err | row[2] | row[1 + 2*b])
                both.append((reach[0] & row[2*b]) | (reach[1] & row[1 + 2*b]))
        return fixed, old, both

    def success(bits):
        return (bits[0] & bits[2]) | (bits[1] & bits[3])

    baseline = maps(lists)[2]
    union = [0] * 4
    for flip in range(16):
        fixed, old, reach = maps(permute(lists, flip))
        for j in range(4):
            assert not (fixed[j] | reach[j]) & ~old[j]
            assert reach[j] == baseline[j ^ (flip >> 3)]
        assert not positive & ~(success(fixed) & success(reach))
        assert not (full ^ success(old)) & ~negative
        z = (full ^ success(old)) & nonempty  # radius zero at this size
        for i, take in enumerate([flip == 0, flip in (0, 7), flip < 8, True]):
            if take:
                union[i] |= z
    assert all(not a & ~b for a, b in zip(union, union[1:]))
    assert not union[-1] & success(baseline)
    for x in range(16):
        word = sum(1 << i for i in (1, 2, 9, 10, 14))
        word |= sum(((x >> j) & 1) << i for j, i in enumerate((11, 13, 15, 17)))
        assert sum(((val >> word) & 1) << j for j, val in enumerate(baseline)) == x
    print("words", count, "flips", 16, "round trips", 16,
          "orbit sizes", [a.bit_count() for a in union],
          "false rejections outside V", (full & ~success(baseline) & ~negative).bit_count())


def sensitivity():
    # Four-regular square of a 12-cycle. Consecutive path through the fork at 6.
    v = 12
    graph = {tuple(sorted((i, (i+d) % v))) for d in (1, 2) for i in range(v)}
    tree = [(i, i+1) for i in range(6)] + [(6, 7), (6, 8), (7, 9), (8, 10)]
    source = [(9, 10)]
    leaves = (9, 10)
    assert set(tree + source) <= graph
    edges = tree + source + sorted(graph.difference(tree + source))
    incidence = [sum(1 << j for j, e in enumerate(edges) if i in e) for i in range(v)]
    assert all(mask.bit_count() == 4 for mask in incidence)
    flag = (1 << len(tree)) - 1
    live = (1 << (len(tree) + 1)) - 1
    options = [{a & mask for a in range(live+1)} for mask in incidence]
    counted = set()
    for missing, flip in product(leaves, (0, flag)):
        def allows(i, a):
            x = (a ^ flip) & incidence[i]
            m = incidence[i] & flag
            if i == 0:
                return x & m == m
            if i in leaves:
                return i != missing or not x
            return x & m in (0, m)

        pivots = set()
        for a in range(live+1):
            bad = [i for i in range(v) if not allows(i, a)]
            assert bad
            if len(bad) == 1:
                i, = bad
                pivots.add((i, a & incidence[i]))
        for i, row in enumerate(options):
            used = incidence[i] & flag
            for local in row:
                need = (i < 9 and (i == 0 or (local & used) not in (0, used)))
                need |= i in leaves and not local & used
                if need and (i, local) in pivots:
                    # Unused addresses are independent and free at both ends.
                    spare = [j for j in range(len(edges)) if (incidence[i] & ~live) >> j & 1]
                    for b in range(1 << len(spare)):
                        counted.add((i, local | sum(((b >> j) & 1) << k for j, k in enumerate(spare))))
    n, L = 9, 2
    assert len(counted) == 16 + 7*8 + 12 + 2*8
    assert len(counted) >= 8*n + 11*L + 5
    assert len(counted) - 2*L - 1 - (4*n + 12*L - 1) >= 4*n - 3*L + 5
    print("four-regular vertices", v, "negatives", 2*L, "sensitive fixed inputs", len(counted))
    for d in (1, 2, 3):
        total = sum(any(bits[0] != b for b in bits[1:d+1])
                    for bits in product(range(2), repeat=4))
        assert total == (8, 12, 14)[d-1] and total >= 8 + 3*(d-1)


if __name__ == "__main__":
    orbit()
    sensitivity()
