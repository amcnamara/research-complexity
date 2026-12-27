"""Finite structural checks for the low-proof comparisons, Python 3.10+."""
from itertools import combinations, product
from math import comb


def bits(x):
    while x:
        yield x & -x
        x &= x - 1


def sub(x, y):
    return x & ~y == 0


def certificates():
    n, d = 8, 2
    negative = [0b00011111, 0b11100001, 0b00100010, 0b01000100]
    assert all((x & y).bit_count() < d for x, y in combinations(negative, 2))

    def clear(x):
        return not any(sub(x, y) for y in negative)

    tests = terms = 0
    for a, p, b in product(range(2, 7), repeat=3):
        if not a < p <= b:
            continue
        low = set()
        for t in range(1 << n):
            if d <= t.bit_count() <= d + 1 and t.bit_count() < p and clear(t):
                for extra in combinations(bits((1 << n) - 1 - t),
                                          max(0, a - t.bit_count())):
                    low.add(t | sum(extra))
        terms += len(low)
        assert all(a <= s.bit_count() < p and clear(s) for s in low)
        for x in range(1 << n):
            tests += 1
            k = x.bit_count()
            f = k > b or (k >= a and clear(x))
            high = k >= p
            enabled = any(sub(s, x) for s in low)
            assert (enabled or high) == (f or high)
            assert (enabled or (f and high)) == f
    print("certificate inputs, low supports", tests, terms)


def bills():
    def gate(x, y, t):
        return ((x | y) & t, x & (t | y), y & (t | x))

    tests = retained = zeros = 0
    for x, y, t in product(range(16), repeat=3):
        d, u, v = gate(x, y, t)
        assert u & ~d == v & ~d
        old = ((u | v) & ~d).bit_count()
        assert old + (x & ~u).bit_count() + (y & ~v).bit_count() == (
            (x | y) & ~d).bit_count()
        for e, a, b in product((0, d), (0, u), (0, v)):
            inc = ((a | b) & ~e).bit_count() - old
            bound = (d & (a | b) & ~e).bit_count()
            assert inc <= bound
            if not bound:
                zeros += 1
            if e == d and a == u and b == v:
                retained += 1
            tests += 1
    print("suppression patterns, identical states, zero extra bound", tests, retained, zeros)


def rectangles():
    u = range(16)
    cases = tight = 0
    for s, t, x, y in product(u, repeat=4):
        m, m2 = s | t, x | y
        p = 1 + max(z.bit_count() for z in (m, m2, s | y, t | x))
        left = (s & t).bit_count() + (x & y).bit_count()
        right = 2*(p-1) - m.bit_count() - m2.bit_count() + 2*(m & m2).bit_count()
        assert left <= right
        cases += 1
        tight += left == right
    print("cross inequalities, equality", cases, tight)
    for m in range(1, 7):
        rows = [sum(c << (4*i) for i, c in enumerate(choices))
                for choices in product((3, 12), repeat=m)]
        cols = [sum(c << (4*i) for i, c in enumerate(choices))
                for choices in product((5, 10), repeat=m)]
        assert all((x | y).bit_count() == 3*m for x, y in product(rows, cols))
        assert len({x & y for x, y in product(rows, cols)}) == 4**m
        assert len({x | y for x, y in product(rows, cols)}) == 4**m
    print("maximum full rectangle, distinct crossings", len(rows)*len(cols), 4**m)


def endpoint():
    # Ten positions of affine functions over the field of order eleven.
    q, m = 11, 10
    n = q*m
    words = {sum(1 << (i*q + (a*i+b) % q) for i in range(m))
             for a, b in product(range(q), repeat=2)}
    assert len(words) == q*q
    assert all(8*(x & y).bit_count() < m for x, y in combinations(words, 2))
    for i, j in combinations(range(m), 2):
        mask = (1 << q)-1
        assert len({((w >> (q*i)) & mask, (w >> (q*j)) & mask)
                    for w in words}) == q*q
    full = (1 << n) - 1
    rows, accepted = set(), 0
    for w in words:
        available = list(bits(full ^ w))
        for step in (1, 3, 7):
            for h in (26, 37, 50):
                rows.add(sum(available[(step*j) % (n-m)] for j in range(h)))
    for s in rows:
        counts = [(s & w).bit_count() for w in words]
        assert sum(counts) == q*s.bit_count()
        # Exact second moment of the sum of independent indicators.
        sizes = [((s >> (i*q)) & ((1 << q)-1)).bit_count() for i in range(m)]
        assert sum((q*c-s.bit_count())**2 for c in counts) == (
            len(words)*sum(z*(q-z) for z in sizes))
        for z in words:
            # If some column omitting z can cross to word w, then z minus
            # the row must be in w, and taking the column complement of w|z
            # witnesses the cross when s and w are disjoint.
            rem = z & ~s
            for w in words:
                if sub(rem, w) and not s & w:
                    t = full ^ (z | w)
                    assert full ^ (s | t) == w
                    assert not s & z or 8*rem.bit_count() < m
                    accepted += 1
    print("affine words, balanced rows, feasible word triples", len(words), len(rows), accepted)


def doubling():
    trials = 0
    for n in range(5, 14):
        for a in range(3, n):
            words = [3 | sum(1 << i for i in s) for s in combinations(range(2, n), a-2)]
            assert len(words) == comb(n-2, a-2)
            for slack in range(min(a // 2, n-a-1)+1):
                count = sum((words[0] | y).bit_count() <= a+slack for y in words)
                assert count == sum(comb(a-2, j)*comb(n-a, j) for j in range(slack+1))
                trials += 1
    print("doubled distance counts", trials)


def sampling():
    # d=2. The prefix computation on fixed point triples must agree with
    # independent enumeration of every word outside the affine graphs.
    q = 5
    lines = [{i: (a*i+b) % q for i in range(q)}
             for a, b in product(range(q), repeat=2)]

    def fits(assignment):
        return any(all(line[i] == v for i, v in assignment) for line in lines)

    bad = set()
    total = clear = 0
    for positions in combinations(range(q), 3):
        states = {0: {()}}
        for i in positions:
            coeff = 1
            for j in positions:
                if i != j:
                    coeff = coeff * pow(i-j, -1, q) % q
            out = {}
            for z, prefixes in states.items():
                for v in range(q):
                    out.setdefault((z+coeff*v) % q, set()).update(
                        prefix+((i, v),) for prefix in prefixes)
            states = out
        for z, words in states.items():
            for word in words:
                total += 1
                assert fits(word) == (z == 0)
                if z:
                    bad.add(word)
    for a in range(3, q+1):
        for pts in combinations(range(q), a):
            for values in product(range(q), repeat=a):
                word = tuple(zip(pts, values))
                count = sum(t in bad for t in combinations(word, 3))
                if fits(word):
                    assert not count
                else:
                    clear += 1
                    assert 3*count >= comb(a, 2)
    print("prefix assignments, inconsistent triples, clear words", total, len(bad), clear)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    certificates()
    bills()
    rectangles()
    doubling()
    endpoint()
    sampling()
