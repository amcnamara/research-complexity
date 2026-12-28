"""Finite exact checks for sb-anchor-price. Standard library only."""
from itertools import combinations, product
from math import isqrt


def dot(u, v):
    return u[0]*v[0] + u[1]*v[1]


def sign(z):
    return 1 if z >= 0 else -1


def column(mask, v):
    return tuple(sign(dot(a, v)) for a in mask)


def predict(table, v):
    return tuple(column(mask, v) for mask in table)


def mistake(table, target, v, i):
    for mask in table:
        a = mask[i]
        b = sign(dot(a, target))
        if b != sign(dot(a, v)):
            return v[0]+b*a[0], v[1]+b*a[1]
    return None


def encode(table, true, h):
    seq = []
    v = (0, 0)
    while True:
        for i in true:
            u = mistake(table, h, v, i)
            if u is not None:
                seq.append(i)
                v = u
                k = len(seq)
                # Norms of the integer representatives of h and each a are 5.
                assert 80*dot(h, v) >= 13*25*k
                assert dot(v, v) <= 25*k and k <= 37
                break
        else:
            return seq, v


def decode(table, seq, g):
    v = (0, 0)
    for i in seq:
        v = mistake(table, g, v, i)
        assert v is not None
    return v


def row_checks():
    h = (3, 4)  # Divide by 5. Divide the estimates by 200.
    estimates = [(120, 160), (119, 160), (120, 159)]
    for g in estimates:
        e = g[0]-120, g[1]-160
        assert dot(e, e) <= 1 and dot(g, g) <= 200**2
    vectors = [(5, 0), (-5, 0), (0, -5), (-3, 4), (3, -4), (4, -3)]
    assert all(dot(a, a) == 25 for a in vectors)
    count = repeated = different = maximum = 0
    for cells in product(vectors, repeat=6):
        table = cells[:3], cells[3:]
        reliable = [i for i in range(3) if all(
            80*abs(dot(h, mask[i])) >= 13*25 for mask in table)]
        for k in range(1, len(reliable)+1):
            for true in combinations(reliable, k):
                # The learning step needs no unanimity assumption.
                seq, v = encode(table, true, h)
                maximum = max(maximum, len(seq))
                repeated += len(set(seq)) < len(seq)
                for g in estimates:
                    assert decode(table, seq, g) == v
                    a, b = predict(table, h), predict(table, v)
                    assert all(x[i] == y[i] for x, y in zip(a, b) for i in true)
                    different += a != predict(table, g)
                    count += 1
    assert repeated and different
    print("estimate checks, repeated lists, differing raw tables, max updates",
          count, repeated, different, maximum)


def split(table, remaining, t):
    # Zero means inactive. Public order includes the tie rule for the signs.
    for mask in table:
        pair = [{i for i in remaining if mask[i] == s} for s in (-1, 1)]
        if min(map(len, pair)) > t:
            return pair
    return None


def reduce_table(table, true, t):
    n = len(table[0])
    remaining = set(range(n))
    bits = []
    while pair := split(table, remaining, t):
        b = int(bool(pair[0] & true))
        assert not pair[b] & true
        bits.append(b)
        remaining -= pair[b]
    assert true <= remaining and len(bits) <= n//(t+1)
    return bits, remaining


def follow(table, bits, t):
    remaining = set(range(len(table[0])))
    for b in bits:
        remaining -= split(table, remaining, t)[b]
    return remaining


