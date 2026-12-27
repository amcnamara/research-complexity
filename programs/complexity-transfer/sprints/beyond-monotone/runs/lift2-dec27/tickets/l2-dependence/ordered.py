"""Replay on K5. Positions are 16*w + local tuple, in incidence order."""
from itertools import combinations_with_replacement
from gates import Net, bisect_flags, parallelize, interval_flags


def bits(word):
    while word:
        low = word & -word
        yield low.bit_length() - 1
        word ^= low


def at(p):
    return 1 << p


def host():
    # Regular orientation i -> i+1, i+2 (mod 5), and a reverse tree to 0.
    edges = [(i, (i + j) % 5) for i in range(5) for j in (1, 2)]
    tree = sum(at(i) for i in (2, 4, 6, 8))
    assert all(sum(i == x and not tree & at(e) for e, (x, _) in enumerate(edges))
               == (2 if i == 0 else 1) for i in range(5))
    adj = [[e for e, uv in enumerate(edges) if i in uv] for i in range(5)]

    def block(i, a):
        return sum(((a >> e) & 1) << j for j, e in enumerate(adj[i]))

    rows = [sum(at(16*i + block(i, a)) for i in range(5)) for a in range(1024)]
    b = 1
    t = col = 0
    checks = 0
    for i in range(5):
        par = block(i, tree)
        pivot = block(i, at(2*i)) if i else par & -par
        others = [at(j) for j in range(4) if at(j) != pivot]
        start = 0 if i else pivot
        basis = [start] + [start ^ x ^ (pivot if x & par else 0) for x in others]
        c = sum(at(x) for x in range(16)
                if (x & par).bit_count() % 2 == (i == 0))
        a = sum(map(at, basis))
        assert c.bit_count() == 8 and a.bit_count() == 4 and a & c == a
        t |= a << (16*i)
        col |= c << (16*i)
        for tables in range(256):
            def accepts(x):
                return sum(tables >> (2*j + (x >> j & 1)) & 1
                           for j in range(4)) % 2 == (i == 0)
            ct = sum(at(x) for x in range(16) if accepts(x))
            if ct & a == a:
                assert ct in (c, 65535)
            checks += 1
    w = col | b
    assert not any(y & ~col == 0 for y in rows)
    for i in range(5):
        assert any(y & ~t & ~(65535 << (16*i)) == 0 for y in rows)
    # W-truncated row test. Enumerate the small residual here.
    good = [y for y in rows if y & ~w == 0]
    assert good == [row for h, row in enumerate(rows) if not tree & h and block(0, h) == 0]
    assert t & b == 0 and good[0] & ~(t | b) == 0
    print("Local table checks, omission witnesses, compatible rows:",
          checks, 5, len(good))
    return rows, b, t, col, good


def setup():
    rows, b, t, col, good = host()
    c = Net(80)
    gate = lambda op, mask: c.fold(op, (i+2 for i in bits(mask)))
    terms = {y: gate("&", y) for y in rows}
    f = c.fold("|", terms.values())
    j = c.fold("|", (terms[y] for y in good))
    g = gate("|", ((1 << c.n) - 1) ^ (col | b))
    u = gate("&", t)
    free = list(bits(col ^ t))
    assert len(free) == 20
    # Baseline with three negations. In mode 10 this still evaluates f.
    prev = len(c.ops)
    bisection = Net(3)
    flags = bisect_flags(bisection, [2, 3, 4])
    data = [free[3*i:3*i+3] for i in range(4)]
    markers = free[12:15]
    cuts = []
    for p in markers:
        cuts.append(c.put("&", cuts[-1] if cuts else 1, p+2))
    old = [0, 1] + cuts
    def mix(x, y):
        return c.put("~", c.put("|", c.put("&", g, x), c.put("&", u, y)))
    for op, x, y in bisection.ops:
        if op == "~":
            source = f if not c.negs else c.negs[-1]
            old.append(mix(source, old[x]))
        else:
            old.append(c.put(op, old[x], old[y]))
    inputs = [c.fold("|", (c.put("&", old[h], p+2)
                           for h, p in zip(flags, line))) for line in zip(*data)]
    val = c.put("|", c.put("&", *inputs[:2]), inputs[2])
    z = mix(c.negs[-1], val)
    # 10 has NOTs !f, f, !f. The second NOT reproduces f.
    f = c.negs[1]
    ans = c.put("|", j, c.put("&", g, c.put("|", u, f)))
    # Two labelled children rejecting in complementary ways on the slice.
    prod = c.ops[z-c.n-2][1]
    a = c.put("|", ans, z)
    h = c.put("|", ans, prod)
    root = c.put("&", a, h)
    assert len(c.negs) == 3
    print("Binary gates added after guards:", sum(o != "~" for o, _, _ in c.ops[prev:]))
    return c, (a, h, ans, root), (rows, t, col, b, free, data, markers)


