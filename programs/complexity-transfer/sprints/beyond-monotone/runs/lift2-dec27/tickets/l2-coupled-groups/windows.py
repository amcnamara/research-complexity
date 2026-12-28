"""Exhaust the exterior-offset and flag calculations in small examples."""
from functools import lru_cache
from itertools import product, combinations


def replay_selectors():
    tests = traces = 0
    # A last bin may be empty on the projected cube. A higher
    # target suffices for saturation on the full host.
    assert (8-1)*((16+8)//8) > 16+1
    for k in range(1, 6):
        r = 1 << k
        for cap in range(1, 73):
            for base in (0, cap//2):
                for balanced in (False, True):
                    length = cap - base + 1 if balanced else cap+1
                    L = (length + r-1) // r

                    def threshold(j):
                        return base + (j*length+r-1)//r if balanced else j*L

                    assert threshold(r-1) <= cap+r
                    for t in range(cap + 3):
                        rank = min(r-1, (max(0, t-base)*r//length if balanced else t//L))
                        parents = [1]
                        digits = []
                        binary = 0
                        for depth in range(k):
                            stride = r >> (depth+1)
                            terms = [p & int(t >= threshold((2*i+1)*stride))
                                     for i, p in enumerate(parents)]
                            digit = int(any(terms))
                            inv = 1-digit
                            digits.append(digit)
                            binary += 4*len(parents)-1
                            parents = [p & q for p in parents for q in (inv, digit)]
                        assert parents[rank] == sum(parents) == 1
                        assert binary <= 4*(r-1)
                        for d in range(k+1):
                            assert rank >> (k-d) == sum(
                                bit << (d-j-1) for j, bit in enumerate(digits[:d]))
                        for guess in range(r):
                            for value in (0, 1):
                                tail = value
                                # Deliberately use spurious suffix inputs after a mismatch.
                                tape = []
                                good = True
                                for j, bit in enumerate(digits):
                                    proposed = 1 - ((guess >> (k-j-1)) & 1)
                                    tape.append((proposed, bit if good else 1-bit))
                                    good &= (bit != proposed)
                                for u, p in reversed(tape):
                                    tail = (u & p) | ((u | p) & tail)
                                assert tail == (value if rank == guess else int(rank > guess))
                                traces += 1
                        tests += 1
    print("selector cases", tests, "literal cuts", traces)


def replay_layers():
    # All increasing three-input functions. Implement a positive two-sign DNF
    # of the clipped function, then recursively eliminate its negative literals.
    n = 3
    full = (1 << n)-1
    def subset(i, j):
        return i & j == i

    functions = [(tuple((f >> i) & 1 for i in range(1 << n))) for f in range(256)]
    functions = [f for f in functions if all(f[i] <= f[j]
                 for i in range(8) for j in range(8) if subset(i, j))]
    assert len(functions) == 20

    def target(f, x, a, b):
        return x.bit_count() > b or (a <= x.bit_count() and f[x])

    @lru_cache(None)
    def clip(f, x, active, a, b):
        assert x & active == x and a <= b
        if a > active.bit_count():
            return False
        if b < 0:
            return True
        neg = 0
        for j in range(n):
            bit = 1 << j
            if active & bit:
                if a == b:
                    rep = (x & ~bit).bit_count() >= b
                else:
                    rep = clip(f, x & ~bit, active & ~bit, a, b-1)
                if rep:
                    neg |= bit
        return any(target(f, z, a, b) and subset(z, x) and subset(active & ~z, neg)
                   for z in range(8) if subset(z, active))

    @lru_cache(None)
    def offset(f, x, rest, a, b):
        return any(clip(f, x, full, a-t, b-t) for t in range(rest+1))

    small = large = 0
    for f in functions:
        for a in range(-4, 8):
            for b in range(a, a+5):
                for x in range(8):
                    ans = clip(f, x, full, a, b)
                    assert ans == target(f, x, a, b)
                    for y in range(8):
                        if subset(x, y):
                            assert ans <= clip(f, y, full, a, b)
                    small += 1
    for f, g in product(functions, repeat=2):
        for a, L in product(range(-1, 8), range(1, 5)):
            b = a+L-1
            for x, y in product(range(8), repeat=2):
                w = x.bit_count()+y.bit_count()
                u, v = offset(f, x, y.bit_count(), a, b), offset(g, y, x.bit_count(), a, b)
                for op in (any, all):
                    truth, decision = op([f[x], g[y]]), op([u, v])
                    assert not truth or w < a or decision
                    assert truth or w > b or not decision
                    large += 1
    print("positive functions", len(functions), "clipped", small, "group window decisions", large)


def replay_holes():
    trials = 0
    # A used port has a proper, nonempty row set and is absent from one or
    # more complete columns. Give its list the union of the forced answers.
    for ell in (1, 2):
        q = ell + 1
        for s in (1, 2, 3):
            ports = [(rows, cols) for rows in range(1, 2**q-1) for cols in range(1, 2**s)
                     if rows.bit_count()*cols.bit_count() <= ell]
            for selected in (c for size in range(1, min(5, len(ports))+1)
                             for c in combinations(ports, size)):
                rowmiss = [sum(1-(row >> i & 1) for row, col in selected) for i in range(q)]
                colmiss = [sum(col >> j & 1 for row, col in selected) for j in range(s)]
                if min(colmiss) == 0:
                    continue
                assert sum(rowmiss) >= len(selected)
                assert s <= sum(colmiss) <= ell*len(selected)
                assert s <= q*ell*(1 + max(0, max(rowmiss)-min(colmiss)))
                trials += 1
    print("incidence tests", trials)


def replay_spread():
    # base + coeff*x is the local part of the score. Raw guessed weight
    # is allowed to be below the actual weight on every negative.
    tests = 0
    for c, scale, offset in product(range(1, 6), (1, 2), (0, 4)):
        base = c*offset
        coeff = c*scale
        for x, actual, w in product(range(9), range(11), range(1, 15)):
            tight = actual + base + coeff*x
            for gap in (0, 1, 5):
                u = (tight+gap)//w*w
                for t in range(actual+1):
                    low = (u-t-base)//coeff
                    high = (u+w-1-t-base)//coeff
                    assert low <= high and high-low <= 1+(w-1)//coeff
                    assert x <= high
                    if t == actual and gap == 0:
                        assert low <= x
                    tests += 1
    print("weighted window checks", tests)


if __name__ == "__main__":
    replay_selectors()
    replay_layers()
    replay_holes()
    replay_spread()
