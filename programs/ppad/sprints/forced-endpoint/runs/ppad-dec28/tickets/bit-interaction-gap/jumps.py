"""Stress loop erasure and the two complementary span searches on small schedules."""
from itertools import product, permutations
from math import comb


def erase(labels, lo, hi):
    # Keep original edges. The far end of one and near end of the next
    # need only have equal labels on the restricted domain.
    last = {labels[i]: i for i in range(lo, hi+1)}
    k = lo
    path = []
    while last[labels[k]] < hi:
        i = last[labels[k]]
        path.append(i)
        k = i + 1
    return path


def jumps(labels, x, d):
    """A label is a pair of masks for required ones and zeros, or None."""
    def test(i):
        req = labels[i]
        if req is None:
            return False
        pos, neg = req
        return pos & x == pos and neg & x == 0

    fixed = val = lo = asks = 0
    while True:
        reduced = []
        for z in labels:
            if z is None or z[0] & (fixed ^ val) or z[1] & val:
                reduced.append(None)
            else:
                reduced.append((z[0] & ~fixed, z[1] & ~fixed))
        hi = next((i for i in range(lo+1, len(labels))
                   if reduced[i] is not None and
                   (reduced[i][0] | reduced[i][1]).bit_count() >= d), len(labels)-1)
        if hi < len(labels)-1:
            asks += 1
            if test(hi):
                pos, neg = reduced[hi]
                lo = hi
                fixed |= pos | neg
                val |= pos
                continue
        path = erase(reduced, lo, hi)
        assert path
        a, b = 0, len(path)
        while b-a > 1:
            asks += 1
            c = (a+b)//2
            if test(path[c]):
                a = c
            else:
                b = c
        i = path[a]
        assert test(i) and not test(i+1)
        return i, asks


def conjunctions(r, d):
    tests = [(pos, neg) for pos in range(1 << r) for neg in range(1 << r) if not (pos & neg)]
    bound = r//d + 1 + (sum(comb(r, i) * 2**i for i in range(d))+1).bit_length()
    n = peak = 0
    for inner in product(tests, repeat=5):
        labels = [(0, 0), *inner, None]
        for x in range(2**r):
            _, asks = jumps(labels, x, d)
            peak = max(peak, asks)
            assert asks <= bound
            n += 1
    return n, peak


def dot(x, y):
    return (x & y).bit_count() % 2


def span(items):
    sub = {0}
    for x in items:
        sub |= {v ^ x for v in sub}
    return sub


def linear(r):
    count = peak = 0
    all_points = set(range(2**r))
    # Test arbitrary permutations, requiring an actual 1-to-0 change even
    # where the full change set would have mixed parities.
    for order in permutations(range(1, 2**r)):
        for rows in product(range(2**r), repeat=2):
            def witness(x):
                return next((w for w in rows if dot(w, x)), None)

            def answer(x):
                return x is not None and witness(x) is None

            path = [0, *order, None]
            rank = len(span(rows)).bit_length()-1
            for outer in (True, False):
                known = set(all_points) if outer else {0}
                trials = 0
                while True:
                    a, b = next((a, b) for a, b in zip(path, path[1:])
                                if a in known and b not in known)
                    trials += 1
                    if outer:
                        w = witness(a)
                        if w is None:
                            break
                        known = {x for x in known if not dot(w, x)}
                    else:
                        if not answer(b):
                            break
                        known |= {v ^ b for v in known}
                assert answer(a) and not answer(b)
                assert trials <= 1+(rank if outer else r-rank)
                count += 1
                peak = max(peak, trials)
    return count, peak


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("conjunction paths", conjunctions(2, 2))
    print("span searches", linear(3))
