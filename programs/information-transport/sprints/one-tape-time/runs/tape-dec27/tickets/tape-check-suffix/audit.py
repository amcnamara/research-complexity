"""Independent arithmetic and adverse tests for the suffix review.

No table search, circuit minimization, or sampled-law deduplication.
"""

from collections import Counter, defaultdict
from itertools import product
from math import comb


def ceil_log(x):
    assert x >= 1
    return (x - 1).bit_length()


def ledger(L, S, n, many, symbol_bits, state_bits):
    """Check finite inequalities by integer operations. Never materialize N bits."""
    assert S.bit_length() == L + 1 and n*n <= S
    H = ceil_log(L)
    r = ceil_log(1024 * S * H)
    R = 1 << r
    w = 1 << (3 * H)
    blocks = S * (L - 10*H) // w
    D = blocks * w
    d, remainder = divmod(D, R)
    a = d + int(bool(remainder))
    assert L >= 12*H and r >= 3*H and n > r
    assert D >= 3*R and ceil_log(a) <= n-r-1
    m = S * H // (64 * L)
    limit_input = ceil_log(m) > n-r-1
    kmax = (1 << (n-r-1)) if limit_input else m
    k = kmax if many else 1
    assert 1 <= k <= m and ceil_log(k) <= n-r-1

    b = L - 6*H
    groups = (w+b-1) // b
    t = ceil_log(max(a, k))
    assert t <= n-r-1
    # Both constants charged, all input negations and high-bit tests.
    common = 2 + 3*n + 2*w + 2*(R//w) + 2*(1 << t)
    library = groups << b
    joins = blocks*(groups-1)
    route = 2*blocks + 3*(a+k)
    assert (groups-1)*b <= w
    assert (common + library + route)*L < 4*S*H
    assert common + library + joins + route <= S
    # Rooted traversals with at most S gates and S+1 references.
    assert S+n+2 <= (1 << (L+2))
    catalog = 4*S + 2 + (S+1)*(L+2)
    assert 32*(catalog-D) <= R

    B = D//(256*symbol_bits)
    assert 1024*symbol_bits*B >= S*L
    view = (4*B+1)*symbol_bits + state_bits + ceil_log(k)
    assert 32*view <= D
    # Two input offsets and symbols, side and direction, two states.
    offset_bits = k.bit_length() + r  # ceil(log2(k*R+1))
    crossing = 6 + 2*state_bits + 2*offset_bits
    record = ceil_log(B) + ceil_log(k+1) + k*crossing + 2
    assert 8*record <= R
    # Union over views of the exact dictionary moment estimate.
    assert 32*(view+d-(R//2)*((d+3)//4)) <= -D
    # Pinned proof uses W instead of B and keeps only the arrival interface.
    W = D//(128*symbol_bits)
    pinned = ceil_log(W) + ceil_log(k+1) + k*(4 + state_bits + offset_bits)
    assert 64*(catalog-D) <= R and 32*pinned <= R
    assert 32*(4*W*symbol_bits) <= D
    return limit_input, bool(remainder)


def budgets():
    cases = Counter()
    for L in (2**17+1, 2**18-1, 2**18, 2**18+1, 2**18+190,
              2**19-1, 2**19, 2**19+1):
        H = ceil_log(L)
        base = 1 << L
        cut = (base << H.bit_length()) // H
        for S in {base, base+1, 2*base-1, cut, cut+1}:
            if not base <= S < 2*base:
                continue
            for n, many, (g, s) in product((L+2*H+4, 1 << (L//2)),
                                           (False, True), ((1, 3), (7, 29), (257, 1024))):
                cases[ledger(L, S, n, many, g, s)] += 1
    assert len(cases) == 4
    print("integer budgets", cases.total(), "by (input cap, partial last row)", dict(cases))


def layouts():
    """Tag each stored position by a distinct nonzero name. Test address
    masks independently of the data, with small analogue field widths.
    """
    cases = positions = 0
    R, w = 8, 2
    for h in range(2, 6):
        rows = 1 << h
        N = R * rows
        for D in range(R, N//2+1, w):
            a, d = (D+R-1)//R, D//R
            data = tuple(range(1, D+1))
            for k in range(1, rows//2+1):
                t = ceil_log(max(a, k))
                size = 1 << t
                for requests in {(0,)*k, (d-1,)*k, tuple(i % d for i in range(k))}:
                    expected = data + (0,)*(N-D-k*R) + tuple(
                        x for j in requests for x in data[R*j:R*(j+1)])
                    for address, value in enumerate(expected):
                        row, off = divmod(address, R)
                        hi, lo = divmod(row, size)
                        tile, col = divmod(off, w)
                        source = None
                        if hi == 0 and lo < a:
                            source = lo
                        if hi == (rows//size)-1 and lo >= size-k:
                            assert source is None
                            source = requests[lo-(size-k)]
                        out = 0
                        if source is not None:
                            index = R*source + w*tile + col
                            if index < D:
                                out = data[index]
                        assert out == value
                    cases += 1
                    positions += N
    print("address layouts", cases, "positions", positions)


def trial_hits(requests):
    # A dictionary value chosen from the past, without the new draw.
    predicted = hits = 0
    for row in requests:
        hits += (predicted == row)
        predicted = row
    return hits


def adaptive():
    # Eight indices. Each of four distinct rows occurs twice.
    dictionary = (0, 0, 1, 1, 2, 2, 3, 3)
    checked = 0
    for k in range(1, 7):
        histogram = Counter(trial_hits(p) for p in product(dictionary, repeat=k))
        assert histogram.total() == 8**k
        assert all(histogram[h] == comb(k, h)*2**h*6**(k-h) for h in range(k+1))
        count = sum(v for h, v in histogram.items() if 2*h >= k)
        assert count**2 * 4**k <= 3**k * histogram.total()**2
        checked += histogram.total()
    # If all later indices repeat the first, at k=2 the second is predicted
    # with certainty. The at-least-half event then has probability one.
    correlated = Counter(trial_hits((x, x)) for x in dictionary)
    count = sum(v for h, v in correlated.items() if h >= 1)
    assert count == 8 and 4**2 * count**2 > 3**2 * correlated.total()**2
    print("independent request tuples", checked, "correlated control breaks half-hit bound")


def trace(word, exterior, vary=False):
    """Toy machine. One interior cell, independent exterior cells on both sides.
    A trace returns the indices read inside and its crossing interfaces.
    """
    tape = {-1: exterior[0], 0: 0, 1: exterior[1]}
    state = 0
    head = i = 0
    inside = set()
    records = []
    while True:
        b = word[i] if i < len(word) else None
        cell = tape[head]
        if head == 0 and b is not None:
            inside.add(i)
        if b is None:
            return state == 5, inside, tuple(records)
        if state == 0:  # ignore first bit of the two-bit row
            step, advance, nxt = 0, 1, 1
        elif state == 1:  # store second bit
            tape[head] = b
            step, advance, nxt = 0, 1, 2
        elif state == 2:
            if b != cell:
                return False, inside, tuple(records)
            step, advance, nxt = 1, 0, 3  # same input bit outside
        elif state == 3:
            if b != cell:
                return False, inside, tuple(records)
            tape[head] = 1-b
            step, advance, nxt = 0, 1, 4
        elif state == 4:  # return, skipping an exterior-only bit
            if vary and b:
                step, advance, nxt = 0, 1, 7
            else:
                step, advance, nxt = -1, 1, 5
        elif state == 7:  # same arrival as above, but hold input on the crossing
            step, advance, nxt = -1, 0, 5
        elif state == 5:
            if b == cell:
                return True, inside, tuple(records)  # early halt
            step, advance, nxt = -1, 1, 6
        else:
            return b == cell, inside, tuple(records)
        if step:
            after = word[i+advance] if i+advance < len(word) else None
            records.append((head, step, state, nxt, i, i+advance, b, after))
        i += advance
        head += step
        state = nxt


def splices(vary=False, length=6):
    groups = defaultdict(list)
    for ext, w in product(product(range(2), repeat=2), product(range(2), repeat=length)):
        accepted, inside, events = trace(w, ext, vary)
        if accepted:
            assert {0, 1} <= inside
            if length == 4:
                assert events[-1][-1] is None  # cross onto the endmarker
            key = events
            if vary:
                key = tuple((head, step, new, j, after)
                            for head, step, _, new, _, j, _, after in events)
            groups[key].append((ext, w, inside, events))
    good = bad = distinct = 0
    weak = defaultdict(list)
    for events, group in groups.items():
        for (_, u, inside, eu), (ext, v, _, ev) in product(group, repeat=2):
            mixed = tuple(x if i in inside else y for i, (x, y) in enumerate(zip(u, v)))
            assert mixed[:2] == u[:2] and trace(mixed, ext, vary)[0]
            distinct += any(a[4] != b[4] for a, b in zip(eu, ev))
            good += 1
        weak[tuple(e[:-1] if vary else e[:-2] for e in events)].extend(group)
    for group in weak.values():
        for (_, u, inside, _), (ext, v, _, _) in product(group, repeat=2):
            mixed = tuple(x if i in inside else y for i, (x, y) in enumerate(zip(u, v)))
            if not trace(mixed, ext, vary)[0]:
                # The held bit must equal the second row bit AND the exterior
                # cell. Even replacing the entire later input cannot repair it.
                assert u[1] != ext[1]
                assert not any(trace(u[:2] + rest, ext, vary)[0]
                               for rest in product(range(2), repeat=length-2))
                bad += 1
    assert bad > 0 and (distinct > 0) == (vary and length == 6)
    print(length, "arrival only" if vary else "full", "valid splices", good,
          "different departure offsets", distinct, "failures with symbols erased", bad)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    budgets()
    layouts()
    adaptive()
    splices()
    splices(vary=True)
    splices(vary=True, length=4)
