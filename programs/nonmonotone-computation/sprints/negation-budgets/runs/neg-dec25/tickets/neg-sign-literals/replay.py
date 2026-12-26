"""Finite controls for (1)–(13). Only the Python standard library is used."""

from itertools import combinations, product
from random import Random


def vote_counts():
    controls = addresses = 0
    for k in range(17):
        for a, b, h, high in product(range(k + 1), range(k + 1), range(8), (0, 1)):
            if a > b or k + h == 0:
                continue
            original = a + h if high else b
            cuts = range(1, k + h + 1)
            up = sum(j <= b or (high and j <= a + h) for j in cuts)
            low = sum(j <= a + h and (high or j <= b) for j in cuts)
            assert up - original == high * max(b - a - h, 0)
            assert original - low == (1 - high) * max(b - a - h, 0)
            controls += 1
    for l in (1, 2, 3):
        k = 1 << l
        N = 2 * k + 3
        margins = []
        for selectors in product(range(4), repeat=l):
            d = int(3 in selectors)
            active = [
                all(p & (1 << (i >> j & 1)) for j, p in enumerate(selectors))
                for i in range(k)
            ]
            F = d or any(active)
            for y, high in product(range(1 << k), (0, 1)):
                on = [e and not (y >> i & 1) for i, e in enumerate(active)]
                votes = [d or (e and not high) for e in on]
                before = sum(votes) + high
                after = (d or high or any(on)) + (k - 1) * d + (d and high)
                assert before == after
                margins.append((2 * F - 1) * (2 * (before + k + 2 * F) - N))
                addresses += 1
        assert min(margins) == 1
    return controls, addresses


def table(gates, n, marked):
    """DAG order. Raw bits implicitly occupy slots 0 through n-1."""
    scopes = [(1 << i) & ~marked for i in range(n)]
    for _, a, b in gates:
        scopes.append(scopes[a] | scopes[b])
    border = [0] * len(scopes)
    for v in reversed(range(n, len(scopes))):
        op, a, b = gates[v - n]
        for child, other in ((a, b), (b, a)):
            extra = scopes[other] if op == "&" else 0
            border[child] |= (border[v] | extra) & scopes[child]

    def run(x):
        states = [
            {(border[i], scopes[i].bit_count())} if x >> i & 1 else set()
            for i in range(n)
        ]
        for v, (op, a, b) in enumerate(gates, n):
            if op == "|":
                values = {(t & border[v], q) for t, q in states[a] | states[b]}
            else:
                values = {
                    ((s | t) & border[v], p + q - (s & t).bit_count())
                    for (s, p), (t, q) in product(states[a], states[b])
                }
            states.append(values)
        return {q for _, q in states[-1]}

    return run


def direct_proofs(gates, n):
    """All supports explicitly, with no boundary compression."""
    sets = [{1 << i} for i in range(n)]
    for op, a, b in gates:
        if op == "|":
            sets.append(sets[a] | sets[b])
        else:
            sets.append({s | t for s, t in product(sets[a], sets[b])})
    return sets[-1]


def check_dag(gates, n, marked, t, top):
    run = table(gates, n, marked)
    supports = direct_proofs(gates, n)
    words = range(1 << n)
    B = [any(p & ~x == 0 for p in supports) for x in words]
    A = [B[x] and top(x) for x in words]
    f = [A[x] or (B[x] and x.bit_count() < t) for x in words]
    falls = 0
    for x in words:
        for i in range(n):
            y = x | (1 << i)
            edge = B[x] and not A[y] and x.bit_count() < t <= y.bit_count()
            assert edge == (f[x] and not f[y])
            if edge:
                falls |= 1 << i
    exact = True
    for x in words:
        costs = run(x)
        assert costs == {(p & ~marked).bit_count() for p in supports if p & ~x == 0}
        vote = A[x] or any(q + (x & marked).bit_count() < t for q in costs)
        upper = any(f[y] for y in words if y & ~x == 0 and not (x ^ y) & marked)
        assert vote == upper
        exact &= f[x] == vote
    assert exact == (falls & ~marked == 0)
    return falls


def gate_checks():
    rng = Random(3721)
    words = 0
    for n in range(2, 7):
        for _ in range(20):
            gates = [(rng.choice("&|"), rng.randrange(v), rng.randrange(v))
                     for v in range(n, n + 12)]
            t = rng.randrange(1, n + 1)
            flags = rng.randrange(1 << n)
            for j in range(1 << n):
                check_dag(gates, n, j, t, lambda x: bool(x & flags))
                words += 1 << n
    # Board control in the supplied grouped syntax, with the tenth bit marked.
    gates = []

    def add(op, a, b):
        slot = len(gates) + 10
        gates.append((op, a, b))
        return slot

    clauses = []
    for i in range(3):
        for start, step in ((3 * i, 1), (i, 3)):
            clauses.append(add("|", start, add("|", start + step, start + 2 * step)))
    node = clauses[0]
    for other in clauses[1:]:
        node = add("&", node, other)
    assert check_dag(gates, 10, 512, 4, lambda x: (x & 511).bit_count() >= 4) == 512
    return words, 1024


def packing():
    S, Z, O = (sum(1 << (i - 1) for i in t)
               for t in ((1, 2, 3), (1, 4, 5), (2, 4, 6)))
    letters = (S, Z, O)
    for a, b, i in product(letters, letters, range(6)):
        assert a == b or a & ~(b | (1 << i))
    for a, b, c in product(letters, repeat=3):
        assert a in (b, c) or a & ~(b | c)

    # Two bits and one witness. The verifier may lose truth on a larger input.
    r, m = 3, 6

    def verify(z, w):
        return (z == 1 and not w) or (z & 2 and w)

    def code(blocks):
        return sum(t << (6 * j) for j, t in enumerate(blocks))

    accepted = set()
    for labels in product(letters, repeat=m):
        bits = [int(t == O) for t in labels if t != S]
        if len(bits) <= 1 or (len(bits) == r and verify(bits[0] + 2 * bits[1], bits[2])):
            accepted.add(code(labels))

    def upper(x, j):
        return any(not a & ~x and not (a ^ x) & j for a in accepted)

    for i in range(6 * m):
        bit = 1 << i
        a = next(y for y in accepted if not y & bit)
        assert upper(a, bit) and not upper(a | bit, bit)
    layouts = 0
    for picked in combinations(range(m), r):
        marked = code(0 if j in picked else 63 for j in range(m))
        for z in range(4):
            blocks = [S] * m
            for j, pos in enumerate(picked):
                blocks[pos] = Z | (O if j == 2 or z >> j & 1 else 0)
            x = code(blocks)
            target = any(verify(z, w) for w in (0, 1))
            assert upper(x, 0) == upper(x, marked) == target
            layouts += 1
    return len(accepted), 6 * m, layouts


if __name__ == "__main__":
    print("Counts, address words:", vote_counts())
    print("Gate table words, board words:", gate_checks())
    print("Accepted codes, marked drops, projected words:", packing())
