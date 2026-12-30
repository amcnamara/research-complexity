"""Exact prefix and tree checks. Standard library, integer word masks."""
from fractions import Fraction as F
from itertools import product


def forest(m):
    n = 1 << m
    width = n*n
    full = (1 << width)-1
    words = [x+y for x in product(range(2), repeat=m)
             for y in product(range(2), repeat=m)]
    def fibers(keep):
        cells = {}
        for i, w in enumerate(words):
            name = tuple(w[j] for j in keep)
            cells[name] = cells.get(name, 0) | (1 << i)
        return tuple(cells.values())
    bits = [sum((1 << i) for i, w in enumerate(words) if w[j]) for j in range(2*m)]
    tests = []
    for a, b in product(range(m+1), repeat=2):
        sub = list(range(a))+list(range(m, m+b))
        tests.append((a, b, fibers(sub)))
    nodes = [fibers(list(range(i))+list(range(m, 2*m))) for i in range(m)]
    nodes += [fibers(list(range(m+i))) for i in range(m)]

    def inspect(s):
        predict = []
        for j, cells in enumerate(nodes):
            good = 0
            for c in cells:
                r = c & s
                x = (r & bits[j]).bit_count()
                y = r.bit_count()-x
                if 4*min(x, y) <= max(x, y):
                    good |= r
            predict.append(good)
        q = {}
        for a, b, cells in tests:
            z = 0
            for c in cells:
                r = c & s
                # q scaled by the total number of words, tau = 1/2.
                z += min(c.bit_count(), 2*r.bit_count())
                if a == m or b == m:
                    continue
                for same in (bits[a] & bits[b+m], full ^ (bits[a] | bits[b+m])):
                    h = r & same
                    bad = h & ~(predict[a] & predict[m+b])
                    assert bad.bit_count() <= 8*(r.bit_count()-h.bit_count())
            q[a, b] = z
            if a:
                assert z <= q[a-1, b]
            if b:
                assert z <= q[a, b-1]
        return predict

    if m == 2:
        for s in range(full+1):
            inspect(s)
        print(f"m=2 all {full+1} supports, bad hits and both monotonicities OK")
        return

    cases = [0, full, bits[0], bits[1] & bits[m], bits[2] ^ bits[0],
             sum(1 << i for i, w in enumerate(words) if sum(w) <= m-2)]
    cases += [(1 << i) | (1 << (width-1-i)) for i in range(width//2)]
    cases += [sum(1 << i for i in range(width) if pow(i+3, j, 47) < j)
              for j in range(2, 22)]
    count = 0
    for s in cases:
        predict = inspect(s)
        for k, cells in enumerate(nodes):
            stop = (k//m+1)*m
            for c in cells:
                weighted = 0
                for i in range(width):
                    if (s & c) >> i & 1:
                        height = sum((p >> i) & 1 for p in predict[k:stop])
                        weighted += F(21, 20)**height
                assert weighted**2 <= (s & c).bit_count()*c.bit_count()
                count += 1
    print(f"m={m} supports={len(cases)} square-root estimates={count}")


def labels():
    # Exact clipping and independent mask costs on three labels.
    # Density units are 1/16 and tau = 1/4.
    cells = [(w, a, b) for w in (0, 1, 3, 4, 12, 16)
             for a, b in {(0, 0), (w, 0), (0, w), (w//2, w//2), (w//3, w//4)}]
    tests = 0
    for params in product(cells, repeat=3):
        weights = [min(w, 4) for w, _, _ in params]
        mean = surviving = F(0)
        for bits in product(range(2), repeat=3):
            misses = 0
            factor = F(1)
            for (w, a, b), q, u in zip(params, weights, bits):
                lost = w-(a, b)[u]
                misses += lost
                factor *= (1+F(q, 32))*(1-F(q*(2*lost >= w), 8))
            if 256*misses <= sum(t[0] for t in params):
                surviving += 1
                assert factor >= 1
            mean += factor
        bound = F(8)
        for q in weights:
            bound *= 1-F(q, 32)
        assert surviving <= mean <= bound
        tests += 1
    print(f"three-label distributions={tests} product majorants OK")


if __name__ == "__main__":
    forest(2)
    forest(3)
    labels()
