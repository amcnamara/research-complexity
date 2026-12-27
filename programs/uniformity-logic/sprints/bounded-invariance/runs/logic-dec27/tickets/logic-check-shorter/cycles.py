"""Adverse graph fixtures only. No formula input or graph search.

A position consists of a positive root and an isolated negative root in
the sparse presentation. Dense tests complement both the graph and the
adjacency atom on distinct points. A row means incidences to the r tokens.
"""
from collections import Counter
from itertools import combinations, product
from math import isqrt

counts = Counter()


def fixture(r, extra=False):
    # Positive roots, negative roots, tokens, then two twins of each pattern.
    n = 3*r + (2 << r) + int(extra)
    rows = [set() for _ in range(n)]

    def link(u, v):
        rows[u].add(v)
        rows[v].add(u)

    for i in range(r):
        link(i, 2*r+i)
        link(i, 2*r+(i+1) % r)
    for x in range(3*r, n):
        pattern = ((x-3*r)//2) % (1 << r)
        for i in range(r):
            if pattern & (1 << i):
                link(x, 2*r+i)
    return rows


def column(graph, root, dense):
    def edge(x, y):
        return x != y and ((y in graph[x]) != dense)

    # Unary A, two unary existential slots D0 and D1, and the outer sentence.
    # The closed occurrence is constant in each column. Repeated A slots agree.
    targets = [y for y in range(len(graph)) if edge(root, y)]
    table = []
    for x in range(len(graph)):
        tests = {edge(x, y) for y in targets if x != y}
        table.append((x == root, edge(x, root), False in tests, True in tests))
    truth = any(row[2] and row[3] for row in table)
    return [row + (truth,) for row in table]


def sparse_letters(r):
    return tuple([(False, False, True, True, True)] * r
                 + [(False,) * 5] * r)


def pair_slots(cols, word):
    # Return aliases by unique vertex, checking the absent word locally.
    aliases = Counter()
    for i, j in product(range(len(cols)), repeat=2):
        mult = Counter(zip(cols[i], cols[j]))
        assert mult[word[i], word[j]] >= 2
        for x, key in enumerate(zip(cols[i], cols[j])):
            if mult[key] == 1:
                aliases[x] += 1
        counts["projections"] += 1
    return aliases


def valid_bit(a, b, e):
    # Separate points. Only zero slots can prohibit a bit. Test both directions.
    def permitted(src, dest):
        if not src[1] and dest[0] and e:
            return False
        return not dest[1] or src[2+int(e)]
    return all(permitted(x, y) and permitted(y, x) for x, y in zip(a, b))


def possible_rows(r, word, cols):
    # Enumerate only the token bits of a fixture. A vote with two true
    # slots at a root requires both bit values on its two tokens.
    tokens = [tuple(col[2*r+i] for col in cols) for i in range(r)]
    legal = [{b for b in (0, 1) if valid_bit(word, t, b)} for t in tokens]
    compatible = []
    for row in product(*legal):
        if all((0 in {row[i], row[(i+1) % r]},
                1 in {row[i], row[(i+1) % r]}) == word[i][2:4] for i in range(r)):
            compatible.append(row)
    return legal, compatible


def trial(r, dense):
    def read(extra):
        g = fixture(r, extra)
        universe = set(range(len(g)))
        if dense:
            g = [universe - {i} - row for i, row in enumerate(g)]
        assert all(i not in row and all(i in g[y] for y in row) for i, row in enumerate(g))
        return [column(g, f, dense) for f in range(2*r)]

    cols, larger = read(False), read(True)
    assert [c[0][4] for c in cols] == [True]*r + [False]*r
    assert all(c == d[:-1] and d[-1] == c[3*r] for c, d in zip(cols, larger))
    words = list(zip(*cols))
    wanted = sparse_letters(r)
    aliases = pair_slots(cols, wanted)
    assert set(aliases) == set(range(3*r)) and min(aliases.values()) >= 2
    assert wanted in words if r % 2 == 0 else wanted not in words

    # No other word on the doubled-projection list can see a positive
    # root. For column i, looking also at i+1 separates its two tokens.
    for i in range(r):
        pair = list(zip(cols[i], cols[(i+1) % r]))
        assert sum(a[1] for a, b in pair) == 2
        assert all(pair.count((a, b)) == 1 for a, b in pair if a[1])
    legal, rows = possible_rows(r, wanted, cols)
    assert all(bits == {0, 1} for bits in legal)
    assert len(rows) == (0 if r % 2 else 2)

    # Prescribing an individually legal bit can invalidate an otherwise
    # feasible row. Force the endpoints of the last pair both to one.
    if r % 2:
        forced = list(wanted)
        forced[r-1] = (False, False, False, True, True)
        forced = tuple(forced)
        assert forced in words
        legal, rows = possible_rows(r, forced, cols)
        assert legal[1] == {0, 1} and len(rows) == 1 and rows[0][1] == 0
        counts["forced"] += 1

    # Negative control. Keeping just the selected roots destroys letters.
    induced = [set(range(2*r)) - {i} if dense else set() for i in range(2*r)]
    assert not any(column(induced, f, dense)[0][4] for f in range(2*r))
    counts["pairs_of_sizes"] += 1
    counts["starts"] += 4*r
    counts["retained_letters"] += len(words)*2*r
    return words

def check_cycle(r):
    # A local test of the union-mask recurrence. Every token contributes
    # a bit to the preceding pair and the following pair. Compare reachable
    # masks at each prefix with explicit assignments, including forced bits.
    def serve(i, b):
        return (1 << (2*((i-1) % r) + b)) | (1 << (2*i + b))

    def scan(row):
        m = 0
        for i in range(r):
            for j in (i, (i+1) % r):
                if j < len(row):
                    m |= 1 << (2*i + row[j])
        return m

    for pin in [None] + list(product(range(r), (0, 1))):
        masks = {0}
        for i in range(r):
            bits = (pin[1],) if pin and pin[0] == i else (0, 1)
            masks = {m | serve(i, b) for b in bits for m in masks}
            direct = {scan(row) for row in product((0, 1), repeat=i+1)
                      if not pin or pin[0] > i or row[pin[0]] == pin[1]}
            assert masks == direct
            counts["prefixes"] += 1
        need = (1 << (2*r))-1
        assert (need in masks) == (r % 2 == 0)
        for omit in range(r):
            request = need ^ (3 << (2*omit))
            assert any(m & request == request for m in masks)
            counts["weaker_requests"] += 1


def ceiling_root(x):
    return 1 + isqrt(x-1) if x else 0


def boundary():
    # With one universal root as the test, two vertices cannot supply
    # opposite signs on one graph. Separately a complete and empty graph can.
    # A bounded example requires in addition that all other vertices
    # form an independent set. A true root then makes the graph a star.
    universal_both, star_both = [], []
    for n in range(1, 7):
        edges = list(combinations(range(n), 2))
        outcomes, stars = set(), set()
        for pattern in range(1 << len(edges)):
            degrees = [0]*n
            for i, (x, y) in enumerate(edges):
                if pattern & (1 << i):
                    degrees[x] += 1
                    degrees[y] += 1
            u = degrees.count(n-1)
            outcomes.add(u)
            stars.add(u if pattern.bit_count() == n-1 else 0)
            counts["small_graphs"] += 1
        if n == 2:
            assert outcomes == {0, 2}
        universal_both.append(max(min(t, n-t) for t in outcomes))
        star_both.append(max(min(t, n-t) for t in stars))
    assert universal_both == [0, 0, 1, 2, 2, 3]
    assert star_both == [0, 0, 1, 1, 1, 1]
    # Positive unary n has bit_length exactly ceil(log2(n+1)).
    for k in range(1, 241):
        lo, hi = 1 << (k-1)**2, (1 << k**2)-1
        assert [ceiling_root(n.bit_length()) for n in (lo-1, lo, hi, hi+1)] == [
            k-1, k, k, k+1]
        counts["endpoints"] += 4
    # Nonmonotone stress function on powers of two. Here L is the bit
    # length of n. Compare exponents without constructing the unary sizes.
    for e in (4, 9, 16, 25, 36, 49, 64, 81, 100):
        length = (1 << e) - 1
        k = length // ceiling_root(length.bit_length())
        print("bit length of L, k/L, lower bound for k log2(k)/L",
              e, f"{k/length:.3f}", f"{k*(k.bit_length()-1)/length:.3f}")


if __name__ == "__main__":
    for r in range(3, 9):
        sparse, dense = trial(r, False), trial(r, True)
        assert sparse == dense
        check_cycle(r)
    boundary()
    print(dict(counts))
