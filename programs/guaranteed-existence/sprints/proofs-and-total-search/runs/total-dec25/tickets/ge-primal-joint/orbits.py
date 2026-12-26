"""Prime by prime symmetrization of integer line covers. Digits 0,1,2 (*)."""
from collections import Counter
from itertools import permutations, product
from math import factorial


def primes(n):
    return [p for p in range(2, n+1) if all(p % j for j in range(2, p))]


def step(a, b):
    if not b:
        return a, 1, 0
    g, x, y = step(b, a % b)
    return g, y, x-(a//b)*y


def indices(n):
    for p in primes(n):
        a = n//p
        yield p, factorial(n)//(p**a * factorial(a))


def bezout(ns):
    a, *rest = ns
    g, c = a, [1]
    for b in rest:
        h, u, v = step(g, b)
        c = [x*u for x in c]+[v]
        g = h
    for i in range(1, len(ns)):
        q, c[i] = divmod(c[i], a)
        c[0] += q*ns[i]
    assert sum(x*y for x, y in zip(ns, c)) == 1
    assert sum(map(abs, c)) <= 1+2*len(ns)*max(ns)
    return c


def compress(w):
    p = len(w)
    t = list(w)
    for j in range(p):
        if all(w[(j+i) % p] == b for i, b in enumerate((0, 0, 1, 2, 1, 1)) if b != 2):
            t[(j+3) % p] = 2
    return tuple(t)


def cycle(p):
    words = {compress(w) for w in product(range(2), repeat=p) if any(w)}
    assert all(1 in w and w[1:]+w[:1] in words for w in words)
    assert len(words)+1 <= 63**(p//6)*2**(p % 6)
    seen = Counter()
    for w in words:
        for u in product(*(range(2) if x == 2 else [x] for x in w)):
            assert compress(u) == w
            seen[u] += 1
    assert len(seen) == 2**p-1 and set(seen.values()) == {1}
    return words


def line(n, p):
    a, r = divmod(n, p)
    result = Counter()
    for j in range(r):
        result[(2,)*(a*p) + (0,)*j + (1,) + (2,)*(r-1-j)] += 1
    if p < 7:
        for b in product(range(2), repeat=a):
            if any(b):
                w = tuple(x for mark in b for x in [1 if mark else 2]*p)
                result[w+(0,)*r] += (-1)**(sum(b)+1)
        for w in product(range(2), repeat=p*a):
            if any(w) and all(not all(w[i:i+p]) for i in range(0, a*p, p)):
                result[w+(0,)*r] += 1
    else:
        for parts in product([None, *cycle(p)], repeat=a):
            t = sum(x is not None for x in parts)
            if t:
                w = tuple(i for x in parts for i in (x or (2,)*p))
                result[w+(0,)*r] += (-1)**(t+1)
    return result


def verify_line(n, p):
    a = n//p
    f = line(n, p)
    values = Counter()
    for w, c in f.items():
        assert 1 in w
        for i in range(0, a*p, p):
            assert f[w[:i]+w[i+1:i+p]+w[i:i+1]+w[i+p:]] == c
            if i:
                assert f[w[:i-p]+w[i:i+p]+w[i-p:i]+w[i+p:]] == c
        for u in product(*(range(2) if x == 2 else [x] for x in w)):
            values[u] += c
    assert len(values) == 2**n-1 and set(values.values()) == {1}


def exact(n):
    """All actual orbit coefficients on the whole board, by distinct relabeled line lists."""
    mult = dict(indices(n))
    coeff = dict(zip(mult, bezout(list(mult.values()))))
    merged = Counter()
    m = 2*n
    for p in mult:
        f = line(n, p)
        # Sum over cosets by counting distinct images and their multiplicity.
        orbits = Counter(tuple(sorted((tuple(w[j] for j in pi), c)
                                      for w, c in f.items()))
                         for pi in permutations(range(n)))
        for key in orbits:
            factor = coeff[p]*orbits[key]*mult[p]//factorial(n)
            assert factor*factorial(n) == coeff[p]*orbits[key]*mult[p]
            for rows in product(key, repeat=m):
                w = tuple(x for x, c in rows)
                assert all(1 in x for x in w)
                assert any(sum(x[j] == 1 for x in w) > 1 for j in range(n))
                merged[w] += factor*(-1)**sum(c == -1 for _, c in rows)
    for b in product(range(2), repeat=m):
        if any(b):
            w = tuple((0,)*n if x else (2,)*n for x in b)
            merged[w] += (-1)**(sum(b)+1)
    values = Counter()
    masks = [w for w in merged if merged[w]]
    for w in masks:
        c = merged[w]
        for i in range(m-1):
            assert merged[w[:i]+(w[i+1], w[i])+w[i+2:]] == c
        for j in range(n-1):
            assert merged[tuple(v[:j]+(v[j+1], v[j])+v[j+2:] for v in w)] == c
        for y in product(*(range(2) if x == 2 else [x] for v in w for x in v)):
            values[y] += c
    assert len(values) == 2**(m*n) and set(values.values()) == {1}
    print('full', m, n, 'support/mass/peak/degree', len(masks),
          sum(abs(merged[w]) for w in masks), max(abs(merged[w]) for w in masks),
          max(sum(x != 2 for v in w for x in v) for w in masks))


if __name__ == "__main__":
    for p in (7, 11, 13, 17):
        print('cycle', p, 'with zero', len(cycle(p))+1)
    for n in range(2, 101):
        bezout(list(dict(indices(n)).values()))
        if n <= 12:
            for p in primes(n):
                verify_line(n, p)
    exact(2)
    exact(3)
