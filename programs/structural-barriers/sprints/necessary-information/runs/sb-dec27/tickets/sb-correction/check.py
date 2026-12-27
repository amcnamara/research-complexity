"""Finite controls for correction.md and replay.md. Run with python3 -B check.py."""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def bits(column, x):
    return (column >> x) & 1


def named(a):
    # Column zero is the most significant digit. In a monomial the low bit
    # of its mask is the LAST digit, also the low bit of a numeric row name.
    m = 1 << a
    return tuple(sum(bits(x, t) << x for x in range(m)) for t in reversed(range(a))) + (0,)


def legal(table, a):
    full = (1 << (1 << a)) - 1
    assert table[:a+1] == named(a)
    assert all(0 <= z <= full for z in table)
    assert len({min(z, z ^ full) for z in table}) == len(table)


def histogram(table, a, positions):
    return Counter(tuple(bits(table[z], x) for z in positions) for x in range(1 << a))


def observations(A, B, a, order):
    # Explicitly flip each selected column in both polarities. Adding flipped
    # rows amounts to adding the histogram for the opposite polarity.
    count = 0
    for r in range(1, order + 1):
        for J in combinations(range(len(A)), r):
            U, V = (histogram(C, a, J) for C in (A, B))
            for pattern in product(range(2), repeat=r):
                other = tuple(1 - b for b in pattern)
                assert U[pattern] == V[pattern]
                assert U[pattern] + U[other] == V[pattern] + V[other]
                count += 1
    return count


def submasks(x):
    y = x
    while y:
        yield y
        y = (y - 1) & x
    yield 0


def sign(x):
    return 1 - 2 * (x.bit_count() % 2)


def polynomials(A, B, a, k, stats):
    """Compute even omitted coefficients, then use only the prescribed masks."""
    m = 1 << a
    data = range(a + 1, len(A))
    delta = {}
    toggle = {}
    for j in (1, 2):
        for J in combinations(data, j):
            p, q = J[0], J[-1]
            left, right = A[p] & A[q], B[p] & B[q]
            D = [bits(right, x) - bits(left, x) for x in range(m)]
            program = []
            for S in range(m):
                b = sign(S) * sum(D[y] for y in submasks(S))
                if S.bit_count() + k >= a + j:
                    assert b == 0
                elif b:
                    program.append((S, b))
                    if S.bit_count() == a - k + j - 1:
                        stats["attained", j] += 1
            for x in range(m):
                v = sum(b for S, b in program if S & x == S)
                assert v * sign(x) == D[x]
                delta[x, p, q] = delta[x, q, p] = (0, 1, -1)[sign(x) * v % 3]
                if j == 1:
                    toggle[x, p] = v % 2
                    assert toggle[x, p] == bits(A[p] ^ B[p], x)
    recovered = {}
    for x in range(m):
        for i in data:
            t = delta[x, i, i]
            if t:
                for z in data:
                    pair = delta[x, i, z]
                    b = pair if t == 1 else delta[x, z, z] - pair
                    assert b == bits(B[z], x)
                    assert b - delta[x, z, z] == bits(A[z], x)
                    recovered[x, z] = b
                    if b and delta[x, z, z] == 0:
                        stats["unchanged one", t] += 1
    return toggle, recovered


def exhaustive(stats):
    # At order two, weights and intersections determine every named pattern.
    a = 3
    prefix = named(a)
    admissible = [z for z in range(256) if z not in prefix and z ^ 255 not in prefix]
    groups = {}
    seen = 0
    for u, v in permutations(admissible, 2):
        if u ^ v == 255:
            continue
        B = prefix + (u, v)
        key = tuple((z & w).bit_count() for z in (u, v) for w in B)
        A = groups.setdefault(key, B)
        if A != B:
            polynomials(A, B, a, 2, stats)
        seen += 1
    print("a=3 ordered tables, profiles, comparisons:", seen, len(groups), seen - len(groups))
    assert (seen, len(groups)) == (61008, 31009)


