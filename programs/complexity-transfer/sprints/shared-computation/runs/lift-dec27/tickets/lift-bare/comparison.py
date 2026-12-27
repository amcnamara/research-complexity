"""Structural rank and exact identity controls on small bare triangles."""
from collections import Counter, defaultdict
from itertools import product


def rules(n):
    b = n*(n+1)//2
    yield {0: 0}
    for t in range(n-1):
        for i in range(t*(t+1)//2, (t+1)*(t+2)//2):
            yield {i: 1, i+t+1: 0, i+t+2: 0}
    for j in range(b-n, b):
        yield {j: 1}


def polynomial(n):
    b = n*(n+1)//2
    p = []
    for s in range(1 << b):
        row = 1 & s
        for t in range(1, n):
            row = (row | row << 1) & (s >> (t*(t+1)//2))
        p.append((-1)**(b-s.bit_count()) if row else 0)
    for i in range(b):
        for s in range(1 << b):
            if s >> i & 1:
                p[s] += p[s ^ (1 << i)]
    return p


def binary_rank(columns):
    basis = {}
    for v in columns:
        while v:
            k = v.bit_length()
            if k not in basis:
                basis[k] = v
                break
            v ^= basis[k]
    return len(basis)


def field_rank(columns, prime):
    if prime == 2:
        return binary_rank(sum((a % 2) << j for j, a in enumerate(c)) for c in columns)
    basis = {}
    for c in columns:
        v = [a % prime for a in c]
        while any(v):
            k = next(j for j, a in enumerate(v) if a)
            if k not in basis:
                basis[k] = [x*pow(v[k], -1, prime) % prime for x in v]
                break
            v = [(x-v[k]*y) % prime for x, y in zip(v, basis[k])]
    return len(basis)


def rectangles(n, complementary):
    # All nonempty Alice subsets, with the largest compatible Bob subset.
    b = n*(n+1)//2
    p = polynomial(n)
    xs = list(product(range(2), repeat=b))
    ys = list(product((1, 2) if complementary else range(4), repeat=b))
    z = [[sum(((y[i] >> x[i]) & 1) << i for i in range(b)) for x in xs] for y in ys]
    matrices = [sum((p[w] % 2) << j for j, w in enumerate(col)) for col in z]
    stats = []
    for rule in rules(n):
        allowed = [sum(all(w >> i & 1 == u for i, u in rule.items()) << j
                       for j, w in enumerate(col)) for col in z]
        maximal = set()
        best = 0
        for X in range(1, 1 << len(xs)):
            Y = [j for j, rowset in enumerate(allowed) if rowset & X == X]
            if not Y:
                continue
            positions = {i: {x[i] for k, x in enumerate(xs) if X >> k & 1}
                         for i in rule}
            full = sum(all(x[i] in ps for i, ps in positions.items()) << k
                       for k, x in enumerate(xs))
            assert all(allowed[j] & full == full for j in Y)
            if complementary:
                assert all(len(ps) == 1 for ps in positions.values())
            maximal.add(full)
            best = max(best, binary_rank(matrices[j] & X for j in Y))
        assert len(maximal) == (2 if complementary else 3)**len(rule)
        stats.append((len(maximal), best))
    print("complementary" if complementary else "full", binary_rank(matrices), stats)
    assert binary_rank(matrices) == 1 << b
    assert [v for _, v in stats] == [0]*(b+1-n) + [2]*n


def word_rank(n, m, primes):
    b = n*(n+1)//2
    p = polynomial(n)
    xs = list(product(range(m), repeat=b))
    ys = list(product(range(m+1), repeat=b))
    z = [[sum((a != b_) << i for i, (a, b_) in enumerate(zip(x, y)))
          for x in xs] for y in ys]
    ranks = defaultdict(list)
    for j in [-1, *range(b-n, b)]:
        leaf = 0 if j < 0 else 1 << j
        # Recover supports of P with the indicated leaf set to one.
        coefficients = [p[w | leaf] for w in range(1 << b)]
        for i in range(b):
            for w in range(1 << b):
                if w >> i & 1:
                    coefficients[w] -= coefficients[w ^ (1 << i)]
        expect = sum((m-1)**w.bit_count() for w in range(1 << b)
                     if any(c and w & s == w for s, c in enumerate(coefficients)))
        for prime in primes:
            value = field_rank(([p[w | leaf] for w in col] for col in z), prime)
            assert value == expect
            if j >= 0:
                # Strongest legal leaf rectangle. Bob gives the spare symbol.
                actual = field_rank(([p[w] for w in col]
                                     for y, col in zip(ys, z) if y[j] == m), prime)
                assert actual == value
            ranks[prime].append(value)
    print("word side", n, "alphabet", m, "global then leaves", dict(ranks))


def cheap(n, cut, complementary):
    # One top table on Bob's side, one bottom address on Alice's side.
    b = n*(n+1)//2
    k = cut*(cut+1)//2
    tables = (1, 2) if complementary else range(4)
    xs = [x+(a,)*(b-k) for x in product(range(2), repeat=k) for a in range(2)]
    ys = [(t,)*k+y for t in tables for y in product(tables, repeat=b-k)]
    counts = Counter()
    rows, cols = defaultdict(set), defaultdict(set)
    for x, y in product(xs, ys):
        w = [(t >> a) & 1 for a, t in zip(x, y)]
        i, transcript = 0, [y[0], x[-1]]
        label = 0
        if w[0]:
            for t in range(n):
                if t == cut-1:
                    transcript.append(i)
                if t == n-1 or not (w[i+t+1] or w[i+t+2]):
                    label = i+1
                    break
                i += t+1+(not w[i+t+1])
        assert all(w[i] == u for i, u in list(rules(n))[label].items())
        key = (*transcript, label)
        counts[key] += 1
        rows[key].add(x)
        cols[key].add(y)
    assert all(counts[key] == len(rows[key])*len(cols[key]) for key in counts)
    assert len(counts) <= 2*len(tables)*(cut+1)*(b+1)
    print("cheap", n, cut, complementary, len(xs), len(ys), len(counts))


if __name__ == "__main__":
    for mode in (False, True):
        rectangles(2, mode)
        cheap(3, 2, mode)
    cheap(4, 2, True)
    for m in (2, 3, 4):
        word_rank(2, m, (2, 3, 5))
    word_rank(3, 2, (2, 3))
    word_rank(3, 3, (2,))