def truth(x):
    return int((x & 3) == 3 or x & 4 != 0)


def forecast():
    # Frozen continuation with majority guards on all k bits. The true
    # producer at i uses the adversarial suffix if any earlier guess erred.
    count = 0
    for k in range(6):
        n = 1 << k
        for actual in range(n):
            for guess in range(n):
                neq = actual ^ guess
                suffix = 1 << max(neq.bit_length() - 1, 0)
                for wild in range(suffix):
                    frozen = actual // suffix * suffix + wild
                    for ans in (0, 1):
                        now = ans
                        for j in range(k):
                            p = frozen >> j & 1
                            z = 1 - (guess >> j & 1)
                            now = (p & z) | ((p | z) & now)
                        assert now == (actual > guess or (actual == guess and ans))
                        count += 1
    marks = 0
    for m in (1, 3, 7, 15):
        for q in range(min(4, m+1)):
            c = Net(q)
            flags = interval_flags(c, c.inputs()[2:])
            words = [(1 << i)-1 for i in range(q+1)]
            cols = c.evaluate(words)
            for levels in combinations_with_replacement(range(m+1), q+1):
                for j in range(m.bit_length()):
                    ops = [(levels[i] >> j & 1, cols[h]) for i, h in enumerate(flags)]
                    for i in range(q+1):
                        assert any(v >> i & 1 for bit, v in ops if not bit) == (
                            levels[i] >> j & 1 == 0)
                marks += 1
    print("Frozen comparisons with arbitrary suffix, ordered level maps:", count, marks)


def replay():
    forecast()
    c, (a, h, out, root), (rows, t, col, b, free, data, markers) = setup()
    d, image = parallelize(c)
    assert len(d.negs) == 7
    print("Binary and unary costs:", (c.binary(), len(c.negs)), (d.binary(), len(d.negs)))
    all_ports = (1 << 80) - 1
    v0 = all_ports ^ 65535  # Bob constant-zero tables
    special = rows + [all_ports, 0, col, col ^ (t & -t), v0, v0 & ~t]
    truths = [True] * (len(rows) + 1) + [False] * 5
    def check(words):
        old, new = c.evaluate(words), d.evaluate(words)
        assert all(new[j] == old[i] for i, j in enumerate(image))
        assert old[root] == old[out]
        return old, new
    values, _ = check(special)
    assert values[out] == sum(at(i) for i, y in enumerate(truths) if y)
    def word(mask):
        return t | sum(at(free[i]) for i in bits(mask))
    def rank(mask):
        i = 0
        while i < 3 and mask & at(12+i):
            i += 1
        return 2*i + truth(mask >> (3*i) & 7)
    for base in range(0, 1 << 15, 256):
        batch = [word(x) | flag for x in range(base, base+256) for flag in (0, b)]
        values, _ = check(batch)
        for i in range(len(batch)):
            r = rank(base + i//2)
            assert values[out] >> i & 1 == (i & 1)
            assert values[a] >> i & 1 == ((i & 1) or 1 - r % 2)
            assert values[h] >> i & 1 == ((i & 1) or r % 2)
            assert sum((1 - (values[p] >> i & 1)) << (2-j)
                       for j, p in enumerate(c.negs)) == r
    print("Paired inputs, special inputs:", 1 << 16, len(special))
    intervals = []
    x = t
    for i, block in enumerate(data):
        intervals.append([x | sum(at(block[j]) for j in bits(l)) for l in range(8)])
        x = intervals[-1][-1]
        if i < 3:
            intervals.append([x, x | at(markers[i])])
            x = intervals[-1][-1]
    tests = [x for op, x, _ in d.ops if op == "~"]
    seen = set()
    moving = []
    strict = 0
    for i, cube in enumerate(intervals):
        _, new = check(cube + [x | b for x in cube])
        def at_word(j, pos):
            return new[j] >> pos & 1
        def moves(j):
            return at_word(j, 0) != at_word(j, len(cube) - 1)
        local = {j for j, (op, _, _) in d.ids()
                 if op != "~" and not d.deps[j] and moves(j)}
        assert seen.isdisjoint(local)
        seen |= local
        moving.append(len(local))
        active = [j for j in tests if moves(j)]
        assert len(active) == 1
        if i % 2 == 0:
            assert len(local) >= 2
            assert [at_word(active[0], j) for j in range(8)] == list(map(truth, range(8)))
        def testmask(pos):
            return sum(at_word(j, pos) << l for l, j in enumerate(tests))
        for j in range(len(cube)):
            for l in range(len(cube)):
                if (truth(j) < truth(l) if i % 2 == 0 else j < l):
                    assert testmask(l) & ~testmask(j+len(cube))
                    strict += 1
    print("Disjoint moving binary gates by interval, strict cross-pairs:", moving, strict)


if __name__ == "__main__":
    replay()
