"""Independent finite checks for the closed one-bit product comparison."""
from collections import Counter, defaultdict
from itertools import combinations, product
from functools import reduce
from operator import xor


def subsets(mask):
    t = mask
    while True:
        yield t
        if not t:
            break
        t = (t - 1) & mask


def components(n, edges, unused):
    parts = [{v} for v in range(n)]
    for i, (x, y) in enumerate(edges):
        if unused >> i & 1:
            p = next(s for s in parts if x in s)
            q = next(s for s in parts if y in s)
            if p != q:
                parts.remove(q)
                p.update(q)
    return parts


def odd_dependency(rows, charge):
    # Projected tuple equations for this finite instance. Column zero
    # stores the right hand side. Does their span contain just that bit?
    basis = {}
    for v, ports in enumerate(rows):
        for port in ports:
            a = (port << 1) | ((charge >> v) & 1)
            while a:
                i = a.bit_length() - 1
                if not i:
                    return True
                if i not in basis:
                    basis[i] = a
                    break
                a ^= basis[i]
    return False


def exterior(name, n, edges, first, second, roots):
    stars = [sum(1 << i for i, e in enumerate(edges) if v in e) for v in range(n)]
    assert all(s.bit_count() == 4 for s in stars)
    blocks = [sum(1 << edges.index(e) for e in block) for block in (first, second)]
    assert not blocks[0] & blocks[1]
    assert not any(star & blocks[0] and star & blocks[1] for star in stars)
    unused = ((1 << len(edges)) - 1) ^ blocks[0] ^ blocks[1]
    parts = components(n, edges, unused)
    # For each tuple of local raw rows, the single exterior choice must
    # complete both rows at once, including across edges between blocks.
    pos = 0
    for a, b in product(*map(subsets, blocks)):
        rows = []
        for star in stars:
            ports = [z for z in subsets(star)
                     if not ((star ^ z) & unused)
                     and not ((z ^ a) & star & blocks[0])
                     and not ((z ^ b) & star & blocks[1])]
            assert len(ports) == 1
            rows.append(ports[0])
        for i, (v, w) in enumerate(edges):
            assert not ((rows[v] ^ rows[w]) >> i & 1)
            assert (rows[v] >> i & 1) == ((a | b | unused) >> i & 1)
        pos += 1

    tally = Counter()
    for charge in range(1 << n):
        if charge.bit_count() % 2 == 0:
            continue
        both = True
        for root, active in zip(roots, blocks):
            assert stars[root] & active
            wrong = [s for s in parts if root not in s and
                     sum(charge >> v & 1 for v in s) % 2]
            both &= not wrong
            # Active Bob columns, with every port enabled on the other
            # block. Allow only the fixed exterior tuple off both.
            for column in subsets(active):
                full = []
                for v, star in enumerate(stars):
                    values = [z | (star & unused)
                              for z in subsets(star & ~unused)
                              if (z & column).bit_count() % 2 == (v == root)]
                    full.append(values)
                bad = odd_dependency(full, charge)
                if not wrong:
                    assert not bad
                    tally["promised columns"] += 1
                    zeroed = [[z & ~unused for z in row] for row in full]
                    if odd_dependency(zeroed, charge):
                        tally["zero address fails"] += 1
                if not column:
                    # The inactive word can be as small as the raw zero
                    # row. Retain only local zeros even in the active block.
                    few = [[star & unused] if v != root else []
                           for v, star in enumerate(stars)]
                    assert all(set(l) <= set(h) for l, h in zip(few, full))
                    assert bad == bool(wrong) == odd_dependency(few, charge)
                    if wrong:
                        s = wrong[0]
                        assert reduce(xor, (few[v][0] for v in s)) == 0
                        assert sum(charge >> v & 1 for v in s) % 2 == 1
                        tally["cut certificates"] += 1
        if both:
            tally["both"] += 1
            tally["singleton"] += charge.bit_count() == 1
            tally["maximal"] += charge.bit_count() == n - (n % 2 == 0)
    print(name, "row pairs", pos, "components", len(parts), dict(tally))
    return tally


