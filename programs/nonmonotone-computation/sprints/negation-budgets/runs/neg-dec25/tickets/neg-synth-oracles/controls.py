"""Finite structural controls for transfer.md and guards.md on labelled boards."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, exp


def tests(n, k):
    U = [sum(1 << (n*i + j) for i, j in enumerate(pi)) for pi in permutations(range(n))]
    all_cells = (1 << (n*n)) - 1
    V = []
    for rows in combinations(range(n), k):
        for cols in combinations(range(n), k-1):
            hole = sum(1 << (n*i + j) for i in rows for j in range(n) if j not in cols)
            V.append(all_cells ^ hole)
    assert len(set(V)) == len(V) == comb(n, k) * comb(n, k-1)
    return U, V


def fixed(n, k, w):
    U, V = tests(n, k)
    u = k*(n+1-k)
    b = n*n-w
    assert u <= w and b > n
    busy = 0
    total = 0
    for mask in range(1 << (n*n)):
        v = n*n-mask.bit_count()
        pos = [p for p in U if p & mask == p]
        neg = [X for X in V if (X & mask).bit_count() < b]
        if v <= w-u:
            assert not neg
        if pos and neg:
            assert v > w-u
            busy += 1
            total += len(pos)*len(neg)
        assert len(pos) / len(U) <= exp(-v/(2*n))
    # Each such mask costs at most the singleton-permutation exception mass.
    chosen = [U[0] | (1 << e) for e in range(n*n) if not (U[0] >> e) & 1]
    if b > n+1:
        assert all([p for p in U if p & m == p] == [U[0]] for m in chosen)
        assert all((X & m).bit_count() < b for m in chosen for X in V)
    print("fixed n,k,w, nonempty masks, sum of rectangle counts", n, k, w, busy, total)


def adaptive():
    n, k, w = 3, 2, 4
    b = n*n-w
    U, V = tests(n, k)
    full = (1 << (n*n))-1
    trials = changed = data_diffs = 0

    def evaluate(x, mask, pos, oracles=None):
        answers, queries, controls, flags = [], [], [], []

        def call(y, z):
            assert (y & x) == y
            flag = (y == x) if pos else (y.bit_count() >= b)
            # Direct majority on the promise, using its subgraph truth rule.
            actual = (int(y.bit_count() >= b) + int(pos and y == x) + int(z)) >= 2
            assert actual == (z and flag)
            controls.append(z)
            queries.append(y)
            flags.append(flag)
            ans = actual if oracles is None else (z and oracles[len(answers)])
            answers.append(ans)
            return ans

        a = call(x & mask, bool(x & 3))
        c = call(x & (full if a else full ^ mask), a or bool(x & 12))
        d = call(x & (full if c else mask), (a and c) or bool(x & 192))
        # a and c are used in multiple later gates.
        return answers + [(a or c) and (a or d)], controls, flags, queries

    for mask in range(full+1):
        for pos, boards in ((True, U), (False, V)):
            for x in boards:
                actual, z, flags, data = evaluate(x, mask, pos)
                forced = [t and f == pos for t, f in zip(z, flags)]
                worst = [pos if t else not pos for t in forced]
                assert evaluate(x, mask, pos, worst)[0] == actual
                for o in product((False, True), repeat=3):
                    if any(force and bit != pos for force, bit in zip(forced, o)):
                        continue
                    new, _, _, new_data = evaluate(x, mask, pos, o)
                    assert all((s <= t if pos else t <= s) for s, t in zip(actual, new))
                    trials += 1
                    changed += (new != actual)
                    data_diffs += (data != new_data)
    assert changed and data_diffs
    print("admissible per-input vectors, reply changes, data changes", trials, changed, data_diffs)


def load(n, k):
    U, V = tests(n, k)
    N = n*n
    full = (1 << N)-1
    u = k*(n+1-k)
    b = N-u
    assert b > n
    # At z=1 every available edge enables a copy of the whole input.
    for X in V:
        assert X.bit_count() >= b
        for e in range(N):
            if X >> e & 1:
                continue
            # Every absent bit is mandatory for negative clamps.
            assert any((P & (X | (1 << e))) == P for P in U)
    for P in U:
        for e in range(N):
            if P >> e & 1:
                assert not any(Q & (P ^ (1 << e)) == Q for Q in U)
    counts = [0] * n
    for P in U:
        assert P.bit_count() == n
        for X in V:
            difference = P & (full ^ X)
            assert difference
            for m in range(1, n+1):
                counts[m-1] += bool(difference & ((1 << (n*m))-1))
    locality = [Fraction(c, len(U)*len(V)) for c in counts]
    assert locality[0] == Fraction(u, N) and locality[-1] == 1
    print("edge sites n,k, locality by number of rows", n, k, *locality)


def groups():
    # Scale control, with smaller parameters than the asymptotic claim.
    n, k, L = 6, 2, 2
    U, V = tests(n, k)
    N = n*n
    u = k*(n+1-k)
    w = 15
    assert u <= w < L*u
    b = N-w
    col = [sum(1 << (r*n+(i % n)) for r in range(i//(n*L)*L, i//(n*L)*L+L))
           for i in range(N)]
    classes = set(col)
    assert len(classes) == N//L
    common = [sum(c for c in classes if x & c == c) for x in U+V]
    typical = 0
    for i, x in enumerate(U+V):
        pos = i < len(U)
        Y = common[i]
        if not pos:
            typical += Y.bit_count() < b
        for e in range(N):
            enable = bool(x & (1 << e))
            y = x if enable else Y
            guard = bool(y & col[e])
            reply = (x == y) if pos else (y.bit_count() >= b)
            assert (guard >= reply if pos else guard <= reply)
    assert typical == 72
    # Pair conflicts. Count negative boards witnessing f absent and e in Y.
    hist = {}
    for e, f in permutations(range(N), 2):
        witnesses = sum((Y.bit_count() < b and not (x >> f & 1) and (Y >> e & 1))
                        for x, Y in zip(V, common[len(U):]))
        assert bool(witnesses) == (col[e] != col[f])
        hist[witnesses] = hist.get(witnesses, 0) + 1
    print("block example n,k,L,w, positives, negatives, typical", n, k, L, w,
          len(U), len(V), typical)
    print("directed cell pairs by number of witnesses", sorted(hist.items()))



def reverse():
    # For every pair of forced sets compare all masks to the minimum one.
    n, k, w = 3, 2, 4
    b = n*n-w
    U, V = tests(n, k)
    table = {}
    for mask in range(1 << (n*n)):
        supply = sum(1 << i for i, p in enumerate(U) if (p & mask) == p)
        failure = sum(1 << j for j, x in enumerate(V) if (x & mask).bit_count() < b)
        table[mask] = (supply, failure)
    feasible = 0
    for left in range(1 << len(U)):
        base = 0
        for i, p in enumerate(U):
            if left >> i & 1:
                base |= p
        options = {failure for supply, failure in table.values() if left & ~supply == 0}
        for right in range(1 << len(V)):
            minimal = (right & ~table[base][1]) == 0
            assert minimal == any(right & ~f == 0 for f in options)
            feasible += minimal
    print("reverse feasible rectangles by a single mask", feasible, "of", 1 << (len(U)+len(V)))


if __name__ == "__main__":
    fixed(3, 2, 4)
    fixed(4, 2, 7)
    adaptive()
    load(4, 2)
    load(5, 3)
    groups()
    reverse()
