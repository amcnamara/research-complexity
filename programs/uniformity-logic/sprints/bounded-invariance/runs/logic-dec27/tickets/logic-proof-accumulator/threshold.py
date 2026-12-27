"""Finite checks of joint caps, adversarial order and local incidence."""
from itertools import combinations, permutations, product


def switches(xs):
    return sum(x != y for x, y in zip(xs, xs[1:]))


def caps():
    cases = 0
    for v in (1, 2, 3, 5, 9, 11, 32, 128, 1024):
        bound = 1024*v**4
        for r in (max(bound, 8192*2*v), 19*bound+128, 123*bound+5):
            for a in (r, 2*r+1, r**2+7):
                k = 1 << ((r//(2*v)).bit_length()-1)
                assert k >= 8192 and k*4*v > r >= k*2*v
                q = (a+k-1)//k
                t = u = v*q
                for g in (1, v):
                    joins, donor = g*t*k, 8*a*a*u
                    assert g*k+g <= r and u <= 2*a
                    assert v*a <= joins <= 2*v*v*a
                    assert donor*r <= 64*v*v*a**3
                    assert joins*donor*r <= 128*v**4*a**4
                    for mode in ('count', 'size', 'both'):
                        j = bound*a if mode != 'size' else 0
                        short = (bound*a**3+r-1)//r if mode != 'count' else 0
                        assert (joins if donor > short else 0) <= j
                        if mode == 'both':
                            assert joins <= j and donor <= short
                        cases += 1
    return cases


def alternatives():
    # Only the joint obstruction matters. The small side can change.
    tally = [0]*3
    for a in range(3, 96):
        r, raw, j, short = a, a**5, a**2, a**3
        if a % 3 == 0:
            r = 1
        elif a % 3 == 1:
            raw = a**3
        else:
            j, short = a, a**2
        if r <= 1:
            tally[0] += 1
        elif raw*r <= a**4:
            tally[1] += 1
            q = (a**3+r-1)//r
            assert raw//q <= a
        else:
            tally[2] += 1
            assert j <= a and short*r <= a**3 and r+j <= 2*a
    return tuple(tally)


def interleave():
    t, k, g = 2, 4, 2
    old = list(product(range(t), range(g), range(k)))
    new = sorted(old, key=lambda x: (x[0], x[2], x[1]))
    # For each round take all of the first lane. Rounds split, lanes do not.
    bad = {x for x in old if x[1] == 0}
    assert switches([x in bad for x in old]) == 3
    assert switches([x in bad for x in new]) == 15
    strong = total = 0
    for selected in combinations(new, len(new)//2):
        early = set(selected)
        b = switches([x in early for x in new])
        for lane in range(g):
            counts = [sum((rnd, lane, i) in early for i in range(k)) for rnd in range(t)]
            assert min(sum(counts), t*k-sum(counts)) >= t*k//2-b
            if 8*b <= t*k:
                assert 6*sum(4*c >= k for c in counts) >= t
                strong += 1
        total += 1
    return total, strong


def incident():
    # Two four-site blocks. Check both endpoints of every interval in every
    # formula order, and union charges for different earlier generation cuts.
    path = (0, 2, 3, 1, 4, 6, 7, 5)
    intervals = charged = 0
    for order in permutations(range(8)):
        rank = dict(zip(order, range(8)))
        c = max(switches([rank[x] < k for x in path]) for k in range(9))
        for l in range(8):
            for r in range(l+1, 9):
                tags = [l <= rank[x] < r for x in path]
                assert switches(tags) <= 2*c
                partial = sum(0 < sum(tags[k:k+4]) < 4 for k in (0, 4))
                assert partial <= 2*c
                intervals += 1
        # The pieces have designated signs. Interleave their generation.
        parts = (order[:3], order[3:6][::-1], order[6:])
        generation = sorted(range(8), key=lambda x: next(
            (p.index(x), j) for j, p in enumerate(parts) if x in p))
        for k in (0, 4):
            block = path[k:k+4]
            selected = {x for x in generation[:generation.index(
                [y for y in generation if y in block][1])+1] if x in block}
            pieces = [p for p in parts if any(x in block for x in p)]
            assert switches([x in selected for x in block]) <= 2*c*len(pieces)
            charged += 1
    return intervals, charged


if __name__ == "__main__":
    for check in (caps, alternatives, interleave, incident):
        print(check.__name__, check(), flush=True)
