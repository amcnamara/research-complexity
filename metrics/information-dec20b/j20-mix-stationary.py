"""Exact stationary reset checks, with arbitrary hidden schedule weights."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from collections import Counter

alphabet = tuple(product((0, 1), (-1, 1)))
stationary = (F(41, 57), F(0), F(16, 57))
control = (F(89, 128), F(0), F(39, 128))


def apply(state, letter):
    a, b, c = state
    reset, s = letter
    if reset:
        return (((2+s)*a+(2-s)*c)/8, F(0), F(0))
    return ((9*a-24*s*b+16*c)/100,
            (12*s*(a-c)-7*b)/100, (16*a+24*s*b+9*c)/100)


def average(state):
    return tuple(map(sum, zip(*(apply(state, x) for x in alphabet))))


@cache
def path(state, word):
    return state if not word else apply(path(state, word[:-1]), word[-1])


def prob(state, word):
    a, _, c = path(state, word)
    return a+c


def positive(a, b):
    # a+b sqrt(3) >= 0
    return (a>=0 and (b>=0 or a*a>=3*b*b)) or (b>=0 and 3*b*b>=a*a)


def split_check():
    assert average(stationary) == stationary
    assert average(control) != control
    assert average(control)[0]-average(control)[2] == F(57, 128)
    for p in (stationary, control, (F(0), F(0), F(1))):
        assert sum(apply(p, c)[0] for c in alphabet) + sum(apply(p, c)[2] for c in alphabet) == 1
    words = [w for n in range(4) for w in product(alphabet, repeat=n)]
    # The stored pair (x, y) denotes the unit vector (x, y * sqrt(3)).
    vertices = ((F(1), F(0)), (F(-1, 2), F(1, 2)), (F(-1, 2), F(-1, 2)))
    def future(v, w):
        # Formal trace-one matrix with polarization twice the unit vertex.
        x, y = v
        return prob((F(1, 2)+x, F(0), F(1, 2)-x), w), prob((F(0), y, F(0)), w)
    for w in words:
        m = prob(stationary, w)
        assert m > 0
        assert sum(prob(stationary, (x,)+w) for x in alphabet) == m
        assert sum(prob(stationary, w+(x,)) for x in alphabet) == m
        for v in vertices:
            z = future(v, w)
            assert positive(*z)
            assert tuple(map(sum, zip(*(future(v, w+(x,)) for x in alphabet)))) == z
    for u in words:
        a, b, c = path(stationary, u)
        for w in words:
            real = imag = 0
            for x, y in vertices:
                s, t = (a+c+(a-c)*x)/3, 2*b*y/3
                assert positive(s, t)
                p, q = future((x, y), w)
                real += s*p+3*t*q
                imag += s*q+t*p
            assert imag == 0 and real == prob(stationary, u+w)
    print("Hankel cells", len(words)**2, "future rows", 3*len(words))


def condition(width, n, seed):
    schedule = [1]+[0]*n+[1]
    layers = []
    for t, kind in enumerate(schedule):
        layer = {}
        for i in range(width):
            num = {}
            for j, (k, s) in product(range(width), alphabet):
                a = (17*t+3*i+2*j+seed+4*k+5*s+i*j) % 13
                if k == kind and ((t+2*i+seed)%7==0 or seed==0):
                    a = 0
                num[j, k, s] = a
            total = sum(num.values())
            layer[i] = [(j, s, F(a, total)) for (j, k, s), a in num.items() if k == kind and a]
        layers.append(layer)
    h = {i: F(1) for i in range(width)}
    transformed = []
    null = 0
    for row in reversed(layers):
        g = {i: sum(p*h[j] for j, s, p in ts) for i, ts in row.items()}
        tmp = {i: [(j, s, p*h[j]/g[i]) for j, s, p in ts if h[j]]
               for i, ts in row.items() if g[i]}
        assert all(sum(a for j, s, a in ts)==1 for ts in tmp.values())
        null += len(g)-len(tmp)
        transformed.append(tmp)
        h = g
    def generate(init, trans):
        current = {((), i): q for i, q in init.items() if q}
        for row in trans:
            newer = Counter()
            for (w, i), a in current.items():
                for j, s, p in row[i]:
                    newer[w+(s,), j] += a*p
            current = newer
        return current
    direct = generate({i: F(1, width) for i in range(width)}, layers)
    z = sum(direct.values())
    assert z == sum(h.values())/width
    if z:
        deployed = generate({i: h[i]/(width*z) for i in h}, reversed(transformed))
        assert deployed == {key: p/z for key, p in direct.items()}
    return len(direct), null, int(not z)


if __name__ == "__main__":
    split_check()
    rows = [condition(w, n, k) for w in (2, 3) for n in (2, 4, 6) for k in range(8)]
    print("comparisons", len(rows), "paths, null states, absent schedules", list(map(sum, zip(*rows))))
