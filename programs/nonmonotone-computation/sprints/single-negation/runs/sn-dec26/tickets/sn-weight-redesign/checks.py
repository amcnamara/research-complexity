"""Finite structural checks. Bit i of a word is coordinate i."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from random import Random


def partitions(xs):
    """Unordered partitions into unordered triples."""
    if not xs:
        yield ()
        return
    for pair in combinations(xs[1:], 2):
        group = (xs[0],) + pair
        for rest in partitions(tuple(i for i in xs if i not in group)):
            yield (group,) + rest


def triple_law():
    counts = Counter()
    for groups in partitions(tuple(range(9))):
        for picks in product(*(permutations(g) for g in groups)):
            fixed = sum(1 << one for _, one, _ in picks)
            for star, one, _ in permutations(p[0] for p in picks):
                counts[star, fixed | (1 << one)] += 1
    assert len(counts) == 630 and set(counts.values()) == {576}
    assert all(mask.bit_count() == 4 and not (mask >> i & 1) for i, mask in counts)
    print("two rounds:", counts.total(), "outcomes,", len(counts), "images, 576 each")


def bit(table, x):
    return table >> x & 1


def coord(n, i):
    return sum((x >> i & 1) << x for x in range(1 << n))


@cache
def depth(table, n):
    if table in (0, (1 << (1 << n)) - 1):
        return 0
    heights = []
    for i in range(n):
        kids = []
        for b in (0, 1):
            child = sum(bit(table, x) << j for j, x in enumerate(
                x for x in range(1 << n) if x >> i & 1 == b))
            kids.append(depth(child, n - 1))
        heights.append(1 + max(kids))
    return min(heights)


def pivots():
    # M = 17, three blocks. Condition on an endpoint. Only the nine
    # positions matching its orientation can matter to a live term.
    rng = Random(394713)
    cases = [((0,), (9,), (18,)), ((0, 9, 18),), ((1, 9), (0, 18), (9, 18))]
    for width in (1, 2, 3):
        for _ in range(40):
            cases.append(tuple(tuple(rng.sample(range(27), rng.randint(1, width)))
                               for _ in range(rng.randint(1, 6))))
    variables = [coord(3, i) for i in range(3)]
    dual = [sum((1 - bit(v, 7 - x)) << x for x in range(8)) for v in range(256)]
    hist = Counter()
    for terms in cases:
        w = max(map(len, terms))
        depths = []
        for free in product(range(9), repeat=3):
            # Positive DNF on the upper endpoint, positive CNF at the
            # complementary lower endpoint. Compute both independently.
            dnf, cnf = 0, 255
            for term in terms:
                conjunction, clause = 255, 0
                for pos in term:
                    i, j = divmod(pos, 9)
                    if free[i] == j:
                        conjunction &= variables[i]
                        clause |= variables[i]
                dnf |= conjunction
                cnf &= clause
            assert cnf == dual[dnf]
            assert depth(dnf, 3) == depth(cnf, 3)
            depths.append(depth(dnf, 3))
        hist.update(depths)
        for h in (1, 2, 3):
            tail = sum(d >= h for d in depths)
            assert tail * 9**h <= len(depths) * (2 * w)**h
    assert set(hist) == set(range(4))
    print("endpoint tests per side:", len(cases), "laws,", hist.total(), "samples,", sorted(hist.items()))


def ordered(x, y):
    return x & y == x


def monotone(n):
    words = range(1 << n)
    return [v for v in range(1 << (1 << n))
            if all(bit(v, x) <= bit(v, x | (1 << i)) for x in words for i in range(n))]


def boundary():
    cube = range(8)
    maps = set(monotone(3))
    assert len(maps) == 20
    counts = Counter()
    for a, b, p in product(maps, maps, range(5)):
        k = sum((x.bit_count() >= p) << x for x in cube)
        g = (b & ~k) | (a & k)
        assert (b | k, a & k) == (g | k, g & k)
        ok = all(bit(b, x) <= bit(a, y) for x, y in product(cube, repeat=2)
                 if ordered(x, y) and x.bit_count() == p - 1 and y.bit_count() == p)
        assert ok == (g in maps)
        counts[ok] += 1
    assert [int(bit(coord(3, 0), x) and x.bit_count() < 2) for x in (0, 7, 1, 3)] == [0, 0, 1, 0]
    print("independent boundary:", counts.total(), "switches,", counts[False], "falls")


@cache
def separator(ys, zs):
    # The two canonical positive functions of short live witnesses.
    by_size = sorted(range(4), key=int.bit_count)
    terms = [next(s for s in by_size if ordered(s, y) and all(not ordered(s, z) for z in zs))
             for y in ys]
    clauses = [next(s for s in by_size if not s & z and all(s & y for y in ys))
               for z in zs]
    if max(map(int.bit_count, terms), default=0) <= max(map(int.bit_count, clauses), default=0):
        return tuple(int(any(ordered(s, x) for s in terms)) for x in range(4))
    return tuple(int(all(s & x for s in clauses)) for x in range(4))


def assigned():
    cube = range(4)
    tests = off = 0
    for labels in product(monotone(2), repeat=3):
        ports = [sum(bit(v, x) << i for i, v in enumerate(labels)) for x in cube]
        for g, bank in product(monotone(3), monotone(2)):
            f = [bit(g, v) for v in ports]
            result = [0] * 4
            for w in {bit(bank, x) for x in cube if f[x]}:
                qs = []
                for j in range(3):
                    ys = tuple(x for x in cube if f[x] and bit(bank, x) == w and bit(ports[x], j))
                    zs = tuple(x for x in cube if not f[x] and bit(bank, x) >= w and not bit(ports[x], j))
                    qs.append(separator(ys, zs))
                for x in cube:
                    q = sum(a[x] << j for j, a in enumerate(qs))
                    off += int(q not in ports)
                    if f[x] and bit(bank, x) == w:
                        assert ordered(ports[x], q)
                    if not f[x] and bit(bank, x) >= w:
                        assert ordered(q, ports[x])
                    result[x] |= (bit(bank, x) >= w) and bit(g, q)
            assert result == f
            tests += 1
    assert off
    print("assigned rows:", tests, "identities,", off, "off-image evaluations")


def interventions():
    # Two different encoders with fan-out. Each later gate can read a
    # previous gate. At each use allow a fresh intervention.
    funcs = monotone(3)
    tested = off = residuals = 0
    for n, gates, outputs in [
        (3, [(0, 1, int.__and__), (3, 2, int.__or__), (0, 3, int.__or__)], (4, 5, 3)),
        (3, [(0, 2, int.__or__), (3, 1, int.__and__), (3, 2, int.__and__)], (4, 5, 0)),
        # Leave the fourth input out of the code. With output x0,
        # the old guard can take majority of the last three inputs.
        (4, [], (0, 1, 2)),
    ]:
        cube = range(1 << n)
        guards = funcs if n == 3 else [sum(((x >> 1).bit_count() >= 2) << x for x in cube)]
        tables = [coord(n, i) for i in range(n)]
        for i, j, op in gates:
            tables.append(op(tables[i], tables[j]))
        ports = [sum(bit(tables[i], x) << k for k, i in enumerate(outputs)) for x in cube]
        for g, guard in product(funcs, guards):
            f = [bit(g, v) for v in ports]
            yes = [x for x in cube if f[x] and not bit(guard, x)]
            no = [x for x in cube if not f[x] and bit(guard, x)]
            if not yes or not no:
                continue
            low, high = {}, {}
            for x in yes + no:
                choices = []
                for i, table in enumerate(tables):
                    if i < n:
                        values = {bit(x, i)}
                    else:
                        a, b, op = gates[i - n]
                        values = {op(u, v) for u in choices[a] for v in choices[b]}
                    if all(not bit(table, y) for y in yes):
                        values.add(0)
                    if all(bit(table, z) for z in no):
                        values.add(1)
                    choices.append(values)
                possible = [sum(v << k for k, v in enumerate(row))
                            for row in product(*(choices[i] for i in outputs))]
                low[x], high[x] = min(possible), max(possible)
                for v in possible:
                    assert ordered(low[x], v) and ordered(v, high[x])
                    assert bit(g, v) == f[x]
                    off += int(v not in ports)
            for p in range(5):
                rem_y = [x for x in yes if high[x].bit_count() < p]
                rem_z = [x for x in no if low[x].bit_count() >= p]
                residuals += bool(rem_y and rem_z)
                if n == 4 and g == coord(3, 0) and p == 2:
                    assert 1 in rem_y and 6 in rem_z
                for sep in (funcs if n == 3 else [coord(4, i) for i in range(4)] + [
                        sum(f[x] << x for x in cube)]):
                    if any(not bit(sep, x) for x in rem_y) or any(bit(sep, x) for x in rem_z):
                        continue
                    for x in yes + no:
                        upper = bit(g, high[x]) and high[x].bit_count() >= p
                        lower = bit(g, low[x]) or low[x].bit_count() >= p
                        assert (upper or (lower and bit(sep, x))) == f[x]
                    tested += 1
    assert residuals and off
    print("guard:", tested, "reconstructions,", residuals, "two-sided residuals,", off, "off-image values")


def coding():
    # Terms are tuples of pairs (variable, accepting bit). A block has
    # one zero, one one and one free variable. Complete a FULL group,
    # even if only its first query was needed to reach height h.
    def active(term, word):
        return all(word[i] in (None, b) for i, b in term)

    def longest(terms, word):
        term = next((t for t in terms if active(t, word)), ())
        group = tuple((j, i, b) for j, (i, b) in enumerate(term) if word[i] is None)
        if not group:
            return []
        options = []
        for answers in product((0, 1), repeat=len(group)):
            changed = list(word)
            record = []
            for (j, i, b), ans in zip(group, answers):
                changed[i] = ans
                record.append((j, i, b, ans))
            options.append([record] + longest(terms, changed))
        return max(options, key=lambda path: sum(map(len, path)))

    def positions(word, block):
        bits = range(3 * block, 3 * block + 3)
        return [i for i in bits if word[i] == (sum(word[j] for j in bits) >= 2)]

    rng = Random(3811023)
    formulas = [(((0, 1), (3, 0), (6, 1)),), (((0, 0),), ((3, 1),), ((6, 0),))]
    for _ in range(32):
        formulas.append(tuple(tuple((i, rng.randrange(2))
                                    for i in rng.sample(range(9), rng.randint(1, 4)))
                              for _ in range(rng.randint(1, 5))))
    recovered = overshoots = 0
    for terms in formulas:
        for blocks in product(tuple(permutations((None, 1, 0))), repeat=3):
            word = sum(blocks, ())
            prefix = []
            for group in longest(terms, word):
                prefix.append(group)
                overshoots += len(group) > 1
                encoded = list(word)
                hints = []
                for part in prefix:
                    for k, (j, i, b, ans) in enumerate(part):
                        encoded[i] = b
                        hints.append((j, ans, k + 1 == len(part)))
                rest = [i for i, b in enumerate(encoded) if b is None]
                for ans in product((0, 1), repeat=len(rest)):
                    completed = encoded.copy()
                    for i, b in zip(rest, ans):
                        completed[i] = b
                    extras = [positions(completed, i // 3).index(i) for i in rest]
                    # Decode using only the full completion, terms, hints, extras.
                    decoded = completed.copy()
                    marked = {}
                    first = True
                    for j, answer, last in hints:
                        if first:
                            term = next(t for t in terms if active(t, decoded))
                        i, _ = term[j]
                        assert i // 3 not in marked
                        marked[i // 3] = i
                        decoded[i] = answer
                        first = last
                    assert first
                    for block in range(3):
                        if block in marked:
                            star = marked[block]
                        else:
                            star = positions(decoded, block)[extras.pop(0)]
                        decoded[star] = None
                    assert tuple(decoded) == word and not extras
                    recovered += 1
    assert overshoots
    print("signed terms:", recovered, "recoveries,", overshoots, "multi-query groups")


def closures():
    # Equation (24) on all Boolean functions of three variables.
    def evaluate(table, x, n, up):
        if not n:
            return table
        half = 1 << (n - 1)
        left = evaluate(table & ((1 << half) - 1), x, n - 1, up)
        right = evaluate(table >> half, x, n - 1, up)
        b = bit(x, n - 1)
        return (left or (b and right)) if up else (right and (b or left))

    count = 0
    for table, x in product(range(256), range(8)):
        assert evaluate(table, x, 3, True) == any(bit(table, y) for y in range(8) if ordered(y, x))
        assert evaluate(table, x, 3, False) == all(bit(table, y) for y in range(8) if ordered(x, y))
        count += 2
    # Two address bits in the low positions, four data bits after them.
    mux = sum(bit(x, 2 + (x & 3)) << x for x in range(64))
    assert depth(mux, 6) <= 3
    for data in range(16):
        assert evaluate(mux, 3 | data << 2, 6, True) == bool(data)
    print("positive closures:", count, "values, 16 multiplexer checks")


if __name__ == "__main__":
    assert __debug__, "assertions required"
    triple_law()
    pivots()
    boundary()
    assigned()
    interventions()
    coding()
    closures()
