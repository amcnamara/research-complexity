"""Check the matching-width lemma and the two-size reduction on small controls."""
from itertools import combinations, product


def width_test():
    # Each of the first three right vertices sees its own pair.
    edges = [(u, 6+v) for u in range(6) for v in range(7) if v >= 3 or u//2 == v]
    for side in (range(6), range(6, 13)):
        for j in (1, 2, 3):
            for S in combinations(side, j):
                outside = {x for e in edges if any(z in S for z in e) for x in e if x not in S}
                assert len(outside) >= 2*j

    def match(u, covered, chosen):
        if u == 6:
            yield covered, chosen
            return
        yield from match(u+1, covered, chosen)
        for i, (l, r) in enumerate(edges):
            if l == u and r not in covered:
                yield from match(u+1, covered | {l, r}, chosen | {i})

    # Encode sets of matchings by bit vectors. Test small support by enumeration.
    sites = [0]*13
    selected = [0]*len(edges)
    for i, (covered, chosen) in enumerate(match(0, set(), set())):
        for x in covered:
            sites[x] |= 1 << i
        for x in chosen:
            selected[x] |= 1 << i
    universe = (1 << (i+1))-1
    covering = []
    for j in range(4):
        for S in combinations(range(13), j):
            allowed = universe
            for x in S:
                allowed &= sites[x]
            assert allowed
            covering.append((j, allowed))
    total = blocks = 0
    for w in range(3):
        for T in combinations(range(len(edges)), w):
            for assignment in product((0, 1), repeat=w):
                ok = universe
                for e, value in zip(T, assignment):
                    ok &= selected[e] if value else ~selected[e]
                mu = next((j for j, mask in covering if not (mask & ok)), None)
                if mu is not None:
                    assert mu <= w
                    blocks += mu > 0
                total += 1
    assert blocks
    return universe.bit_length(), total, blocks


def parts(p, s):
    q, b = divmod(p, 2*s)
    a = q-b
    fill = p-1-q*s
    assert min(a, b, fill) >= 0
    assert a*3*s + b*(3*s+1) + fill == 2*p-1
    assert (a+b)*s + fill == p-1
    return a, b, fill


def graph_test():
    # K_1,3 and K_1,4, reused across multiple copies. Every unused vertex is paired.
    p, s = 13, 1
    a, b, fill = parts(p, s)
    # Exchange three blocks of imbalance two for two of imbalance three.
    a, b, fill = a-3, b+2, fill+1
    assert a > 1 and b > 1
    left, right = p-1, 2*p-1
    var, tag = {}, {}
    row = col = 0
    for d, count in [(3, a), (4, b)]:
        for _ in range(count):
            tag[row] = (d, -1)
            for j in range(d):
                tag[left + col+j] = (d, j)
                var[row, col+j] = (0 if d == 3 else 3)+j
            row += 1
            col += d
    for _ in range(fill):
        var[row, col] = -1
        row += 1
        col += 1
    assert (row, col) == (left, right)
    failures = 0
    for bits in product((0, 1), repeat=7):
        matrix = [[0 if (x, y) not in var else (bits + (1,))[var[x, y]]
                   for y in range(right)] for x in range(left)]
        reports = set()
        for site, incident in enumerate(matrix + list(zip(*matrix))):
            # Different arbitrary orders on the two sides, fixed across inputs.
            incident = list(incident[site:]) + list(incident[:site])
            if site % 2:
                incident.reverse()
            previous = 0
            bad = False
            for x in incident:
                current = previous | x
                bad |= bool(previous and x)
                previous = current
            if bad or not previous:
                reports.add(tag[site])
                failures += 1
        truth = {(d, j) for d, word in ((3, bits[:3]), (4, bits[3:]))
                 for j in range(-1, d)
                 if (sum(word) != 1 if j == -1 else word[j] != 1)}
        assert reports == truth and reports
    return a, b, fill, failures


def tuple_test():
    cases = 0
    for d in range(5):
        for tables in product(range(4), repeat=d):
            combined = [int(any((t >> x) & 1 for t, x in zip(tables, address)))
                        for address in product(range(2), repeat=d)]
            for address in product(range(2), repeat=d):
                a = sum(x << (d-1-i) for i, x in enumerate(address))
                assert combined[a] == int(any(t & (1 << x) for t, x in zip(tables, address)))
                cases += 1
    return cases


if __name__ == "__main__":
    print("matchings, terms, positive small obstructions", *width_test())
    for s in range(1, 40):
        for p in range(4*s*s, 4*s*s + 10*s):
            parts(p, s)
    print("blocks of each kind, filler pairs, failed sites", *graph_test())
    print("address and table combinations", tuple_test())
