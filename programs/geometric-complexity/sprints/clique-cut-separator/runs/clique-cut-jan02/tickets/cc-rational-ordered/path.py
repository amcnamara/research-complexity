"""Finite controls for the explicit path family. No external dependencies."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as Q


def add(a, b, p):
    return tuple((x+y) % p for x, y in zip(a, b))


def words(p, d, value):
    return [x + ((value-sum(x)) % p,) for x in product(range(p), repeat=d-1)]


def states(x, moves, p):
    result = [x]
    for t in moves:
        result.append(add(result[-1], t, p))
    return result


def path_readings(p, d, n):
    # A variable is a whole move or a single state coordinate.
    variables = [('D', i, 0) for i in range(n)]
    variables += [('X', i, j) for i in range(n+1) for j in range(d)]
    queries = list(combinations(variables, 2))
    remembered = {}
    cases = 0
    for label in product(range(2), repeat=n):
        freq = {q: Counter() for q in queries}
        for x in product(range(p), repeat=d):
            for steps in product(*(words(p, d, bit) for bit in label)):
                xs = states(x, steps, p)
                assert sum(add(xs[-1], tuple(-i for i in xs[0]), p)) % p == sum(label) % p
                for q in queries:
                    out = tuple(steps[i] if name == 'D' else xs[i][j] for name, i, j in q)
                    freq[q][out] += 1
                cases += 1
        for q in queries:
            key = q, tuple(label[i] for name, i, _ in q if name == 'D')
            assert remembered.setdefault(key, freq[q]) == freq[q]
    return cases, len(remembered)


def components(n, moves):
    start = 0
    for i in range(n+1):
        if i not in moves:
            yield range(start, i+1)
            start = i+1


def restrictions(p, d, n):
    # Check consistency and independence with two observed moves and
    # two inspected state positions, using a fixed path and conditioning.
    checked = 0
    for known in combinations(range(n), 2):
        specified = {i: tuple((i+2*j) % p for j in range(d)) for i in known}
        for obs in combinations(range(n+1), 2):
            seen = None
            for parity in range(p):
                runs = {}
                for c in components(n, specified):
                    locations = [i for i in obs if i in c]
                    if not locations:
                        continue
                    # Label the first state by an arbitrary total, including
                    # different totals at the starts of distinct components.
                    hist = Counter()
                    for v in words(p, d, (parity + c.start) % p):
                        walk = states(v, [specified[i] for i in c[:-1]], p)
                        hist[tuple((walk[i-c.start][0], walk[i-c.start][1])
                                   for i in locations)] += 1
                    runs[c.start] = hist
                assert seen is None or seen == runs
                seen = runs
                checked += 1
    return checked


def isolation(p):
    # The first two coordinates distinguish the four paths by at most
    # two halvings, then every remaining state and move is fixed.
    d = 9
    n = 4
    data = {}
    label = (1, 1, 0, 1)
    for a, b in product(range(2), repeat=2):
        init = (a, b) + (0,)*(d-2)
        moves = [words(p, d, bit)[a+2*b] for bit in label]
        x = states(init, moves, p)
        readings = tuple(v for state in x for v in state)+tuple(moves)
        data[readings] = Q(1, 4)
    active = set(data)
    chosen = []
    while len(active) > 1:
        pos = next(i for i in range(len(next(iter(active))))
                   if len({v[i] for v in active}) > 1)
        chosen.append(pos)
        value = min(v[pos] for v in active)
        active = {v for v in active if v[pos] == value}
        assert sum(data[v] for v in active) <= Q(1, 2**len(chosen))
    assert len(chosen) == 2
    row = next(iter(active))
    for i in range(n):
        move = row[(n+1)*d+i]
        assert sum(move) % p == label[i]
        for j in range(d):
            assert (row[i*d+j]+move[j]) % p == row[(i+1)*d+j]
    return len(chosen)


def bounds():
    cases = 0
    for b in list(range(2, 128)) + [1025, 1 << 24]:
        q = (b-1).bit_length()+5
        delta = Q(1, 16*b)
        h = 1+delta
        for _ in range(q-3):
            h = (h+2*delta)/2
        assert h < Q(1, b)
        assert 2*q < 2*q+1
        cases += 1
    return cases


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for p in (2, 3):
        print("Alphabet, paths and signature cases", p, *path_readings(p, 3, 2))
        print("Restricted path checks and halving steps", restrictions(p, 5, 6), isolation(p))
    print("Stopping bounds", bounds())
