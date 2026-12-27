"""Check shared suffixes, two-stage normalization, and the copy distinction."""
from fractions import Fraction as F
from itertools import combinations, product

from costs import proofs
from overlap import rank
from replay import GATES, N, circuit, systems, values


def suffix_table(proof, root, q):
    def walk(v, path):
        path += (v,)
        if len(path) == q + 1 or (v < 2 * N and path[0] == root):
            if v < 2 * N:
                yield path
            return
        for child in proof[v]:
            yield from walk(child, path)
    return {p for start in proof for p in walk(start, ())}


def suffixes():
    root = circuit("five")
    rows, cols = systems("five", 4, 1)
    positives = [proofs(values(x), root, True)[0][0] for x in rows]
    negatives = [proofs(values(y), root, False)[0][0] for y in cols if not values(y)[root]]
    result = []
    for q in range(10):
        left = [suffix_table(p, root, q) for p in positives]
        right = [suffix_table(p, root, q) for p in negatives]
        total = 0
        for p, a in zip(positives, left):
            for b, c in zip(negatives, right):
                d = {}
                for v in sorted(p.keys() & b.keys()):
                    if v < 2 * N:
                        d[v] = (0, v)
                    else:
                        shared, = set(p[v]) & set(b[v])
                        length, end = d[shared]
                        d[v] = length + 1, end
                hits = a & c
                assert hits and len(hits) == sum(size == q for size, _ in d.values()) + (d[root][0] < q)
                assert {h[-1] for h in hits} == {end for size, end in d.values()
                                               if size >= q} | {d[root][1]}
                total += len(hits)
        result.append(total)
    assert result[-1] == len(positives) * len(negatives)
    print("common suffixes", result, "pairs", result[-1])


def product_prediction():
    # Each of two labels has multiplicity given by one of two positive products.
    # Decompose the integer counts into rectangles to keep physical copies visible.
    n = 6
    axes = range(n)
    def factors(i, x, y):
        return [(x + 1) * (y + 1 + i), (n - x) * (n + 1 - y + i)]
    def count(i, x, y):
        return 0 if (x + y) % 3 == i else factors(i, x, y)[(x + 2*y + i) % 2]
    data = []
    for i in range(2):
        for x in axes:
            for z in range(1, max(count(i, x, y) for y in axes) + 1):
                data.append((i, x, {y for y in axes if count(i, x, y) >= z}))
    for x, y in product(axes, repeat=2):
        copies = [(i, b) for i, a, b in data if a == x and y in b]
        labels = {i for i, _ in copies}
        mass = F(0)
        for i, _ in copies:
            m = count(i, x, y)
            c, d = factors(i, x, y)
            first = F(1, c) + F(1, d) - F(m, c*d)
            assert first == F(1, m) and first > 0
            weight = first * F(3 - len(labels), 2)
            mass += weight
        assert mass == 1
    print("product predictions", len(data), "copies", n*n, "pairs")



def lists(left, right):
    """Pay one row/column list per label, ignoring duplicate matches."""
    cover = sorted(set().union(*left) & set().union(*right))
    rows = [set() for _ in left]
    cols = [set() for _ in right]
    a, b = len(rows), len(cols)
    for label in sorted({e[-1] for e in cover}):
        copies = [e for e in cover if e[-1] == label]
        charged, hits, weight = set(), set(), 0
        for e in copies:
            u = {i for i, v in enumerate(left) if e in v}
            w = {j for j, v in enumerate(right) if e in v}
            hits.update(product(u, w))
            u = {i for i in u if label not in rows[i]}
            w = {j for j in w if label not in cols[j]}
            fresh = set(product(u, w))
            assert not (charged & fresh)
            charged.update(fresh)
            if len(u) * b <= len(w) * a:
                for i in u:
                    rows[i].add(label)
                weight += F(len(u), a)
            else:
                for j in w:
                    cols[j].add(label)
                weight += F(len(w), b)
        assert weight**2 <= F(len(copies) * len(hits), a*b)
        assert all(label in rows[i] | cols[j] for i, j in hits)
    for i, j in product(range(a), range(b)):
        assert rows[i] | cols[j]
        assert {e[-1] for e in left[i] & right[j]} <= rows[i] | cols[j]
    return F(sum(map(len, rows)), a) + F(sum(map(len, cols)), b)