def matched(a, w, F, mixed=False):
    m = 1 << a
    n = m // 4
    assert 2 <= w <= n and 0 <= F < 1 << n
    odd = sum((x.bit_count() % 2) << x for x in range(2 * n))
    half = (1 << (2 * n)) - 1
    common = (F << (2 * n)) | (3 << (3 * n))
    suffix = (common,) + tuple(1 << (3 * n + j) for j in range(2, w))

    def row_table(active):
        extra = ()
        if mixed:
            # A second changing column and a shared nonzero bit on changed
            # rows. The latter depends on the second digit to test the cutoff.
            extra = (active | (1 << (3 * n)), (half & named(a)[1]) | (1 << (3 * n + 1)))
        table = named(a) + (active,) + extra + suffix
        legal(table, a)
        return table

    return row_table(odd), row_table(half ^ odd)


def address(strip):
    return strip.index(1) if sum(strip) == 1 else None


def decision(table, a, word):
    m, c = 1 << a, len(table)
    if len(word) != 5 * m + 4 * c:
        return False
    pivot = 2 * (m + c)
    if word[:pivot] != word[:-pivot-1:-1]:
        return False
    i, j = address(word[:2*m]), address(word[2*m:pivot])
    if i is None or j is None:
        return False
    return (sum(word[pivot:pivot+m]) ^ i ^ j ^ bits(table[j//2], i//2)) % 2 == 0


def implementation(A, a, toggle, recovered, order, counters):
    """Return a functional test of the layout, independent of the movement proof."""
    m, c = 1 << a, len(A)
    pivot, n = 2 * (m + c), len(order)
    pos = [0] * n
    for p, slot in enumerate(order):
        pos[slot] = p
    changed = [i for i in range(2*m) if (i//2, a+1) in recovered]
    paired = [p for i in changed for p in (i, n-1-i)]
    other = set(range(2*m)) - set(changed)
    I = sorted(pos[i] for i in other)
    L = sorted(pos[n-1-i] for i in other)
    J = [p for j in range(2*m, pivot) for p in (j, n-1-j)]
    layout = paired + [order[p] for p in I + L] + J + list(range(pivot, pivot+m))
    assert sorted(layout) == list(range(n))

    def evaluate(stream):
        if len(stream) != n:
            return False
        p = len(paired)
        r = p + len(I) + len(L)
        hits, cols = stream[:p:2], stream[r:n-m:2]
        if hits != stream[1:p:2] or cols != stream[r+1:n-m:2] or sum(hits) > 1:
            return False
        j = address(cols)
        if j is None:
            return False
        parity = sum(stream[-m:]) % 2
        if any(hits):
            if any(stream[p:r]):
                return False
            i = changed[hits.index(1)]
            z, x = j // 2, i // 2
            target = recovered[x, z] if z > a else bits(A[z], x)
            counters["changed"] += 1
            return (parity ^ i ^ j ^ target) % 2 == 0
        h = address(stream[p:p+len(I)])
        t = address(stream[p+len(I):r])
        if h is None or t is None:
            return False
        slots = {I[h], L[t], pos[2*m+j], pos[n-1-2*m-j]}
        if parity:
            slots.add(pos[pivot])
        virtual = [int(p in slots) for p in range(n)]
        counters["replay"] += 1
        counters["bad mirror replay"] += int(order[I[h]] + order[L[t]] != n - 1)
        return decision(A, a, [virtual[pos[i]] for i in range(n)])

    def check(B, raw):
        expected = decision(B, a, raw)
        stream = [raw[i] for i in layout]
        assert evaluate(stream) == expected
        if expected:
            assert not evaluate(stream[:-1]) and not evaluate(stream + [0])
            counters["length faults"] += 2
        # OR each signed pair, then OR right-child indicators at each level.
        x = 0
        for i, hit in enumerate(raw[:2*m]):
            if hit:
                x |= i//2
        flip = any(raw[2*m+j] and toggle.get((x, j//2), 0) for j in range(2*c))
        fed = raw.copy()
        fed[pivot] ^= int(flip)
        assert decision(A, a, fed) == expected
        counters["words"] += 1

    assert not evaluate([])
    return check


def streams(A, B, a, stats):
    toggle, recovered = polynomials(A, B, a, 3*a//4, stats)
    m, c = 1 << a, len(A)
    n = 5*m + 4*c
    pivot = 2*(m+c)
    rng = Random(182)
    canonical = list(range(n))
    shuffled = rng.sample(canonical, n)
    layouts = [canonical, canonical[::-1], shuffled]
    tally = Counter()
    checks = [implementation(A, a, toggle, recovered, order, tally) for order in layouts]
    for i, j, parity in product(range(2*m), range(2*c), range(2)):
        word = [0] * n
        for t in (i, 2*m+j):
            word[t] = word[n-1-t] = 1
        word[pivot:pivot+m] = [rng.randrange(2) for _ in range(m)]
        word[pivot] ^= (sum(word[pivot:pivot+m]) % 2) ^ parity
        for test in checks:
            test(B, word)
        if parity == 0:
            # Empty/multiple fields with intact mirrors, broken copies,
            # and a one-hot row mirror naming a different row or sign.
            for slots in ((i, n-1-i), (i^1, n-1-(i^1)), (2*m+j, n-1-2*m-j),
                          (2*m+(j^1), n-1-2*m-(j^1)), (n-1-2*m-j,), (i,),
                          (n-1-i, n-1-(i^2)), (n-1-i, n-1-(i^1)),
                          (n-1-i, n-1-(i^m))):
                bad = word.copy()
                for t in slots:
                    bad[t] ^= 1
                assert not decision(B, a, bad)
                for test in checks:
                    test(B, bad)
    assert min(tally["changed"], tally["replay"], tally["bad mirror replay"]) > 0
    return tally


def check_halving(a):
    m = 1 << a
    r = (a - 1).bit_length()
    h = m >> r
    for x in range(m):
        # Physical marks include absent rows. The loop emits low bits first.
        marked = [i < x % h for i in range(h)]
        low = []
        for _ in range(a - r):
            odd = False
            for i, value in enumerate(marked):
                if value:
                    marked[i] = odd
                    odd = not odd
            low.append(int(odd))
        high = x // h
        assert not any(marked)
        assert high * h + sum(d << i for i, d in enumerate(low)) == x


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    stats = Counter()
    exhaustive(stats)
    assert all(stats["attained", j] for j in (1, 2))
    assert all(stats["unchanged one", t] for t in (-1, 1))
    print("cutoff and shared-one witnesses:", dict(stats))
    for a in range(2, 12):
        check_halving(a)
    print("halving: all rows for a=2 through 11")
    counters = Counter()
    observations_checked = 0
    for a in (4, 5, 6):
        n = 1 << (a-2)
        for F in (0, (1 << n)-1, Random(a).getrandbits(n)):
            A, B = matched(a, 4, F)
            observations_checked += observations(A, B, a, a-1)
            # Last a-1 digits with the changing column detect order a.
            J = tuple(range(1, a)) + (a+1,)
            assert histogram(A, a, J) != histogram(B, a, J)
            for i in range(n):
                m, c = 1 << a, len(A)
                word = [0] * (5*m+4*c)
                for t in (2*(2*n+i), 2*m+2*(a+2)):
                    word[t] = word[-t-1] = 1
                word[2*m+2*c] = 1
                assert decision(A, a, word) == decision(B, a, word) == bits(F, i)
            polynomials(A, B, a, 3*a//4, stats)
        for mixed in (False, True):
            A, B = matched(a, 3, Random(40+a).getrandbits(n), mixed)
            observations_checked += observations(A, B, a, 3*a//4)
            counters.update(streams(A, B, a, stats))
            counters.update(streams(B, A, a, stats))
    print("pattern and doubled-pattern comparisons:", observations_checked)
    print("layout controls:", dict(counters))


if __name__ == "__main__":
    main()
