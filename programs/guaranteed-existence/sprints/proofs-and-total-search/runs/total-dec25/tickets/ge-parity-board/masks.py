"""Exhaustive signed subcube sums, independent of the source implementation."""
from collections import Counter
from itertools import permutations, product
from math import comb, factorial, lcm, prod


def geometry(m, n):
    bit = lambda i, j: 1 << (i*n + j)
    rows = [sum(bit(i, j) for j in range(n)) for i in range(m)]
    cols = [sum(bit(i, j) for i in range(m)) for j in range(n)]
    full = [sum(bit(i, j) for j, i in enumerate(p))
            for p in permutations(range(m), n)]
    return rows, cols, full


def by_size(m, n):
    # Determine the weights by descending triangular moment equations.
    # A fixed matching of size k has choose(m-k,i)*choose(n-k,i)*i!
    # extensions of size k+i.
    w = [0]*(n+1)
    for k in reversed(range(n+1)):
        larger = sum(comb(m-k, i)*comb(n-k, i)*factorial(i)*w[k+i]
                     for i in range(1, n-k+1))
        w[k] = factorial(n-k)-larger
        assert w[k] == (-1)**(n-k)*factorial(n-k)*comb(m-k-1, n-k)
    return w


def padded_bound(n, sizes, count):
    """Test the permutation bound after raising both sides to an integer power."""
    if not all(sizes):
        assert not count
        return
    power = lcm(2, *sizes)
    rhs = comb(2*n, n)**(power//2)
    rhs *= prod(factorial(a)**(power//a) for a in sizes)
    assert count**power <= rhs


def audit(m, n):
    rows, cols, full = geometry(m, n)
    weights = by_size(m, n)
    size = 1 << (m*n)
    mask = size-1
    lines = rows+cols
    scores = [0]*size
    for x in range(size):
        if all((x & line).bit_count() <= 1 for line in lines):
            scores[x] = weights[x.bit_count()]
    assert sum(scores) == factorial(n)
    counts = Counter()
    responses = {}
    for pattern in product(range(3), repeat=m*n):  # free, forbid, require
        neg = sum(1 << j for j, a in enumerate(pattern) if a == 1)
        pos = sum(1 << j for j, a in enumerate(pattern) if a == 2)
        fixed = neg | pos
        vacant = [row for row in rows if row & neg == row]
        conflicts = sum(comb((pos & line).bit_count(), 2) for line in lines)
        if not vacant and not conflicts:
            continue
        counts["legal"] += 1
        counts["empty_labels"] += len(vacant)
        counts["collision_labels"] += conflicts
        counts["multiple"] += int(len(vacant)+conflicts >= 2)
        counts["both"] += int(bool(vacant and conflicts))

        # Direct sum over completions using the signed board weights.
        value = 0
        free = mask ^ fixed
        part = free
        while True:
            value += scores[pos | part]
            if not part:
                break
            part = (part-1) & free
        if conflicts:
            assert value == 0
        if not vacant:
            continue
        if (m, n) == (4, 2):
            responses[pos, neg] = value
        for row in vacant:
            # A distinct source choice for the same merged mask.
            pool = fixed ^ row
            completions = [x for x in full if x & pool == x]
            containing = sum(x & pos == pos for x in completions)
            sign = -1 if (n-pos.bit_count()) % 2 else 1
            assert value == sign * containing
            a = [(pool & column).bit_count() for column in cols]
            assert sum(a) == fixed.bit_count()-n
            assert abs(value) <= len(completions) <= prod(a)
            assert n**n * prod(a) <= sum(a)**n
            if m == 2*n:
                padded_bound(n, a, len(completions))
            counts["nonzero_labels"] += int(value != 0)
        if fixed == mask:
            counts["full_with_empty_row"] += 1
            counts["full_nonzero"] += int(value != 0)
    print(f"{m}x{n} weights={weights} masks={3**(m*n)} counts={dict(counts)}")
    if (m, n) == (4, 2):
        def probe(yes, no):
            p = sum(1 << (i*n+j) for i, j in yes)
            z = rows[0] | sum(1 << (i*n+j) for i, j in no)
            return responses[p, z]

        a, b, c, d = (1, 0), (1, 1), (2, 0), (2, 1)
        examples = [probe([], []), probe([], [a, c]), probe([], [a, d]),
                    probe([], [a, b]), probe([a], [d]), probe([a, d], []),
                    probe([a, b], []), probe([a, c], [])]
        assert examples == [0, 0, 1, 0, -1, 1, 0, 0]
        print("frozen probes", examples)
        assert counts["full_with_empty_row"] == 2**8-3**4
        assert counts["full_nonzero"] == 21
        assert counts["legal"] == 5616 and counts["both"] == 1362
        assert counts["nonzero_labels"] == 1144


def all_supports(n):
    # At m=2n the chosen empty row can be placed last by symmetry.
    rows, cols, full = geometry(2*n, n)
    full = [x for x in full if not x & rows[-1]]
    hist = Counter()
    for pool in range(1 << (n*(2*n-1))):
        sizes = [(pool & col).bit_count() for col in cols]
        matches = sum(x & pool == x for x in full)
        padded_bound(n, sizes, matches)
        hist[matches] += 1
    print(f"{2*n}x{n} extra supports={sum(hist.values())} "
          f"zero={hist[0]} max={max(hist)}")


if __name__ == "__main__":
    for shape in ((2, 1), (3, 1), (3, 2), (4, 2), (4, 3)):
        audit(*shape)
    for n in (1, 2, 3):
        all_supports(n)
