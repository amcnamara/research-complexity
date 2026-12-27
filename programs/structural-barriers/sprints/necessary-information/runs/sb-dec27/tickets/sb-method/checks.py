"""Finite checks for barrier.md. Run with Python 3.12+ and assertions enabled."""

from collections import Counter
from itertools import product



def bits(z, n):
    return tuple((z >> i) & 1 for i in range(n))


def address(i, size):
    return bits(1 << i, size)


def valid_word(I, J, y):
    return I + J + y + J[::-1] + I[::-1]


def positives(A, b):
    m = len(A)
    for i in range(2 * m):
        for j in range(2 * b):
            wanted = (A[i // 2] >> (j // 2) ^ i ^ j) & 1
            for v in range(1 << m):
                if v.bit_count() % 2 == wanted:
                    yield valid_word(address(i, 2*m), address(j, 2*b), bits(v, m))


def decide(A, b, w):
    m = len(A)
    p = 2*m + 2*b
    if len(w) != 2*p + m or w[-p:][::-1] != w[:p]:
        return False
    I, J = w[:2*m], w[2*m:p]
    if sum(I) != 1 or sum(J) != 1:
        return False
    i, j = I.index(1), J.index(1)
    return not ((sum(w[p:p+m]) ^ i ^ j ^ (A[i//2] >> (j//2))) & 1)


def view_check():
    b, m = 2, 4
    p, n = 2*m + 2*b, 5*m + 4*b
    ref = set(positives([0]*m, b))

    # These maximal projections cover every permitted coordinate set.
    projections = [{p+j} for j in range(m)]
    for block in [range(2*m), range(2*m, p)]:
        projections.append(set(block) | {n-1-i for i in block})

    def marginals(words):
        return [Counter(tuple(x for j, x in enumerate(w) if j not in mask)
                        for w in words) for mask in projections]

    prior = marginals(ref)
    cuts = matched = labelled = 0
    for A in product(range(1 << b), repeat=m):
        words = set(positives(A, b))
        assert len(words) == len(ref) == 4*m*b*(1 << (m-1))
        assert marginals(words) == prior
        matched += len(prior)

        # Products of the two tree bijections. Compare the entire support,
        # which fixes every zero as well. No permutations are fitted by search.
        def flip(x, rev):
            q = len(x) - (p+m) if rev else p
            if not 0 <= q < len(x):
                return x
            start = x[::-1] if rev else x
            I, J = start[:2*m], start[2*m:p]
            if sum(I) != 1 or sum(J) != 1:
                return x
            d = (A[I.index(1)//2] >> (J.index(1)//2)) & 1
            return x[:q] + (x[q] ^ d,) + x[q+1:]

        left = {w: flip(w, False) for w in words}
        right = {w: flip(w, True) for w in words}
        for j in range(n+1):
            # Shortening the words from the cut preserves the restricted maps.
            image = {left[w][:j] + right[w][j:] for w in words}
            assert image == ref
            cuts += 1
        for w in words:
            for j in (0, p, p+1, n-1, n):
                assert flip(w[:j], False) == left[w][:j]
                assert flip(w[j:], True) == right[w][j:]
        # A fixed payload plus two address bits recovers each label.
        counts = Counter((w[:2*m].index(1), w[2*m:p].index(1))
                         for w in words if not any(w[p:p+m]))
        for i in range(m):
            for j in range(b):
                assert counts[2*i, 2*j] == 1 - (A[i] >> j & 1)
                labelled += 1
        rows = {}
        for w in words:
            rows.setdefault(w[2*m:p] + w[p+m:p+m+2*b], set()).add(
                w[:2*m] + w[p:p+m] + w[-2*m:])
        columns = {tuple(((a >> j) & 1) ^ sign for a in A)
                   for sign in (0,1) for j in range(b)}
        assert len(set(map(frozenset, rows.values()))) == len(columns)
    print(f"cuts={cuts} maximal projections={matched} orientation checks={labelled}")


def spans(b, D):
    """Map each reachable b-bit column sum to one coefficient word."""
    table = {0: 0}
    yield table
    for h in range(2*b):
        col = (D >> h) & ((1 << b) - 1)
        additions = {v ^ col: c | (1 << h) for v, c in table.items()}
        table = additions | table
        yield table


def chart(b, D):
    history = list(spans(b, D))
    if len(history[-1]) != 1 << b:
        return None
    result = {}
    for mask in range(1 << b):
        for length, stage in enumerate(history):
            projected = {v & mask: (c, v) for v, c in stage.items()}
            if len(projected) == 1 << mask.bit_count():
                result[mask] = length, projected
                break
    return result


def mean_check():
    for b in range(1, 5):
        total = [0] * (1 << b)
        full = 0
        for D in range(1 << (3*b-1)):
            columns = list(spans(b, D))
            # Rank checks are by span enumeration. Test the underlying
            # triangular count separately for every nonzero dependence.
            if len(columns[-1]) == 1 << b:
                full += 1
                for mask in range(1 << b):
                    t = next(t for t, c in enumerate(columns)
                             if len({z & mask for z in c}) == 1 << mask.bit_count())
                    total[mask] += t - mask.bit_count()
        for mask in range(1, 1 << b):
            counts = Counter(sum((((D >> h) & mask).bit_count() % 2) << h
                                 for h in range(2*b)) for D in range(1 << (3*b-1)))
            assert len(counts) == 1 << (2*b) and set(counts.values()) == {1 << (b-1)}
        assert max(total) <= 4*full
        print(f"b={b} full rank={full} maximum mean excess={max(total)}/{full}")


def complete(b, spec, bank):
    for D, table in bank:
        if table is None:
            continue
        records, A = [], []
        for mask, v in spec:
            size, lookup = table[mask]
            c, row = lookup[v]
            assert row & mask == v
            records.append(bits(c, size))
            A.append(row)
        if sum(map(len, records)) <= sum(mask.bit_count() for mask, _ in spec) + 4*len(spec):
            return A, bits(D, 3*b-1), records
    raise AssertionError("No short common representation")


def partial_check():
    b, m = 2, 4
    bank = [(D, chart(b, D)) for D in range(1 << (3*b-1))]
    specs = [(mask, v) for mask in range(1 << b) for v in range(1 << b) if v & ~mask == 0]
    by_cost = Counter()
    for spec in product(specs, repeat=m):
        A, D, rows = complete(b, spec, bank)
        for i, c in enumerate(rows):
            for j in range(b):
                assert (A[i] >> j & 1) == sum(x*D[h+j] for h, x in enumerate(c)) % 2
        by_cost[sum(mask.bit_count() for mask, _ in spec)] += 1
    assert sum(by_cost.values()) == 3**(m*b)
    print("partial tables by revealed count", sorted(by_cost.items()))


if __name__ == "__main__":
    view_check()
    mean_check()
    partial_check()
