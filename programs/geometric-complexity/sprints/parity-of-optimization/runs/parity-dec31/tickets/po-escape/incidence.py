"""Exact exposed terms of one invalid free-wall example, on fixed losing ties.

There is no target support evaluation. The price certificate consists of a
specified address, a tie and a particular zero or singleton competitor.
"""

from itertools import combinations, product


def dimensions(n):
    pairs = list(combinations(range(n), 2))
    assert len(pairs) >= n + 1
    return n + len(pairs), pairs


def word(x):
    return x + tuple(a*b for a, b in combinations(x, 2))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def diff(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b, strict=True))


def example(n):
    """All returned gates are binary + or max on physical wire indices."""
    dim, pairs = dimensions(n)
    gates = []

    def gate(op, i, j):
        gates.append((op, i, j))
        return dim + len(gates)  # 0 is zero, wires 1..dim are prices

    def add(a, b):
        return gate("+", a[0], b[0]), gate("+", a[1], b[1])

    def neg(a):
        return a[1], a[0]

    def sub(a, b):
        return add(a, neg(b))

    def high(a, b):
        l = gate("+", a[0], b[1])
        r = gate("+", a[1], b[0])
        return gate("max", l, r), gate("+", a[1], b[1])

    def low(a, b):
        return neg(high(neg(a), neg(b)))

    def scale(a, factor):
        assert factor > 0 and factor & (factor-1) == 0
        for _ in range(factor.bit_length()-1):
            a = add(a, a)
        return a

    zero = (0, 0)
    w = [(k+1, 0) for k in range(dim)]
    t = w[2*n]
    m = t
    big = 1 << (32*(n+1)-1).bit_length()
    base, end = [], []
    for i, z in enumerate(w[n:2*n]):
        a, b = add(z, t), sub(z, t)
        for r in (a, z, b):
            m = low(m, high(r, neg(r)))
        base.append(scale(z, 2*big))
        end.append(scale(high(b, low(a, neg(z))), 2*big))
        if i == 0:
            change = scale(low(a, neg(b)), 2*big)

    def mask(v, s):
        return sub(high(add(v, s), zero), high(s, zero))

    # Competitor uses only the first two singles and the same address.
    loss = add(mask(w[0], low(neg(change), neg(base[0]))),
               mask(w[1], low(change, neg(base[1]))))
    for i, j in pairs:
        base.append(low(base[i], base[j]))
        end.append(low(end[i], end[j]))
    a, b = zero, zero
    for v, r, s in zip(w, base, end, strict=True):
        a = add(a, mask(v, r))
        rise = mask(v, low(neg(r), s))
        fall = mask(v, low(r, neg(s)))
        b = add(b, sub(rise, fall))

    u = scale(m, big)
    bound = scale(u, 2)
    gamma = u
    for v in w:
        gamma = low(gamma, add(bound, v))
        gamma = low(gamma, sub(bound, v))
    for gap in (sub(loss, a), sub(sub(loss, a), b)):
        gamma = low(gamma, sub(scale(gap, 4*big), u))
    cap = scale(high(gamma, zero), 2)
    hinge = high(b, zero)
    f = high(neg(cap), low(add(a, hinge), cap))
    out = gate("+", f[0], f[1])
    return gates, hinge[0], out


def certificate(x, y):
    """An integer relative-interior price with a strict losing tie."""
    n = len(x)
    assert len(y) == n and x < y
    dim, _ = dimensions(n)
    h = next(i for i in range(n) if x[i] != y[i])
    q = int(h == 0)
    height = 4*(n+1)
    w = [0]*dim
    for i, (u, v) in enumerate(zip(x, y, strict=True)):
        w[n+i] = (4*u + 2*v - 3)*height + i + 1
    w[2*n] = 2*height
    w[q] = (1-2*x[q]) * (4*n+4)*height
    dx = diff(word(y), word(x))
    w[h] = -dx[h]*dot(w, dx)
    a = dot(w, word(x))
    assert a == dot(w, word(y))
    assert (1-x[q])*w[q] >= a + 2*height
    return tuple(w)


def exposed(gates, hinge, out, w):
    """Exact maximizing exponent sets, retaining both slots of every tie."""
    dim = len(w)
    values = [0, *w]
    faces = [{tuple(int(i == k+1) for k in range(dim))} for i in range(dim+1)]
    incoming = [()]*(dim+1)
    for op, i, j in gates:
        k = len(values)
        a, b = values[i], values[j]
        if op == "+":
            values.append(a+b)
            face = {plus(p, q) for p in faces[i] for q in faces[j]}
            incoming.append((i, j))
        else:
            values.append(max(a, b))
            incoming.append((i, j) if a == b else (i,) if a > b else (j,))
            face = set().union(*(faces[t] for t in incoming[-1]))
        assert 1 <= len(face) <= (1 if k < hinge else 2)
        faces.append(face)
    seen = {out}
    for k in reversed(range(dim+1, out+1)):
        if k in seen:
            seen.update(incoming[k])
    assert hinge in seen and len(incoming[hinge]) == 2
    assert len(faces[hinge]) == len(faces[out]) == 2
    l, r = incoming[hinge]
    return diff(next(iter(faces[l])), next(iter(faces[r]))), faces[out]


def check(n):
    gates, hinge, out = example(n)
    dim, _ = dimensions(n)
    k = (32*(n+1)-1).bit_length()
    assert len(gates) == 70*dim + (32+4*k)*n + 89 + 8*k
    # The first single price alone has target value one. The graph must fail.
    values = [0, 1] + [0]*(dim-1)
    for op, i, j in gates:
        a, b = values[i], values[j]
        values.append(a+b if op == "+" else max(a, b))
    assert values[out] % 2 == 0
    requests = set()
    labels = set()
    for x, y in combinations(product(range(2), repeat=n), 2):
        w = certificate(x, y)
        d, face = exposed(gates, hinge, out, w)
        residues = {tuple(a % 2 for a in p): p for p in face}
        l, r = word(x), word(y)
        assert set(residues) == {l, r}
        assert d == diff(r, l) == diff(residues[r], residues[l])
        assert not any(a % 2 for a in diff(residues[l], l))
        requests.add(tuple(a % 2 for a in d))
        labels.update(residues)
    size = 2**n
    assert len(labels) == size and len(requests) == size*(size-1)//2
    print(n, len(gates), hinge, len(labels), len(requests))


if __name__ == "__main__":
    print("n physical_gates shared_max_wire labels primitive_pairs")
    for order in (4, 5):
        check(order)
