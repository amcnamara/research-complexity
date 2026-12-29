"""Finite falsification tests for the coupled decision. All examples are tiny."""
from itertools import combinations, product


def subsets(seq):
    seq = tuple(seq)
    for size in range(len(seq) + 1):
        yield from combinations(seq, size)


def xor_all(seq):
    value = 0
    for a in seq:
        value ^= a
    return value


def transfers():
    # Vertex 0 represents zero. Compute the reachable vector sums independently.
    basis = (0, 1, 2, 4, 8)
    colors = tuple(product(range(3), repeat=4))
    plans = []
    for c in colors:
        reps = tuple(0 if j == 0 else c.index(j) + 1 for j in c)
        valid = [x for x in range(16)
                 if not xor_all(c[i] for i in range(4) if x >> i & 1)]
        plans.append((reps, valid))
    graphs = checked = 0
    for edges in subsets(combinations(range(5), 2)):
        graphs += 1
        span = {0}
        reach = [{i} for i in range(5)]
        for a, b in edges:
            span |= {x ^ basis[a] ^ basis[b] for x in span}
            for i in reach[a] | reach[b]:
                reach[i] = reach[a] | reach[b]
        for i, j in combinations(range(5), 2):
            assert (j in reach[i]) == (basis[i] ^ basis[j] in span)
        for reps, valid in plans:
            free = sum(1 << i for i, j in enumerate(reps) if j in reach[i + 1])
            for x in valid:
                if x & ~free == 0:
                    checked += 1
                    assert x in span
    print("graphs, supported cancellations", graphs, checked)


def tables():
    # Bags {0,1}, {1,2}, {1,3}. Charge site 1 at the root only.
    relations = [set(s) for s in subsets(product(range(2), repeat=2))]
    for first, left, right in product(relations, repeat=3):
        direct = {a ^ b ^ c ^ d for a, b, c, d in product(range(2), repeat=4)
                  if (a, b) in first and (b, c) in left and (b, d) in right}
        root = set()
        for a, b in first:
            totals = {a ^ b}
            for child in (left, right):
                totals = {p ^ t for p in totals for u, t in child if u == b}
            root.update(totals)
        assert direct == root
    same = {(0, 0), (1, 1)}
    joint = {a ^ b for a, b in same}
    separate = {a ^ b for a, _ in same for _, b in same}
    assert 1 in separate and 1 not in joint
    print("overlapping bag tables, false unary total", len(relations) ** 3, 1)


def ring():
    # Enumerate coefficient supports, including non-singleton odd supports.
    def marginals(s):
        return xor_all(1 << a for a, _ in s), xor_all(1 << b for _, b in s)

    eq = ((0, 0), (1, 1))
    flip = ((0, 1), (1, 0))
    count = 0
    for n in range(3, 9):
        for at in range(n):
            for repaired in (False, True):
                menus = [eq] * n
                menus[at] = flip + (((0, 0),) if repaired else ())
                possible = []
                for menu in menus:
                    possible.append({marginals(s) for s in subsets(menu) if len(s) % 2})
                    # Symbol 2 witnesses nonmobility even for the repaired menu.
                    assert all(not ((l | r) & 4) for l, r in map(marginals, subsets(menu)))
                assert sum(map(len, menus)) == 2 * n + repaired
                def works(mask):
                    return any(all(i not in mask or (i + 1) % n not in mask or
                                   path[i][1] == path[(i + 1) % n][0] for i in range(n))
                               for path in product(*possible))
                for mask in subsets(range(n)):
                    assert works(mask) == (repaired or len(mask) < n)
                    count += 1
    print("ring subtests", count)


def scores():
    count = 0
    for n in range(4, 81):
        for width in range(2, n):
            positions = list(range(1, n + 1, width))
            if len(positions) < 2:
                continue
            k = (n // width).bit_length()
            for extra in (0, 1, 4):
                step = 1 << extra
                size = 1 << (k + extra + 2)
                def word(h):
                    return size // 4 + step * (h // width)
                words = list(map(word, positions))
                for h in positions[1:]:
                    assert word(h - 1) == word(h)
                    assert word(h - width) == max(x for x in words if x < word(h - 1))
                for j in range(k + extra + 3):
                    slots = {}
                    for x in words:
                        prefix = (x << j) // size
                        slots[prefix] = slots.get(prefix, 0) + 1
                    assert max(slots.values()) * (1 << j) <= (1 << j) + (4 << k)
                for m in range(1, len(positions)):
                    j = 2 + k - (m.bit_length() - 1)
                    bins = {}
                    for i, x in enumerate(words):
                        bins.setdefault((x << j) // size, []).append(i)
                    chosen = max(bins.values(), key=len)
                    assert chosen[-1] - chosen[0] + 1 == len(chosen) <= m
                    assert len(chosen) * (1 << (j - 2)) >= len(positions)
                    count += 1
    print("residue and prefix selections", count)


if __name__ == "__main__":
    transfers()
    tables()
    ring()
    scores()
