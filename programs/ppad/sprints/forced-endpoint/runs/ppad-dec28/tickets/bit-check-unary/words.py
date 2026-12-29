"""Finite structural checks on unary prints. No input or query interface."""
from collections import Counter
from itertools import permutations, product


def small_pairs(m):
    """All semantic unary coordinates, after the necessary P(0)=0."""
    vertices = range(1 << m)
    inputs = [tuple((v >> i) & 1 for v in vertices) for i in range(m)]
    plain = [(0,)*len(vertices)] + inputs
    signed = plain + [tuple(1-x for x in row) for row in plain]

    def tables(choices):
        for rows in product(choices, repeat=m):
            yield tuple(sum(col[v] << i for i, col in enumerate(rows)) for v in vertices)

    preds = list(tables(plain))
    counts = Counter()
    for succ in tables(signed):
        u = succ[0]
        if not u:
            continue
        v = succ[u]
        w = succ[v]
        for pred in preds:
            if pred[u]:
                continue
            tails = {x for x in vertices if pred[succ[x]] == x}
            heads = {y for y in vertices if succ[pred[y]] == y}
            assert 0 in tails - heads and {succ[x] for x in tails} == heads
            ends = (heads ^ tails) - {0}
            assert ends
            if pred[v] != u:
                branch, witness = 1, u
                assert witness in heads - tails
            elif pred[w] != v:
                branch, witness = 2, v
                assert witness in heads - tails
            else:
                branch, witness = 3, u ^ v
                assert u != v and witness in tails - heads
            assert witness in ends
            colours = {x & 1 for x in ends}
            if len(colours) == 1:
                assert colours == {witness & 1}
                counts[branch] += 1
                counts["loop"] += any(succ[x] == x for x in tails)
                counts["many"] += len(ends) > 1
                counts["isolated"] += len(tails | heads) < len(vertices)
            else:
                counts["mixed"] += 1
    print("m", m, "semantic pairs", dict(counts))


def split(n):
    d = n.bit_length()-1
    assert d % 2 == 0 and n == 1 << d
    def q(j):
        return sum((j >> i & 3) == 3 for i in range(0, d, 2)) % 2
    live = [2*n + 2*j + q(j) for j in range(n)]
    dead = [a ^ 1 for a in live]
    assert sorted(live + dead) == list(range(2*n, 4*n))
    return live, dead


def layout_checks():
    """Include both ends of each padding range and changes of name width."""
    cases = 0
    for exact in (False, True):
        for d in range(2, 15, 2):
            size = 1 << d
            live, dead = split(size)
            n = size if exact else size//2
            lo, stop = (5*n+1, 20*n+1) if exact else (8*n, 32*n)
            samples = {lo, stop-1}
            for j in range(lo.bit_length(), stop.bit_length()):
                samples.update([(1 << j)-1, 1 << j, (1 << j)+1])
            for m in samples:
                if not lo <= m < stop:
                    continue
                width = m.bit_length()
                assert all(a >> (d+1) == 1 and 1 < a <= m < 1 << width
                           for a in live + dead)
                available = set(range(2, m+1)) - set(live + dead)
                if exact:
                    assert len(available) >= 3*n
                else:
                    assert set(range(n, 2*n)) <= available
                cases += 1
    print("layout boundaries", cases)


# Finite print generation below uses only constants and positive copies.
def encode(m, succ, pred):
    width = m.bit_length()
    def record(value):
        if isinstance(value, str):
            return "0" + "0"*width + value + "0"
        assert 1 <= value <= m
        return "1" + format(value, f"0{width}b") + "01"
    return "".join(record(side.get(i, "0")) for side in (succ, pred)
                   for i in range(1, m+1))


