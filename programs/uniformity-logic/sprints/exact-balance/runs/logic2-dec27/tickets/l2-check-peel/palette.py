"""Independent diagonal extraction test using symmetric polynomials over Q[z]."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod


def plus(p, q):
    z = [Fraction()] * max(len(p), len(q))
    for v in (p, q):
        for i, x in enumerate(v):
            z[i] += x
    return tuple(z)


def times(p, q):
    if not p or not q:
        return ()
    z = [Fraction()] * (len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            z[i+j] += x*y
    return tuple(z)


def scale(p, a):
    return tuple(a*x for x in p)


def diagonal(b, cap, data):
    # Assign the first b power sums z/i. Subsequent powers are forced.
    p = [()] + [(0, Fraction(1, i)) for i in range(1, b+1)]
    e = [(Fraction(1),)]
    for j in range(1, b+1):
        v = ()
        for i in range(1, j+1):
            v = plus(v, scale(times(e[j-i], p[i]), (-1)**(i-1)))
        e.append(scale(v, Fraction(1, j)))
    for t in range(b+1, cap+1):
        v = ()
        for j in range(1, b+1):
            v = plus(v, scale(times(e[j], p[t-j]), (-1)**(j-1)))
        p.append(v)

    @lru_cache(None)
    def distinct(parts):
        if not parts:
            return (Fraction(1),)
        a, *rest = parts
        v = times(p[a], distinct(tuple(rest)))
        for j in range(len(rest)):
            child = rest[:]
            child[j] += a
            v = plus(v, scale(distinct(tuple(sorted(child))), -1))
        return v

    answer = Fraction()
    for (r, powers), coefficient in data.items():
        if tuple(sorted(powers)) != powers:
            continue
        parts = tuple(x for x in powers if x)
        repeats = prod(factorial(i) for i in Counter(parts).values())
        v = distinct(parts)
        if r < len(v):
            answer += coefficient*v[r]/repeats
    return answer


def shapes(n, max_size):
    if n == 0:
        yield ()
    for s in range(1, min(n, max_size)+1):
        for rest in shapes(n-s, s):
            yield (s,)+rest


def sample(b, n):
    aggregate = Counter()
    expected = Fraction()
    for k, sizes in enumerate(shapes(n, b), 1):
        base = Fraction((-1)**k*(k+1), k+2)
        expected += base
        marked = Counter()
        for picks in product(*(range(1, size+1) for size in sizes)):
            r = sum(picks)
            # Some overmarked families are absent. Their omission does
            # not read the auxiliary colours.
            if r > len(sizes) and (k+r) % 3 == 0:
                continue
            marked[r] += prod(comb(s, a) for s, a in zip(sizes, picks))
        # Forget the shape. Retain only ordinary exponents and mark count.
        hist = Counter({(0,)*b: 1})
        for s in sizes:
            nxt = Counter()
            for powers, ways in hist.items():
                for a in range(b):
                    key = list(powers)
                    key[a] += s
                    nxt[tuple(key)] += ways
            hist = nxt
        for r, choices in marked.items():
            for key, ways in hist.items():
                aggregate[r, key] += base*choices*ways
    assert diagonal(b, n, aggregate) == expected
    return len(aggregate)


if __name__ == "__main__":
    cases = [sample(b, n) for b in range(1, 5) for n in range(10)]
    print("diagonal tests, largest input support", len(cases), max(cases))
