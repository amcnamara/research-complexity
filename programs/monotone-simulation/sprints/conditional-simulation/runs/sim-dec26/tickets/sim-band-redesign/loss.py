"""Check ordered predictions, pivot losses, and the transport formula on small laws."""
from itertools import product


def counters(p):
    e = [0]
    for a, b in zip(p, p[1:]):
        e.append(e[-1]+(a > b))
    o = [s+v for s, v in zip(e, p)]
    for col in (e, o):
        assert all(x <= y for x, y in zip(col, col[1:]))
        assert all(y <= x+1 for x, y in zip(col, col[2:]))
    return e, o


def mass():
    # Integer masses divided by their total give the law.
    # For the flow use total/j units of capacity (scale by j).
    n = 0
    for m in range(1, 5):
        words = [p for p in product(range(4), repeat=m) if 1 <= sum(p) <= 5]
        policies = [(p, counters(p)[0][-1]) for p in product((0, 1), repeat=2*m)]
        for yes, no in product(words, repeat=2):
            h = sum(yes)
            if h != sum(no):
                continue
            delta = [a for y, b in zip(yes, no) for a in (-b, y)]
            profiles = [(sum(a*b for a, b in zip(p, delta)), k) for p, k in policies]
            for j in (1, 2, 3, 5):
                optimum = max(j*g-h*k for g, k in profiles)
                flow = stock = 0
                for v in delta:
                    flow += min(stock, j*max(0, -v))
                    stock = min(h, max(0, stock+j*v))
                assert optimum == j*h-flow
                n += 1
    return n


def price():
    # Two independently chosen positions, first enabled, second optional.
    def g(x):
        return int(x & 1 or (x & 6) == 6)

    def truth(w):
        return int(g(w[0]) or (w[2] and g(w[1])))

    def weight(w):
        return w[0].bit_count()+w[1].bit_count()+w[2]

    def mask(w):
        return w[0]+8*w[1]+64*w[2]

    domain = [x for x in range(8) if x.bit_count() in (1, 2)]
    pairs = [(y, z) for y, z in product(domain, repeat=2) if g(y) and not g(z)]
    words = list(product(domain, domain, (0, 1)))
    layers = (9, 11, 12, 14)
    h = len(layers)
    tests = tight = errors = useful = 0
    for block, t in product((0, 3, 35, 62, 127), (4, 7, 10, 12, 21, 30)):

        def rank(w, a):
            return min(2, max(0, a + (mask(w) & block).bit_count()-t))

        def val(w, a):
            return 2*rank(w, a)+truth(w)

        ref = {w: [val(w, l-weight(w)) for l in layers] for w in words}
        for side in (0, 1):
            D = max(rank(w, 20)-rank(w, 0) for w in words if truth(w) == side)
            actual = {w: [val(w, l-w[1-w[2]].bit_count()-w[2]-1-side)
                          for l in layers] for w in words}
            for seq in product((0, 1), repeat=6):
                policies = [seq, seq[::-1], seq, seq] if t % 2 else [seq]*h
                cols = [counters(p) for p in policies]
                R = sum(e[-1] for e, _ in cols)
                pred, test, E = {}, {}, {}
                for w in words:
                    pred[w] = sum(p[i] for p, i in zip(policies, ref[w]))
                    test[w] = sum(o[i] for (_, o), i in zip(cols, actual[w]))
                    E[w] = sum(e[i] for (e, _), i in zip(cols, ref[w]))
                for (a, b), (x, z) in product(pairs, repeat=2):
                    y1, n1, y2, n2 = (a, x, 0), (b, x, 0), (b, x, 1), (b, z, 1)
                    assert E[n1] <= E[y2]+D
                    gap = pred[y1]+pred[y2]-pred[n1]-pred[n2]
                    votes = test[y1]+test[y2]-test[n1]-test[n2]
                    boundary = E[n2]-E[y1]
                    assert votes >= gap-boundary-3*D >= gap-R-3*D
                    tests += 1
                    tight += votes == gap-boundary-3*D
                    errors += gap < 2*h
                    useful += gap < 2*h and gap > boundary+3*D
    assert min(tests, tight, errors, useful) > 0, (tests, tight, errors, useful)
    return tests, tight, errors, useful


if __name__ == "__main__":
    print("transport cases", mass())
    print("bounds, tight, imperfect, useful imperfect", price())