def check_word(m, word, t, expected):
    """P forces every possible tail to be zero outside the named set t."""
    width = m.bit_length()+3
    assert len(word) == 2*m*width
    rows = []
    for start in range(0, len(word), width):
        r = word[start:start+width]
        name = int(r[1:-2], 2)
        if r[0] == "0":
            assert not name and r[-1] == "0"
        else:
            assert 1 <= name <= m
        if r != "0"*width:
            rows.append((start//width, name, int(r[-2]), int(r[-1])))
    s = [(i+1, a, u, v) for i, a, u, v in rows if i < m]
    p = [(i+1-m, a, u, v) for i, a, u, v in rows if i >= m]
    assert all(i in t for i, *_ in p)

    def image(records, x):
        return frozenset(i for i, a, u, v in records if (v if a in x else u))

    empty = frozenset()
    first = image(s, empty)
    assert first and image(p, first) == image(p, empty) == empty
    tails, heads = set(), set()
    for mask in range(1 << len(t)):
        x = frozenset(i for j, i in enumerate(t) if mask >> j & 1)
        y = image(s, x)
        if image(p, y) == x:
            tails.add(x)
            heads.add(y)
    assert len(tails) == len(heads)
    assert {int(1 in x) for x in (tails ^ heads) - {empty}} == {expected}
    return len(tails)


def transform(values):
    """Unnormalized character sums, integer arithmetic."""
    a = list(values)
    half = 1
    while half < len(a):
        for start in range(0, len(a), 2*half):
            for i in range(start, start+half):
                x, y = a[i], a[i+half]
                a[i], a[i+half] = x+y, x-y
        half *= 2
    assert half == len(a)
    return a


def degree_check():
    """All random choices at n=2, with physical copies on both sides."""
    m = 16
    t = [2, 3]
    live, dead = split(4)
    width = m.bit_length()+3
    places = [(m+i-1)*width + width-2-j for i in t for j in (1, 2, 3)]
    places += [(i-1)*width + width-3 for i in live]
    fixed = set(range(2*m*width)) - set(places)
    outside = set()
    hist = [[0]*1024 for _ in range(3)]
    for j, k in permutations(live, 2):
        unused = sorted(set(live)-{j, k})
        for a, b in product(t, repeat=2):
            succ = {1: 2, 2: "1", 3: "1", j: 3, k: 2, unused[0]: a, unused[1]: b}
            for x, y in product([j]+dead, [k]+dead):
                r = (x != j)+(y != k)
                word = encode(m, succ, {2: x, 3: y})
                assert check_word(m, word, t, int(r == 0)) == (2 if not r else 1)
                outside.add("".join(word[i] for i in fixed))
                point = sum(int(word[i]) << b for b, i in enumerate(places))
                hist[r][point] += 1
    assert len(outside) == 1 and list(map(sum, hist)) == [48, 384, 768]
    # Given r failures every elementary outcome at that r has equal
    # probability. Normalize the three Bernstein coefficients to scale 768.
    totals = Counter()
    for lam, (x, y, z) in enumerate(zip(*map(transform, hist))):
        a, b, c = 16*x, 2*y, z
        active = bool(lam & 7)+bool(lam & 56)
        degree = 2 if a-2*b+c else int(a != b)
        assert degree <= active
        if not lam:
            assert (a, b, c) == (768, 768, 768)
        totals[active, degree] += 1
    print("all physical characters by (active, degree)", sorted(totals.items()))


def first_change():
    """Check every suffix, including ones not needed by a specific inverse."""
    m = 21
    live, dead = split(4)
    other = sorted(set(range(2, m+1)) - set(live + dead))
    a, c, d = other[:4], other[4:8], other[8:]
    first = [live[i] for i in [3, 0, 2, 1]]
    second = [c[i] for i in [1, 3, 2, 0]]
    succ = {1: a[0], **dict.fromkeys(a+c, "1"), **dict(zip(first, second)), **dict(zip(d, a))}
    sizes = Counter()
    for choice in product(live+dead, repeat=4):
        change = next((i for i in range(4) if choice[i] != first[i]), 4)
        if change < 4 and choice[change] in live:
            continue
        pred = {**dict(zip(a, choice)), **dict(zip(second, d[1:]+d[:1]))}
        size = check_word(m, encode(m, succ, pred), a+c, int(change == 4))
        sizes[change, size] += 1
    assert sum(sizes.values()) == 1 + 4*sum(8**i for i in range(4))
    print("cases by (unchanged prefix, tails)", sorted(sizes.items()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    for m in (1, 2, 3, 4):
        small_pairs(m)
    layout_checks()
    degree_check()
    first_change()
