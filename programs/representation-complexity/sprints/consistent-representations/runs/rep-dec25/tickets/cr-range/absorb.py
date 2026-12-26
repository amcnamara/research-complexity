"""Exact checks for signed perturbations. Each matrix is (a,b,c,d) by rows."""
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt

I = (F(1), F(0), F(0), F(1))
J = (F(1),)*4


def act(C, v):
    a, b, c, d = C
    x, y = v
    return a*x+b*y, c*x+d*y


def value(path):
    state = F(1), F(1)
    for C in path:
        state = act(C, state)
    return sum(state)


def scale(x, C):
    return tuple(x*a for a in C)


def difference(new, old):
    return tuple(a-b for a, b in zip(new, old, strict=True))


def root(x):
    answer = F(isqrt(x.numerator), isqrt(x.denominator))
    assert answer*answer == x
    return answer


def phase(v):
    x, y = v
    return -y, x


def reset_sum(base):
    """Sum of squared real and imaginary outputs, indexed by first visit."""
    total = F(0)
    for t in range(len(base)+1):
        # The second coordinate here is the imaginary part.
        v = (F(0), F(0))
        w = (F(0), F(1)) if t == 0 else (F(0), F(0))
        if t:
            v = (F(1), F(0))
        for s, C in enumerate(base, 1):
            a, b, c, d = C
            diag = b == c == 0
            assert diag or a*d == b*c
            v, w = zip(*(act(tuple(map(root, C)), pair) for pair in zip(v, w)))
            if not diag:
                w = phase(w)
            if s < t:
                w = F(0), F(0)
            if s == t:
                v = F(0), F(0)
        total += sum((x+y)**2 for x, y in zip(v, w))
    return total


def make(layers):
    """Uniform factors over both letters using the absolute entry sum bound."""
    n = len(layers)
    C = []
    for options in layers:
        bound = max(sum(map(abs, M))/T[0] for T, S in options for M in (T, S))
        C.append(bound)
    data = []
    for s, options in enumerate(layers):
        row = []
        for T, S in options:
            D = scale(2*n*prod(C)/C[s]/T[0], difference(S, T))
            row.append((scale(1/C[s]/T[0], T), D, scale(1/C[s]/T[0], S)))
            assert all(sum(x*x for x in M) <= 1 for M in row[-1])
        data.append(row)
    return data


def squares(path, data, word):
    n = len(path)
    A = prod(T[0] for T, S in path)
    base = [T for T, S in path]
    reset = reset_sum(base)
    assert reset == value(base)-A
    total = reset
    previous = value(base)
    for t in range(n):
        x = y = F(1)
        losses = F(0)
        for s, bit in enumerate(word):
            M = data[s][bit][2 if s < t else 0 if s > t else 1]
            a, b, c, d = M
            gap = 1-sum(w*w for w in M)
            assert gap >= 0
            losses += gap*x*x + gap*y*y + (a*y-b*x)**2 + (c*y-d*x)**2
            x, y = act(M, (x, y))
        piece = A*((1+x)**2+(1+y)**2+losses)/(4*n)
        updated = value([S if s <= t else T for s, (T, S) in enumerate(path)])
        assert piece == A/n+updated-previous
        total += piece
        previous = updated
    assert total == value([S for T, S in path])
    return total


def example(d, signed):
    # Same choice pattern as in probes.md, with shorter exponents for replay.
    tiny = F(2)**(-32*d*d)
    layers = []
    for i in range(d):
        pair = []
        for bit in (0, 1):
            z = F(4)**((i+1)*(2*bit-1))
            T = z, F(0), F(0), 1/z
            S = tuple(x + (-tiny if signed and x else tiny) for x in T)
            pair.append((T, S))
        layers.append(pair)
        if i+1 < d:
            layers.append([(I, tuple(x+tiny for x in I)),
                           (J, tuple(x+(-tiny if signed else tiny)*y for x, y in zip(J, I)))])
    return layers


if __name__ == "__main__":
    for d, signed in [(3, False), (4, False), (3, True)]:
        layers = example(d, signed)
        data = make(layers)
        n = len(layers)
        for word in product(range(2), repeat=n):
            path = [pair[x] for pair, x in zip(layers, word)]
            squares(path, data, word)
        print("words", 2**n, "sites", n, "signed differences", signed)
    try:
        make([[(I, J), (I, I)]])
    except AssertionError:
        print("large change exceeds the contractive budget")
    else:
        raise AssertionError("expected an oversized transfer")
