"""Exact column contraction for the free fields. No graph or history input."""
from fractions import Fraction
from itertools import product

D, N = (2, 1), (1, 3)
DIGITS = range(1, 7)
CARRIES = range(-1, 3)


def schedules(w):
    """List each word with a feasible row-total path exactly once."""
    assert w >= 1

    def extend(path, totals):
        if len(path) == w-1:
            yield path
            return
        for p, q in (D, N):
            out = set()
            for t in totals:
                for delta in range(-3, 4):
                    u, rem = divmod(p*t - delta, q)
                    if not rem and w <= u <= 6*w:
                        out.add(u)
            if out:
                yield from extend(path + ((p, q),), out)

    yield from extend((), range(w, 6*w+1))


def count_word(path):
    """A mixed vector of new and old carries, with one digit during a sweep."""
    w = len(path)+1
    ways = dict.fromkeys(product(CARRIES, repeat=w-1), 1)
    for _ in range(w):
        tmp = {(a, d): z for a, z in ways.items() for d in DIGITS}
        for i, (p, q) in enumerate(path):
            step = {}
            for (a, d), z in tmp.items():
                for b in CARRIES:
                    v, rem = divmod(p*d + a[i] - b, q)
                    if not rem and v in DIGITS:
                        key = a[:i]+(b,)+a[i+1:], v
                        step[key] = step.get(key, 0) + z
            tmp = step
        ways = {}
        for (a, _), z in tmp.items():
            ways[a] = ways.get(a, 0) + z
    return sum(ways.values())


def terminal(w):
    return 2 * 4**(w+1)


def evaluate(w):
    return terminal(w) * sum(map(count_word, schedules(w)))


def cycle(h, r, flip, w):
    """Exact rational slopes, returning to 3 after h steps. Test one period."""
    a = [Fraction(3), Fraction(1 if flip else 6), Fraction(2)]
    pairs = [N, D] if flip else [D, N]
    correction = Fraction(6**r, 2**h) - 1

    def scale(j):
        return 1 + correction * Fraction(j-2, h-2)

    for j in range(2, h):
        b = 2*a[-1]*scale(j+1)/scale(j)
        pairs.append(D if b < 6 else N)
        a.append(b if b < 6 else b/6)
    assert a[h] == 3 and len(pairs) == h
    assert all(1 <= x <= 6 for x in a)
    prefixes = [[(3*i*x.numerator+x.denominator)//(3*x.denominator)
                 for i in range(w+1)] for x in a]
    for row in prefixes:
        assert all(b-c in DIGITS for c, b in zip(row, row[1:]))
    for j, (p, q) in enumerate(pairs):
        assert 3*w*abs(p*a[j]-q*a[j+1]) <= 1
        assert all(p*x-q*y in CARRIES for x, y in zip(prefixes[j], prefixes[j+1]))
    assert prefixes[0] == prefixes[-1]
    return tuple(pairs)


def check():
    for w in range(1, 6):
        ways = {s: count_word(s) for s in schedules(w)}
        value = terminal(w)*sum(ways.values())
        if w <= 4:
            for s in product((D, N), repeat=w-1):
                assert count_word(s) == ways.get(s, 0)
        if w <= 3:
            assert value == (192, 73728, 113906688)[w-1]
        print("side, total-feasible, realized, A, bits",
              w, len(ways), sum(z > 0 for z in ways.values()), value, value.bit_length())
    for w in (8, 16, 32, 64):
        print("side, total-feasible", w, sum(1 for _ in schedules(w)))
    h, r, w = 137, 53, 412
    assert 3*h == w-1
    blocks = [cycle(h, r, flip, w) for flip in (False, True)]
    words = {u+v+z for u, v, z in product(blocks, repeat=3)}
    assert len(words) == 8
    print("verified eight distinct schedules at side", w)


if __name__ == "__main__":
    check()