def subsets(items):
    return [frozenset(s) for k in range(len(items) + 1) for s in combinations(items, k)]


def selection():
    """The two-list selector includes a negative term on overlaps."""
    d, u = 4, 1
    ground = frozenset(range(5))
    choices = [p for p in subsets(ground) if len(p) <= u]
    tests = 0
    for s in subsets(ground):
        if len(s) > d:
            continue
        for p, q in product(choices, repeat=2):
            value = 0
            for a in subsets(s & p):
                for b in subsets(s & q):
                    union = a | b
                    c = sum((-1)**(len(union)-len(j)) for j in subsets(union)
                            if len(s) - len(j) > d - 2*u)
                    value += (-1)**len(a & b) * c
            assert value == int(len(s - (p | q)) > d - 2*u)
            tests += 1
    print("two-list identities", tests)

def guard_check():
    # Test (32) on the two disjoint triples, using two known positions.
    root = circuit("product")
    row_law, columns = systems("product", 2, 1)
    rows = tuple(row_law)
    bad = tuple(y for y in columns if not values(y)[root])
    k = 2
    family = list(combinations(range(N), k))
    patterns = tuple(product((-1, 1), repeat=k))
    def pattern(z, s):
        return tuple(z[i] for i in s)
    def pick(y):
        return next(s for s in family if all(y[i] for i in s))
    def transformed(z):
        answer = values(z)[root]
        return all(any(all(z[i] in (0, a) for i, a in zip(s, pattern_bits))
                       and answer for pattern_bits in patterns) for s in family)
    assert all(transformed(z) == values(z)[root] for z in product((-1, 0, 1), repeat=N))

    def accepting_labels(x):
        reached = proofs(values(x), root, True)[0][0]
        result = set()
        for s in family:
            a = pattern(x, s)
            result.update((s, a, "test", (i, v)) for i, v in zip(s, a))
            result.update((s, a, "copy", (g // 2, GATES[g][0])) for g in reached if g < 2*N)
        return result

    def rejecting_labels(y):
        s = pick(y)
        reached = proofs(values(y), root, False)[0][0]
        result = set()
        for a in patterns:
            if a == pattern(y, s):
                result.update((s, a, "copy", (g // 2, GATES[g][0])) for g in reached if g < 2*N)
            else:
                witness = next((i, v) for i, v in zip(s, a) if y[i] != v)
                result.add((s, a, "test", witness))
        return result

    left = [accepting_labels(x) for x in rows]
    right = [rejecting_labels(y) for y in bad]
    print("combined list expectation", lists(left, right))
    checks, copied, merged = 0, 0, 0
    for x, a in zip(rows, left):
        for y, b in zip(bad, right):
            s = pick(y)
            hits = a & b
            bare = {e[-1] for e in a} & {e[-1] for e in b}
            assert hits and {e[-1] for e in hits} <= bare
            assert all(x[i] == v == -y[i] for i, v in bare)
            if pattern(x, s) != pattern(y, s):
                assert len(hits) == 1
            copied += len(hits)
            merged += len(bare)
            checks += 1
    for y in bad:
        assert sum(pattern(x, pick(y)) == pattern(y, pick(y)) for x in rows)*2**k == len(rows)
    for x in rows:
        assert sum(pattern(x, pick(y)) == pattern(y, pick(y)) for y in columns)*2**k == len(columns)
    # Sum of rank-one incidence matrices counts separately reachable terminals.
    counts = [[len(a & b) for b in right] for a in left]
    assert rank(counts) > 0 and copied < merged
    print("guard pairs", checks, "mean copies", F(copied, checks), "mean merged", F(merged, checks))


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    selection()
    suffixes()
    product_prediction()
    guard_check()