def pillars():
    k44 = list(product(range(4), range(4, 8)))
    a = list(product((0, 1), (4, 5)))
    b = list(product((2, 3), (6, 7)))
    one = exterior("joined", 8, k44, a[:-1], b, (0, 6))
    same = exterior("same shore", 8, k44, a, b, (0, 6))
    apart = exterior("split anchors", 8, k44, a, b, (0, 2))
    assert (one["both"], same["both"], apart["both"]) == (128, 64, 0)
    assert one["singleton"] == one["maximal"] == 8
    assert same["singleton"] == same["maximal"] == 4
    assert same["cut certificates"] == apart["cut certificates"] == 128
    k5 = list(combinations(range(5), 2))
    all_one = exterior("triangle and edge", 5, k5, k5[:2] + [(1, 2)], [(3, 4)], (2, 4))
    assert all_one["both"] == 16 and all_one["maximal"] == 1


def tour_of_cactus(g, number):
    # Cycles of length g. Each after the first shares one vertex
    # with its predecessor. Each visit records the departing vertex.
    tour = list(range(g))
    for _ in range(1, number):
        x = max(tour)
        i = tour.index(x)
        tour[i:i+1] = [x, *range(x+1, x+g), x]
    assert len(tour) == g * number
    assert len({frozenset(e) for e in zip(tour, tour[1:] + tour[:1])}) == len(tour)
    assert all(d in (1, 2) for d in Counter(tour).values())
    return tour


def piece_test(tour, g, batch, short=False):
    # Consecutive hits on one physical segment use fresh paths of
    # length g-1. Every new cycle has length at least g. Each segment
    # has its own fresh endpoints one edge beyond the end hits.
    h = (g-1)//2
    m = len(tour)
    A = (m+h-1)//h
    singles = [v for v, n in Counter(tour).items() if n == 1]
    p = (len(singles)+batch-1)//batch
    gap = 2 if short else g-1
    length = 2 + (batch-1)*gap
    M = max(len(set(tour)), length)
    H = (M+h-1)//h
    extra = {v: A+(j//batch)*H + (1+(j % batch)*gap)//h
             for j, v in enumerate(singles)}
    sharp = 16*M <= h*h
    trials = 0
    # All rotations when small. Larger cases cover every phase modulo h.
    for r in range(min(m, max(h, 64))):
        labels = defaultdict(list)
        for j, v in enumerate(tour[r:] + tour[:r]):
            labels[v].append(j//h)
        pairs = []
        for v, occurrences in labels.items():
            if len(occurrences) == 2:
                x, y = occurrences
                assert x != y
                pairs.extend([(x, y), (y, x)])
            else:
                pairs.append((occurrences[0], extra[v]))
        assert len(pairs) == m
        if short and r == 0:
            # A length-two detour across a cycle edge makes a triangle.
            assert len(set(pairs)) < m
            return 0, 0
        assert len(set(pairs)) == m
        assert all(0 <= x < A and 0 <= y < A+p*H for x, y in pairs)
        assert m <= A*(A+p*H)
        if sharp:
            assert h*h <= 8*p*M
        trials += 1
    return trials, trials if sharp else 0


def routed():
    trials = charged = 0
    for g, k, batch in product((9, 14, 67, 133, 257), range(1, 5), range(1, 6)):
        n, good = piece_test(tour_of_cactus(g, k), g, batch)
        trials += n
        charged += good
    assert 0 < charged < trials
    piece_test(tour_of_cactus(9, 1), 9, 2, short=True)
    print("tour rotations", trials, "meeting length hypothesis", charged, "short collision", 1)


def shared_choices():
    # One source edge with two hub groups and one common track choice.
    # Each incidence uses one spoke, one ring arc and one half of the
    # selected track. Group the two halves of each used path explicitly.
    for L in (2, 3, 5):
        size = 2*(L+2)
        routes = []
        for h, k, t, a, b in product(range(L), range(L), range(2), range(2), range(2)):
            used = {("track", t, i) for i in (0, 1)}
            for side, hub, bit in ((0, h, a), (1, k, b)):
                used.update((side, "spoke", hub, i) for i in (0, 1))
                arc = set(range(2*hub, 2*(L+t)))
                if bit:
                    arc = set(range(size)) - arc
                used.update((side, "arc", i) for i in arc)
            routes.append(used)
        # All singletons, pairs and triples, including correlated choices.
        joint = Counter(frozenset(tup) for used in routes
                        for w in (1, 2, 3) for tup in combinations(used, w))
        for required, count in joint.items():
            groups = {(x[0], x[1]) if x[0] != "track" else ("track",)
                      for x in required}
            assert count * 2**len(groups) <= len(routes)
        assert 2 * joint[frozenset([("track", 1, 0), ("track", 1, 1)])] == len(routes)
        print("hub choices", L, "routes", len(routes), "feasible small sets", len(joint))


if __name__ == "__main__":
    pillars()
    routed()
    shared_choices()
