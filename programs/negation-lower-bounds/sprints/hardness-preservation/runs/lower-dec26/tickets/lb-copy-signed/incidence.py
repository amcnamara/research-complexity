"""Finite checks for (2)-(5) and the private indices. No graph search."""
from collections import Counter
from functools import cache
from itertools import product


# axis, sign, shift flag. Letters act from left to right in a word.
moves = tuple(product(range(2), (1, -1), (0, 1)))


def act(x, letter):
    i, s, b = letter
    y = list(x)
    y[i] += s * (y[1-i] + b)
    return tuple(y)


def trajectory(x, word, modulus=None):
    yield x
    for letter in word:
        x = act(x, letter)
        if modulus:
            x = tuple(u % modulus for u in x)
        yield x


def flip(word):
    return tuple((i, -s, b) for i, s, b in reversed(word))


def unit(i, d):
    w = ((i, -1, 0), (i, 1, 1))
    return (w if d >= 0 else flip(w)) * abs(d)


@cache
def translate(i, d):
    if d == 0:
        return ()
    traces = [2, 3]
    while traces[-1] <= abs(d):
        traces.append(3 * traces[-1] - traces[-2])
    traces[0] = 1
    rem = abs(d)
    digits = []
    for v in reversed(traces[:-1]):
        c, rem = divmod(rem, v)
        assert c <= 2
        digits.append(c if d >= 0 else -c)
    assert rem == 0
    a = ((1, 1, 0), (0, 1, 0))
    out = unit(i, digits[-1])
    for matrix in (a, flip(a)):
        w = ()
        for c in digits[:-1] + [0]:
            w = flip(matrix) + w + matrix + unit(i, c)
        out += w
    return out


def points(n):
    return tuple(product(range(n), repeat=2))


def load(R, ell):
    """One copy. Common denominator ell^4, also for singletons."""
    r = R // ell
    cells = {u: tuple(tuple(R*i//r + a for i, a in zip(u, offset))
                      for offset in points(ell)) for u in points(r)}
    assert len({x for row in cells.values() for x in row}) == r*r*ell*ell
    visits = Counter()
    traffic = Counter()
    pairs = wraps = 0
    longest = 1
    for u, starts in cells.items():
        for x in starts:
            visits[x] += ell**2
        for move in moves:
            i, s, _ = move
            raw = act(u, move)
            v = tuple(w % r for w in raw)
            k = tuple(w // r for w in raw)
            if u == v:
                continue
            linear = (i, s, 0)
            for x, y in product(starts, cells[v]):
                pairs += 1
                wraps += int(any(k))
                delta = tuple(a-b+R*w for a, b, w in zip(y, act(x, linear), k))
                assert max(map(abs, delta)) <= 5*ell
                word = (linear,) + translate(0, delta[0]) + translate(1, delta[1])
                route = list(trajectory(x, word, R))
                assert route[-1] == y
                longest = max(longest, len(route))
                visits.update(set(route))
                for j, z in enumerate(route):
                    traffic[(move, delta, j, z)] += 1
    # The pointwise injection used in (4), for all visits before cycle erasure.
    assert max(traffic.values()) == 1
    assert max(visits.values()) <= 1000*longest*ell**2
    return pairs, wraps, longest


def local_paths():
    checks = 0
    for k in range(9):
        feasible = Counter()
        for bits in product((0, 1), repeat=2*k+1):
            checks += 1
            if all(a+b == 1 for a, b in zip(bits, bits[1:])):
                feasible[bits[0], bits[-1]] += 1
        assert feasible == {(0, 0): 1, (1, 1): 1}
    # A split path has 2*c-1 vertices. The one vacant vertex must be a port.
    for c in range(1, 10):
        feasible = Counter()
        for edges in product((0, 1), repeat=2*c-2):
            checks += 1
            degree = [a+b for a, b in zip((0,)+edges, edges+(0,))]
            if max(degree) <= 1 and all(degree[1::2]):
                feasible[tuple(i for i, deg in enumerate(degree) if not deg)] += 1
        assert feasible == {(2*i,): 1 for i in range(c)}
    return checks


if __name__ == "__main__":
    for d in range(-2048, 2049):
        for i in range(2):
            x = (19, -37)
            y = list(x)
            y[i] += d
            w = translate(i, d)
            assert len(w) <= 16*(abs(d).bit_length()+1)+4
            assert list(trajectory(x, w))[-1] == tuple(y)
    print("translations", 2 * 4097, "local paths", local_paths())
    tests = [(6, 2), (7, 2), (10, 3), (11, 3), (13, 4), (17, 5)]
    for R, ell in tests:
        print("R, ell, pairs, wrap pairs, max positions", R, ell, *load(R, ell))
