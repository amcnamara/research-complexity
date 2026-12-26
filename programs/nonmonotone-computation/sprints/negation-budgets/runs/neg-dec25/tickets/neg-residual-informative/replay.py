"""Finite checks for the informative-reply argument. No external libraries."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, factorial


def subsets(seq):
    seq = tuple(seq)
    for k in range(len(seq)+1):
        for part in combinations(seq, k):
            yield frozenset(part)


def arcs(p):
    return frozenset(enumerate(p))


def guards(n):
    full = (1 << n)-1
    rows = [[i for i in range(n) if s >> i & 1] for s in range(full+1)]
    tests = [(len(rows[s]), s, b) for s in sorted(range(1, full+1), key=int.bit_count)
             for b in range(full+1) if not b & s and len(rows[b]) < len(rows[s])]
    matchings = [sum(1 << (n*i+j) for i, j in enumerate(p))
                 for p in permutations(range(n))]
    count = 0
    for board in range(1 << (n*n)):
        graph = [(board >> (n*i)) & full for i in range(n)]
        holes = sum(not (graph[i] >> i & 1) for i in range(n))
        matching = any(board & p == p for p in matchings)
        neighbors = [0]*(full+1)
        for s in range(1, full+1):
            neighbors[s] = neighbors[s & (s-1)] | graph[(s & -s).bit_length()-1]
        failed = n+1
        for size, s, b in tests:
            reached = s
            for _ in range(n):
                nxt = neighbors[reached] & ~b
                if nxt & s:
                    break
                reached |= nxt
            else:
                failed = size
                break
        if matching:
            assert failed == n+1
        else:
            assert failed <= holes
        count += n+1  # All thresholds are certified by the first failing size.
    return count


def pools():
    # An adaptive map on two disjoint two-by-two blocks. Either diagonal
    # present enables the other. The union of all enabled new edges can
    # use eight positions, but no single board is charged more than four.
    n = 4
    perms = [arcs(p) for p in permutations(range(n))]
    def query(x):
        y = set(x)
        for a in (0, 2):
            diag = {(a, a), (a+1, a+1)}
            cross = {(a+1, a), (a, a+1)}
            if diag <= x:
                y.update(cross)
            if cross <= x:
                y.update(diag)
        assert len(y - x) <= n
        return y
    changes = {p: max((s - p for s in perms if s <= query(p)), key=len)
               for p in perms}
    assert len(set.union(set(), *changes.values())) == 2*n
    count = 0
    for a, b in product(perms, repeat=2):
        e = changes[a] | changes[b]
        assert len(e) <= n + len(a & changes[b]) + len(b & changes[a])
        groups = defaultdict(list)
        for p in perms:
            groups[p & e, changes[p] - e].append(p)
        for group in groups.values():
            z = set.union(set(), *group)
            pool = set.union(set(), *(changes[p] for p in group))
            assert pool <= query(z) - z
            assert len(pool) <= n
            count += 1
    return count


def lengths(n):
    # Weak compositions of the gaps and the unmarked remainder.
    for j in range(1, n):
        hist = Counter()
        for p in permutations(range(n)):
            seq = []
            for i in range(j):
                v, gap = p[i], 0
                while v >= j:
                    v, gap = p[v], gap+1
                seq.append(gap)
            hist[tuple(seq)+(n-j-sum(seq),)] += 1
        assert len(hist) == comb(n, j)
        assert set(hist.values()) == {factorial(n-j)*factorial(j)}
    return n-1


def segments(n):
    # Mark any subset of the vertices where sigma cannot use the template
    # loop. Each stretch with an omitted pi arc must have a new departure.
    count = 0
    for p, s in product(permutations(range(n)), repeat=2):
        extras = {i for i in range(n) if s[i] not in (i, p[i])}
        for marks in subsets(i for i in range(n) if s[i] != i):
            paid = set()
            for i in marks:
                v = i
                stretch = set()
                while True:
                    stretch.add(v)
                    v = p[v]
                    if v in marks:
                        break
                assert not paid & stretch
                if any(p[a] != s[a] for a in stretch):
                    assert extras & stretch
                    paid.add(min(extras & stretch))
            count += 1
    return count


def prices(n):
    # Conditional price for prescribed paired sets. Symmetry fixes the pins
    # to the first l diagonal entries. Check every possible choice of shores.
    sets = list(subsets(range(n)))
    count = 0
    for l in range(n+1):
        pins = set(range(l))
        perms = [p for p in permutations(range(n)) if all(p[i] == i for i in pins)]
        for rows in sets:
            hist = Counter(frozenset(p[i] for i in rows) for p in perms)
            m = len(rows)
            for cols in sets:
                if len(cols) != m:
                    continue
                if pins & rows != pins & cols:
                    assert not hist[cols]
                else:
                    r = len(pins & rows)
                    assert hist[cols] == factorial(m-r)*factorial(n-m-l+r)
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    print("guard (board, threshold) tests", [guards(n) for n in range(1, 5)])
    print("nonempty pool groups", pools())
    print("weak composition histograms", lengths(8))
    print("segment triples", segments(5))
    print("conditional prices", prices(6))
