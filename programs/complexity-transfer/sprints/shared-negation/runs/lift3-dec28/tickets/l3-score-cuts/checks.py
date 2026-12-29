"""Exhaustive finite controls of score orders, independent cuts and rare hits."""
from itertools import product, combinations
from math import comb


def conflicts(X, Y):
    pairs = [(b, d) for a, b in X for c, d in Y if a <= c]
    if any(b >= d for b, d in pairs):
        return None
    hits = []
    for b, d in sorted(pairs, key=lambda w: w[1]):
        if not hits or hits[-1] <= b:
            hits.append(d)
    return hits


def grid(T):
    pts = [(a, b) for a in range(T+1) for b in range(a+1)]
    checked = 0
    for labels in product((0, 1, 2), repeat=len(pts)):
        X, Y = ([p for p, i in zip(pts, labels) if i == typ] for typ in (1, 2))
        hits = conflicts(X, Y)
        if hits is None:
            continue
        checked += 1
        # Independent maximum number of falls by dynamic programming.
        best = [0]*(T+1)
        for d in range(T+1):
            if d:
                best[d] = best[d-1]
            for a, b in X:
                if any(a <= c and e == d for c, e in Y):
                    best[d] = max(best[d], best[b]+1)
        assert best[-1] == len(hits)
        pos = lambda b: sum(b >= j for j in hits)
        thresholds = [min((a for a, b in X if pos(b) >= i), default=T+1)
                      for i in range(len(hits)+1)]
        keep = [i for i in range(1, len(thresholds))
                if thresholds[i-1] < thresholds[i]]
        A = [thresholds[0]] + [thresholds[i] for i in keep]
        B = [hits[i-1] for i in keep]
        assert len(A) == len(set(A))
        for a, b in X+Y:
            assert (sum(a >= j for j in A) > sum(b >= j for j in B)) == ((a, b) in X)
    return 3**len(pts), checked


def splice():
    # All lower and upper flag totals are allowed off the central band.
    T, H, K = 2, 3, 4
    Q = K+1
    N = 4*Q*H*(T+1)+K+1
    pts = [(a, b) for a in range(T+1) for b in range(a+1)]
    trials = ranges = 0
    for labels in product((0, 1, 2), repeat=len(pts)):
        X, Y = ([p for p, i in zip(pts, labels) if i == typ] for typ in (1, 2))
        old = conflicts(X, Y)
        if old is None or not X or not Y:
            continue
        leaks = {a-b for a, b in Y}
        c = min(leaks) if len(leaks) == 1 else 0
        for l, u in product(range(H+1), repeat=2):
            m = H-l+u
            offset = N*((H+1)*l+u)
            pref = Q*l*T
            def values(sign, inputs):
                # Remove duplicates only after all possible perturbations.
                return {(pref+Q*m*a+p+Q*c*(l+H), pref+Q*m*b+p+Q*c*u)
                        for a, b in inputs for p in range(K+1)
                        if m or ((p % 2 == 0) == sign)}
            pos, neg = values(True, X), values(False, Y)
            assert all(0 <= b <= a < N for a, b in pos | neg)
            if len(leaks) == 1:
                assert all(a-b == 2*Q*H*c for a, b in neg)
            h = conflicts(pos, neg)
            assert h is not None and len(h) <= (len(old) if m else K)
            if m:
                for a, b in pos:
                    for e, d in neg:
                        if a <= e:
                            assert any(b < pref+Q*m*t+Q*c*u <= d for t in old)
            # Every interband interval contains the start of its later band.
            assert max(offset+a for a, _ in pos | neg) < offset+N
            ranges += 1
        trials += 1
    return trials, ranges


def partial_products():
    groups = list(combinations(range(8), 4))
    assert len(groups) == comb(8, 4) == 70
    cases = 0
    for classes in product(range(8), repeat=4):
        assign = [all(i in g for i in classes) for g in groups]
        pick = assign.index(True)
        assert all(i in groups[pick] for i in classes)
        for x0, x1, y0, y1 in product(range(2), repeat=4):
            lower = (x0 | x1) & (y0 | y1)
            upper = (x0 & x1) | (y0 & y1)
            valid = (x0+x1 == 1 and y0+y1 == 1)
            assert (lower and not upper) == valid
            if valid:
                one, zero = x1 & y1, x0 | y0
                assert one + zero == 1
                assert one == x1*y1
            cases += 1
    # The pseudo-weight permits omission even when a sender reads the bit.
    masks = 0
    for x in product(range(2), repeat=8):
        weight = sum(x) + 2*sum(x[i] | x[i+1] for i in range(0, 8, 2))
        for i in range(8):
            assert (weight-x[i] >= weight) == (not x[i])
            for l, u in product(range(2), repeat=2):
                assert (l | x[i]) == (1 if l else x[i])
                assert (u & x[i]) == (x[i] if u else 0)
                masks += 1
    return cases, masks


def cyclic():
    cases = 0
    for N in (2, 4, 8, 16, 32, 64):
        for c in range(N):
            for lower, upper in ((0, 0), (1, 0), (1, 1)):
                for answer in (0, 1):
                    counts = [0]*N
                    for j in range(N):
                        slice_hits = 0
                        for i in range(N):
                            trigger = i == j
                            base = 1 <= (i-j) % N <= c
                            a = upper or (lower and (base or (trigger and answer)))
                            b = upper
                            assert a >= b
                            slice_hits += a-b
                            counts[i] += a-b
                        extra = (1-lower+upper)*(answer+c)
                        assert slice_hits+extra == c+answer
                        cases += 1
                    if lower and not upper:
                        assert set(counts) == {c+answer}
    return cases


if __name__ == "__main__":
    print("labeled grids and ordered grids", *grid(3))
    print("splice cases and all flag ranges", *splice())
    print("endpoint settings and local masks", *partial_products())
    print("cyclic settings", cyclic())
