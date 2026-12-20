"""Deterministic exact controls. Python 3.13 standard library."""
from fractions import Fraction as F
from itertools import product
from math import ceil, factorial

Z, U = F(0), F(1)


def corners(x, M):
    axes = []
    for t in x[1:]:
        j = int(t*M)
        f = t*M-j
        axes.append([(F(j, M), 1-f)]+([(F(j+1, M), f)] if f else []))
    out = {}
    for choices in product(*axes):
        a = tuple(t for t, p in choices)
        p = U
        for t, w in choices:
            p *= w
        out[(1-sum(a),)+a] = p
    assert all(p > 0 for p in out.values()) and sum(out.values()) == 1
    for i, t in enumerate(x):
        assert sum(p*v[i] for v, p in out.items()) == t
    return out


# Clean letters form a stationary chain T = (Id + 1*pi)/2. Rows are
# next-letter masses, equivalently total and last q-1 future coordinates.
def step(x, b, pi):
    t = tuple(v*(F(99, 100)*(a == b)+F(1, 100*len(pi))) for a, v in enumerate(x))
    return tuple((v+sum(t)*p)/2 for v, p in zip(t, pi))


def transition(x, y, pi, M):
    state, prob = x, U
    for b in y:
        t = step(state, b, pi)
        den = sum(t)
        prob *= den
        state = tuple(a/den for a in t)
    w = corners(state, M)
    for z in w:
        assert all(2*v >= p for v, p in zip(z, pi)), "simplex"
    return prob, w


def exhaustive(pi, g, M, blocks):
    alphabet = tuple(product(range(len(pi)), repeat=g))
    initial = corners(pi, M)
    pending, rules = set(initial), {}
    while pending:
        x = pending.pop()
        rules[x] = {y: transition(x, y, pi, M) for y in alphabet}
        assert sum(p for p, _ in rules[x].values()) == 1
        for _, w in rules[x].values():
            pending.update(z for z in w if z not in rules)
    count = 0
    for words in product(alphabet, repeat=blocks):
        dist, target = initial, pi
        for y in words:
            new = {}
            for x, a in dist.items():
                p, weights = rules[x][y]
                for z, c in weights.items():
                    new[z] = new.get(z, Z)+a*p*c
            dist = new
            for b in y:
                target = step(target, b, pi)
            for i in range(len(pi)):
                assert sum(a*x[i] for x, a in dist.items()) == target[i]
        count += 1
    return count, len(rules)*sum(len(pi)**j for j in range(g))


def prescribed(bits):
    # Binary clean law with rare second symbol. Minor on empty and 1.
    p = F(1, 2**bits)
    pi = (1-p, p)
    D = p*(1+p)/2 - p*p
    h = D/(2*factorial(2))
    g, bound = 1, 18*F(3, 4)
    while bound > h/2:
        bound *= F(3, 4)
        g += 1
    c = F(1, 200)**g/2
    M = ceil(1/(c*h))
    total, max_bits = 0, 0
    n = 2**bits
    for x in corners(pi, M):
        for y in ((0,)*g, (1,)*g, tuple(j % 2 for j in range(g))):
            # Unreduced integer prefix matrix products. The conditional
            # probabilities in (8) are ratios of successive masses.
            a, d = (int(M*z) for z in x)
            den = M
            for b in y:
                old = a+d
                a *= 199 if b == 0 else 1
                d *= 199 if b == 1 else 1
                a, d = n*a+(n-1)*(a+d), n*d+(a+d)
                den *= 400*n
                assert 2*n*old <= a+d <= 400*n*old
            max_bits = max(max_bits, den.bit_length())
            t = F(d, a+d)
            assert p/2+c*h <= t <= (1+p)/2-c*h
            if bits <= 32:
                prob, w = transition(x, y, pi, M)
                assert prob == F(a+d, den)
                assert sum(c0*z[1] for z, c0 in w.items()) == t
            else:
                j, f = divmod(M*d, a+d)
                assert (a+d-f)*j+f*(j+1) == M*d
                assert 2*n*j >= M and 2*n*(j+1) <= (n+1)*M
            total += 1
    return g, M.bit_length(), max_bits, total


def centered():
    # Two-dimensional Jordan example, T^n=(I+nJ)2^-n.
    count = 0
    for n in range(401):
        v = F(1+n, 2**n)
        assert 0 <= v <= 1 and v <= 3*6**2*F(3, 4)**n
        count += 1
    return count


if __name__ == "__main__":
    print("words, paid labels on aligned controls")
    print(exhaustive((F(2, 3), F(1, 3)), 3, 18, 3))
    print(exhaustive((F(1, 2), F(1, 3), F(1, 6)), 2, 1536, 3))
    # Deliberately violate the sufficient mesh condition. One reachable
    # rounded point then leaves the predicted simplex, despite exact means.
    try:
        exhaustive((F(1, 2), F(1, 3), F(1, 6)), 2, 24, 1)
    except AssertionError as exc:
        assert exc.args == ("simplex",)
        print("coarse grid violates inner simplex")
    else:
        raise AssertionError("negative control did not trigger")
    print("prescribed g, grid bits, product bits, paths")
    for bits in (2, 10, 32, 64, 128, 256):
        print(prescribed(bits))
    print("centered powers", centered())