def cut_checks():
    n = 4
    columns = list(product((-1, 0, 1), repeat=n))
    count = deletions = 0
    for table in product(columns, repeat=2):
        for j in range(1, 1 << n):
            true = {i for i in range(n) if j & (1 << i)}
            if any(len({mask[i] for i in true} - {0}) > 1 for mask in table):
                continue
            bits, kept = reduce_table(table, true, 1)
            assert follow(table, bits, 1) == kept
            assert split(table, kept, 1) is None
            count += 1
            deletions += len(bits)
    print("unanimous partial tables with true set, deletions", count, deletions)
    # All long sign words in the control. Each bit chooses which block to keep.
    blocks = 0
    for r in range(1, 9):
        table = [tuple(0 if i//4 != y else (1 if i % 4 >= 2 else -1)
                       for i in range(4*r)) for y in range(r)]
        messages = set()
        for x in product((0, 1), repeat=r):
            true = {i for i in range(4*r) if i % 4 // 2 == x[i//4]}
            bits, left = reduce_table(table, true, 1)
            assert len(bits) == r and follow(table, bits, 1) == left == true
            messages.add(tuple(bits))
            blocks += 1
        assert len(messages) == 2**r
    print("disjoint block words", blocks)


def wrong_table():
    # At column 1 the learned predictions split. Substituting raw scores
    # only at the receiver makes column 2 the first split and deletes tile 0.
    h = (3, 4)
    table = (((-5, 0),)*4,
             ((5, 0), (5, 0), (-3, 4), (-3, 4)),
             ((-5, 0), (-5, 0), (5, 0), (5, 0)))
    seq, v = encode(table, {0}, h)
    assert seq == [0] and v == (5, 0) and decode(table, seq, h) == v
    fitted = predict(table, v)
    raw = predict(table, h)
    bits, kept = reduce_table(fitted, {0}, 1)
    assert bits == [0] and kept == follow(fitted, bits, 1) == {0, 1}
    assert follow(raw, bits, 1) == {2, 3}
    print("substituting raw scores loses the true tile even at zero distance")


def overlap_checks():
    # All four tiles active. Three possible questions. Multiply by output
    # symmetry only when enumerating explicitly. Ignore irrelevant votes.
    n = 4
    pairs = list(combinations(range(n), 2))
    count = wrong = 0
    for rights in product(range(1, 8), repeat=n):
        overlaps = [(i, j) for i, j in pairs if rights[i] & rights[j]]
        for m in product((-1, 1), repeat=n):
            for s in range(1, 1 << n):
                true = {i for i in range(n) if s & (1 << i)}
                target = m[min(true)]
                if any(m[i] != target for i in true):
                    continue
                fixed = [(i, j) for i, j in overlaps if i in true or j in true]
                free = [p for p in overlaps if p not in fixed]
                questions = {z for z in (1, 2, 4) if any(rights[i] & z for i in true)}
                for guesses in product((-1, 1), repeat=len(free)):
                    votes = dict(zip(free, guesses))
                    votes.update(dict.fromkeys(fixed, target))
                    removed = {i for pair, vote in votes.items() for i in pair if m[i] != vote}
                    kept = set(range(n)) - removed
                    assert true <= kept
                    t = min(m.count(1), m.count(-1))

                    def answer(indices):
                        default = sign(sum(m[i] for i in indices))
                        exceptions = [i for i in indices if m[i] != default]
                        assert len(exceptions) <= t
                        mask = 0
                        for i in exceptions:
                            mask |= rights[i]
                        return {-default if z & mask else default for z in questions}

                    assert answer(kept) == {target}
                    wrong += answer(range(n)) != {target}
                    count += 1
    assert wrong
    print("reports tested, wrong without comparison", count, wrong)


def costs():
    # Integer version with L = ceil(log2(n+1)) and t = ceil(sqrt(n/L)).
    sizes = set(range(1, 10001))
    sizes.update(2**a + i for a in range(1, 513) for i in (-1, 0, 1))
    for n in sorted(sizes):
        length = n.bit_length()
        t = 1+isqrt((n-1)//length)
        assert 1 <= t <= n and (t-1)**2*length < n <= t*t*length
        assert (37*length+n//(t+1))**2 <= 38**2*n*length
        assert (1+t*length)**2 <= 9*n*length
    print("sizes for the integer budget", len(sizes))


def price_checks():
    # For h >= m, the actual row can always be drawn at the truncation
    # boundary. Test integer ceilings also when the aspect ratio is odd.
    bound = 0
    for D in (1, 2, 3, 5, 16, 35, 64):
        for a in range(D, D+100):
            m = 1 << a
            h = (a*m+D-1)//D
            n = 4*h*m
            assert h >= m and (h-1)*D < a*m <= h*D
            assert n//4-m+1 >= n//8 and n >= m*m
            assert 2*h <= n and n//4 == h*m
            assert 2*a <= (n+1).bit_length() <= 2*a+4+a.bit_length()
            bound += 1
    # Given 4t true tiles and at most t left, loss is at least 3t.
    # Check the Markov certificate for all possible integer counts.
    cases = 0
    for t in range(1, 129):
        for remaining in range(4*t+1):
            assert 3*t*(remaining <= t) <= 4*t-remaining
            cases += 1
    print("aspect ratios and sizes, block loss cases", bound, cases)


if __name__ == "__main__":
    row_checks()
    cut_checks()
    wrong_table()
    overlap_checks()
    costs()
    price_checks()
