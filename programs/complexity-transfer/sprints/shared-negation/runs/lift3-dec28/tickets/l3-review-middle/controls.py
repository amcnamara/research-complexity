"""Fixed structural controls. No instance data are read."""
from itertools import product


def vote_order():
    # Old real columns are the first two unit vectors. List k has a
    # single auxiliary column k. Label j sends (x,z) to x + j*z.
    # On the first two rows the requested right side is zero.
    indices = (1, 2, 3)
    votes = []
    for k in indices:
        fibre = [(0, 0), (k, 1)]
        ballots = []
        for j in indices:
            groups = {}
            for x, z in fibre:
                h = x ^ (j*z)
                groups.setdefault(h, []).append((x, z))
            assert (len(groups) == 2) == (k != j)
            receives_zero_label = False
            for row in groups.values():
                # Require the old auxiliary value zero. The newly enabled
                # column is zero and both new coefficient choices are zero.
                # The two first equations survive. The added equation
                # asks for parity one of the two real coordinates.
                if not any(z == 0 for _, z in row):
                    continue
                left = {x & 1 for x, _ in row}
                right = {x >> 1 for x, _ in row}
                parity_one = any(a ^ b for a, b in product(left, right))
                can_label_zero = 0 in left and 0 in right
                receives_zero_label |= parity_one and can_label_zero
            ballots.append(receives_zero_label)
        votes.append(ballots)
    # The destination auxiliary column has first entries (1,0) and
    # last entry 1, so its last equation is dependent even if free.
    assert all(not (x ^ c == 0 and (x.bit_count()+c) % 2 == 1)
               for x, c in product(range(4), range(2)))
    assert votes == [[j == k for j in indices] for k in indices]
    assert not any(sum(row) >= 2 for row in votes)
    assert sum(any(column) for column in zip(*votes)) >= 2
    print('false destination ballots', [[int(b) for b in row] for row in votes])


def slots():
    # Fixed distinct data tokens, including predecessors that share their
    # residues with dead counts. Compare all live arcs, with wraparound.
    arcs = wraps = aliases = 0
    first = None
    n = 9
    for g in range(1, 6):
        for mask in range(1 << n):
            size = mask.bit_count()
            for a in range(max(0, size-g+1), min(n+1, size+2)):
                old = {}
                for i in range(n+1):
                    x = (mask & ((1 << i)-1)).bit_count()
                    live = [w for w in range(a+1) if w <= x and a-w <= size-x]
                    slots = {w % g: w for w in live}
                    assert len(slots) == len(live)
                    if size == a:
                        assert live == [x]
                    if i:
                        real = bool(mask & (1 << (i-1)))
                        for drop in range(1+real):
                            enabled = {w % g for w in live
                                       if w >= drop and w-drop in old.values()}
                            packed = [(slots[r], old[(r-drop) % g]) for r in enabled]
                            plain = [(w, w-drop) for w in live if w-drop in old.values()]
                            assert sorted(packed) == plain
                            arcs += len(packed)
                            wraps += sum(v % g > w % g for w, v in packed)
                            for r, w in slots.items():
                                if r not in enabled and (r-drop) % g in old:
                                    aliases += 1
                                    if first is None and g > 1 and a > 0 and not drop:
                                        first = (g, a, mask, i, w, old[r])
                    old = slots
                assert list(old.values()) == ([a] if a <= size else [])
    assert first and wraps
    print('guarded arcs, wraps, stale predecessors, first skip alias', arcs, wraps, aliases, first)


def ranks():
    # Exact rectangle counts from growing a column at a time. A column
    # has 2^rank choices in the previous span.
    checked = 0
    for h in range(1, 25):
        counts = [1] + [0]*h
        for w in range(1, 29):
            new = [0]*(h+1)
            for r, num in enumerate(counts):
                new[r] += num * (1 << r)
                if r < h:
                    new[r+1] += num * ((1 << h) - (1 << r))
            counts = new
            assert sum(counts) == 1 << (h*w)
            for loss in range(1, min(h, w)+1):
                bad = sum(counts[:min(h, w)-loss+1])
                assert bad * (1 << (loss*loss)) <= 4 * sum(counts)
                checked += 1
    print('rank tail checks', checked)


def guard_grid():
    checks = blocked = unknown = 0
    for n in range(1, 20):
        for g in range(1, min(6, n)+1):
            grid = range(0, n+1, g)
            for w in range(n+1):
                pad = n - (w//g)*g
                assert sum(w//g == i for i in range(len(grid))) == 1
                for a, y in ((n, w+pad), (n-g+1, 2*n-w-pad)):
                    assert a <= y < a+g
                    M = 16*n
                    units = M-a-g
                    assert M <= y+units+g < M+g
                    assert M+2*g-units == a+3*g and 2*n+units+g <= 2*M
                for r0 in range(w+1):
                    r = r0+pad
                    d = w-r0
                    chosen = (max(0, n-r)//g)*g
                    for R in range(r0, r0+n-w+1):
                        e = R+n-r
                        assert e == R-r0+(w//g)*g
                        for q in grid:
                            j = R+q+2*g
                            rows = max(0, q-g)
                            if q == chosen:
                                assert e+g <= j and d < rows+3*g
                                assert rows == 0 or rows+g <= d
                            if e >= j+g:
                                assert any(p >= q and g <= e-(R+p+2*g) < 2*g
                                           and R+p+2*g <= 2*n for p in grid)
                                blocked += 1
                            else:
                                assert d < rows+5*g
                                unknown += e+g > j
                            checks += 1
    assert blocked and unknown
    print('dimension guesses, forced blocks, indeterminate guards', checks, blocked, unknown)


if __name__ == '__main__':
    vote_order()
    slots()
    ranks()
    guard_grid()
