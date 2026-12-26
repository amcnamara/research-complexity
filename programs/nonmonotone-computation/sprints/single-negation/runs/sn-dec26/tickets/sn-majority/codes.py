"""Exact small checks for controls.md. Run with python3 -B codes.py."""
from itertools import product

def sub(x, y):
    return x & y == x

def at(f, x):
    return (f >> x) & 1

def positive_bits(n):
    masks = [0, 1]
    for i in range(n):
        masks = [a | (b << (1 << i)) for a, b in product(masks, repeat=2)
                 if sub(a, b)]
    return masks

def promise():
    n = 3
    inputs = range(1 << n)
    m = positive_bits(n)
    formulas = falls = 0
    for a, b in product(m, repeat=2):
        if not sub(a, b):
            continue
        for g in m:
            f = a | (b & ~g)
            if f not in m:
                continue
            formulas += 1
            decreases = False
            for x in inputs:
                def j(z):
                    return at(a, x) or (at(b, x) and x.bit_count()+z.bit_count() <= n)
                assert j(((1 << (n+1))-1)*at(g, x)) == at(f, x)
                decreases |= j(0) > j((1 << (n+1))-1)
            assert decreases == (a != b)
            falls += decreases
    print("promised encodings", formulas, "off-code falls", falls)

def all_completions():
    # At high words L=K. At low words U=K. At all words L<=K<=U.
    n = 2
    mask = (1 << (n+1))-1
    checks = 0
    for g in positive_bits(n):
        for extension in positive_bits(2*n+1):
            for x in range(1 << n):
                e = x | ((mask*at(g, x)) << n)
                f = at(extension, e)
                u0 = at(extension, x)
                for l in (0, 1):
                    if l > f or (e.bit_count() > n and l != f):
                        continue
                    assert (l or u0) == f
                    checks += 1
    print("total extension point checks", checks)

def decoder():
    points = codewords = 0
    for n in (1, 2, 3):
        for weights in product(range(3), repeat=n):
            size = sum(weights)
            r = (n+1)*size + n
            if not size or r > 8:
                continue
            for threshold in range(1, size+1):
                labels = []
                for i, w in enumerate(weights):
                    labels += [i]*((n+1)*w+1)
                labels += [-1]*(r-(n+1)*threshold) + [-2]*((n+1)*threshold)
                assert len(labels) == 2*r
                groups = {i:sum(1 << j for j, a in enumerate(labels) if a == i)
                          for i in range(-2, n)}
                def decoded(y):
                    c = y.bit_count() >= r
                    z = 0
                    for i in range(n):
                        lo = sub(groups[i] | groups[-1], y)
                        hi = bool((groups[i] | groups[-2]) & y)
                        assert not lo or hi
                        z |= int(lo or c and hi) << i
                    return z
                def compare(z):
                    return sum(w*at(z, j) for j, w in enumerate(weights)) >= threshold
                for y in range(1 << (2*r)):
                    assert compare(decoded(y)) == (y.bit_count() >= r)
                    points += 1
                for x in range(1 << n):
                    y = groups[-1] | sum(groups[i] for i in range(n) if at(x, i))
                    assert decoded(y) == x
                    codewords += 1
    print("decoder full inputs", points, "codewords", codewords)

def selector():
    # Shared inputs in both branch circuits and the guard.
    words = list(product((0, 1), (0, 1), range(8), range(8)))
    def branch(w):
        t = w.bit_count() >= 2
        h = w & 1
        return t, t and h, t or h
    high, low = [], []
    for p, q, x, y in words:
        tx, ax, bx = branch(x)
        ty, ay, by = branch(y)
        g = p and tx or q and ty
        a = p and q or p and ax or q and ay
        b = p and q or p and bx or q and by
        f = a or b and not g
        target = p and q or p and (x & 1) or q and (y & 1)
        assert f == target
        cover = (p and (a or b and not tx)) or (q and (a or b and not ty))
        assert f == (a or b and cover)
        if b and not a:
            assert (p != q) and (g == (tx if p else ty))
            (high if g else low).append((p, q, x, y))
    h = [(1, 0, 6, 1), (0, 1, 1, 6)]
    l = [(1, 0, 1, 6), (0, 1, 6, 1)]
    assert all(w in high for w in h) and all(w in low for w in l)
    def total(pair):
        return [sum(at(w[i], j) for w in pair) for i in range(4) for j in range(3)]
    assert total(h) == total(l)
    print("selector words", len(words), "sensitive high", len(high), "low", len(low))

if __name__ == "__main__":
    promise()
    all_completions()
    decoder()
    selector()
