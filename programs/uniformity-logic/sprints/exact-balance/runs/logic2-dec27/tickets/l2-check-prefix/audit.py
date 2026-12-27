"""Finite arithmetic controls for the unary length fields and delayed cuts.

No interpreter, graph test, estimator or hard language is implemented.
Run with assertions enabled in Python 3.
"""

from bisect import bisect_right
from itertools import product


def unary(i):
    return "1" * i + "0"


def possible_suffixes(bits):
    # Exhaust exactly all framed suffixes of a given length by concatenation.
    # Do not parse an index or assume its table is valid.
    return sorted(
        (int(unary(r) + format(w, f"0{r}b") + "1" * a, 2) if r else (1 << a) - 1, a)
        for r in range((bits - 1) // 2 + 1)
        for w in range(1 << r)
        for a in [bits - 1 - 2*r]
    )


def layouts():
    # Two actual headers with no rows (initially accepting and rejecting).
    # The last two synthetic fields exercise carries and the last possible neighbor.
    examples = ["".join(map(unary, [q, 1, 3, 0])) for q in (1, 2)]
    examples.extend(["0010111", "11110"])
    total = pairs = losses = 0
    parities = set()
    for e, bits in product(examples, range(5, 16)):
        k, width = len(e), 1 << bits
        ell = 2*k + 1 + bits
        J = 1 << ell
        A = int("1" + unary(k) + e, 2) * width
        successor = format(int(e, 2) + 1, f"0{k}b")
        assert A + width == int("1" + unary(k) + successor, 2) * width
        assert J <= A < A + 2*width <= 2*J
        suffixes = possible_suffixes(bits)
        all_legal = [j for j, _ in suffixes]
        # An adversary can already put an empty word at the last position
        # in the first half. Strict exclusion of that position matters.
        assert all_legal[0] == width//2 - 1
        assert all_legal[1] >= width//2
        assert len(set(all_legal)) == len(all_legal)
        for minimum in range(bits - 4):
            a = minimum + (ell - minimum) % 2
            parities.add(a-minimum)
            r = (ell-2-a)//2 - k
            W = 1 << r
            ap = [j for j, deadline in suffixes if deadline == a]
            assert r >= 2 and len(ap) == W and min(ap) >= width//2
            assert ap == list(range(ap[0], ap[0] + W*(1 << a), 1 << a))
            for c, d in ((1, 1), (5, 2), (3, 4)):
                def size(j):
                    return 2*c*(2*j + 4 + (j+2)**d)**2

                p = 2*d
                Q = width * J**(p-1) // 4
                left, right = size(A), size(A+width)
                assert left + Q <= size(A+width//4) < right
                assert right + Q <= size(A+width+width//4) < size(2*J)
                # Allow every legal suffix in the neighbor, including empty.
                # Baseline and later totals include arbitrary outside hits.
                for current in ([], ap, all_legal):
                    hits = ([size(A-1)] + [size(A+j) for j in current]
                            + [size(A+width+j) for j in all_legal] + [size(A+2*width)])
                    for i, j in product((0, Q-1), repeat=2):
                        u = bisect_right(hits, left+i)
                        v = bisect_right(hits, right+j)
                        assert u == 1 and v-u == len(current)
                        pairs += 1
                    # Negative control. Reaching the empty word in the next
                    # bin would add one spurious hit, even for an empty bin.
                    assert bisect_right(hits, size(A+width+width//2-1)) == 2+len(current)
                h0 = (2*c*(8+4**d)**2-1).bit_length()
                for residue in range(p):
                    h = p*ell + h0 + residue
                    assert size(2*J) <= 1 << h
                    assert (h-h0)//p == ell
                    assert W//4 == 1 << (r-2)
                    assert h-2*p*(r-2) == h0 + residue + p*(2*k+a+6)
                    assert Q//2 == 1 << (h-h0-residue-2*k-4)
                    losses += 1
                total += 1
    assert parities == {0, 1}
    return total, pairs, losses


def errors():
    # A small independent rectangle, W = 8, Q = 4. Errors can be signed.
    # Include a horizon-dependent common shift of arbitrary magnitude.
    W, Q = 8, 4
    shifts = [-10**24, 0, 10**25]
    patterns = failures = 0
    min_bad = {0: 2*Q, 1: 2*Q}
    for truth, gap in [(0, 0), (1, W), (1, W+1)]:
        for e in product((-3, -2, -1, 0, 1, 2, 3), repeat=2):
            # A common shift cancels, but it still counts in the errors.
            for shift in shifts:
                assert (gap+e[1]+shift)-(e[0]+shift) == gap+e[1]-e[0]
        for row in product((-5, -2, 0, 2, 4), repeat=2*Q):
            votes = sum(gap + row[Q+i] - row[i] >= W//2 for i in range(Q))
            patterns += 1
            if (2*votes >= Q) != truth:
                failures += 1
                bad = sum(abs(x) >= W//4 for x in row)
                assert bad >= Q//2 and 4*sum(map(abs, row)) >= W*Q
                if gap == W:
                    assert bad > Q//2
                min_bad[truth] = min(min_bad[truth], bad)
    # The count is sharp for truth 0 (one spike of W/2 on each tied pair).
    assert min_bad == {0: 2, 1: 3}
    # Replacing >= by > at the absolute error cutoff loses this witness.
    tied = [-2, -2, 0, 0, 2, 2, 0, 0]
    assert sum(tied[Q+i]-tied[i] >= W//2 for i in range(Q)) == Q//2
    assert max(map(abs, tied)) == W//4
    return patterns, failures, min_bad


def delays():
    count = 0
    # Exact times and horizons, truncated at n for the next-stage query.
    for r, n in product(range(2, 10), range(2, 520)):
        if n < r:
            continue
        for t, x in product((0, n-1, n, n+1, n*n), repeat=2):
            boundary = max(1 << r, t+1, x+1)
            observed = None
            if r < n.bit_length() and t <= n:
                if t < n and x < n:
                    observed = max(1 << r, t+1, x+1)
            assert observed == (boundary if boundary <= n else None)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print("layouts, endpoint pairs, dyadic exponents", layouts())
    print("error patterns, wrong, smallest bad counts", errors())
    print("capped boundary cases", delays())
