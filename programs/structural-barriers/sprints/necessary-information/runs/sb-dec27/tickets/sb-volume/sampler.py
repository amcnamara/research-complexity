"""Integer matrix replay and exact marginal masses for the four-group construction."""
from fractions import Fraction
from math import ceil, log


def windows(n, w):
    """Consecutive bases, as in sb-array/square.py. Zero height is allowed."""
    if not w:
        return [0] * n
    unit = [1 << i for i in range(w)]
    if w == n:
        return unit
    if n >= 2*w:
        return unit + windows(n-w, w)
    tail = windows(n, n-w)[n-w:]
    return unit + [sum(((v >> i) & 1) << j for j, v in enumerate(tail))
                   for i in range(n-w)]


def independent(columns):
    pivots, chosen = {}, []
    for j, x in enumerate(columns):
        while x:
            b = x.bit_length()
            if b not in pivots:
                pivots[b] = x
                chosen.append(j)
                break
            x ^= pivots[b]
    return chosen


def lengths(r, L):
    while r >= 3*L:
        tail = (r - L + 1)//2
        yield r - tail
        r = tail
    yield r


def matrix(sizes, L):
    """For each level return the two group column lists, each used twice."""
    R = sizes[-1]
    layers = [[windows(R, R-L) for _ in range(2)]]
    for m in reversed(sizes[:-1]):
        columns = [x for layer in layers for group in layer for x in group]
        used = set(independent(columns))
        height = len(columns)//2 - L
        assert len(used) == height
        # Extend by m unit rows on nonpivots. Keep old pivot columns unchanged.
        extra = iter([1 << (height+i) for i in range(m)] + [0]*(len(columns)-height-m))
        assert len(columns)-height >= m
        j = 0
        for layer in layers:
            for group in layer:
                for pos in range(len(group)):
                    if j not in used:
                        group[pos] |= next(extra)
                    j += 1
        unit = [1 << (height+i) for i in range(m)]
        layers.insert(0, [unit, unit.copy()])
    return layers


def support(layers, L):
    """Group choice and switch weights. A,B have two identical copies each."""
    d = len(layers)-1
    R = len(layers[-1][0])
    for i in range(d+1):
        for p in range(2**i):
            single = [v for j, (a,b) in enumerate(layers[:i])
                      for v in (b if p >> j & 1 else a)]
            if i == d:
                for group in layers[-1]:
                    for start in range(R):
                        yield single + (group*2)[start:start+R-L]
            else:
                yield single + [v for layer in layers[i+1:] for group in layer for v in group]


def marginals(k, matrix_check):
    r, L = k//3, ceil(log(k))+10
    if r <= L:
        return 0
    sizes = list(lengths(r, L))
    d, R = len(sizes)-1, sizes[-1]
    P, probs = Fraction(0), []
    for j in range(d):
        p = P + Fraction(L-7+j, r)
        probs.append(p)
        P += p
    probs.append(1-P)
    assert sum(probs) == 1 and min(probs) >= 0
    for i, m in enumerate(sizes):
        # A symbol is omitted on a double with probability 1/2.
        # A terminal switch uses a uniform starting point.
        omission = sum(p * (Fraction(1, 4) if j > i else Fraction(1, 2) if j < i
                       else Fraction(R-L, 4*R) if j == d else 0)
                       for j, p in enumerate(probs))
        benefit = (1-4*omission)*r
        assert benefit >= L-7+i+(ceil(log(R)) if i == d else 0)
        assert L-1 <= m-sum(sizes[i+1:]) <= L or i == d
    cases = 0
    if matrix_check:
        cols = matrix(sizes, L)
        for omit in support(cols, L):
            assert r-L <= len(omit) <= r-L+1
            assert max(omit, default=0).bit_length() <= r-L
            assert len(independent(omit)) == r-L
            cases += 1
    return cases


if __name__ == "__main__":
    for k in range(3, 30003, 3):
        marginals(k, False)
    print("10000 parameters including the full-table cases")
    inputs = (45, 90, 144, 147, 150, 153, 300, 600, 1200, 2400)
    print("matrix cases", [(k, marginals(k, True)) for k in inputs])
