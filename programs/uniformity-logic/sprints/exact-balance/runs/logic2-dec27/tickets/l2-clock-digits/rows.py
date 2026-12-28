"""Two-sided row tests for the unaltered digit factor."""
from collections import defaultdict
from fractions import Fraction
from itertools import product

from schedules import DIGITS, CARRIES, D, N, terminal, evaluate


def adjacent(d, a, b, pair, outgoing):
    p, q = pair
    num, den = (p*d+a-b, q) if outgoing else (q*d+b-a, p)
    x, r = divmod(num, den)
    return x if not r and x in DIGITS else None


def advance(ways, outgoing):
    """Apply R to a column (outgoing) or apply R on the right to a row."""
    width = len(next(iter(ways)))
    result = defaultdict(int)
    for pair in (D, N):
        work = {(u, a): v for u, v in ways.items() for a in CARRIES}
        for i in range(width):
            tmp = defaultdict(int)
            for (u, a), v in work.items():
                for b in CARRIES:
                    # Given a whole row, generate the row whose weight we compute.
                    x = adjacent(u[i], a, b, pair, not outgoing)
                    if x:
                        tmp[u[:i]+(x,)+u[i+1:], b] += v
            work = tmp
        for (u, _), v in work.items():
            result[u] += v
    return result


def apply(initial, word, pair, outgoing):
    v = initial
    for d in word:
        v = tuple(sum(z for a, z in zip(CARRIES, v)
                      if adjacent(d, a, b, pair, outgoing)) for b in CARRIES)
    return v


def one(u, outgoing):
    return sum(sum(apply((1,)*4, u, pair, outgoing)) for pair in (D, N))


def matrix(word, pair, outgoing):
    return [apply(tuple(int(a == b) for a in CARRIES), word, pair, outgoing)
            for b in CARRIES]


def transfer(u, v):
    answer = 0
    for p, q in (D, N):
        x = lo = hi = 0
        for a, b in zip(u, v, strict=True):
            x += p*a-q*b
            lo, hi = min(x, lo), max(x, hi)
        answer += max(0, 4-hi+lo)
    return answer


def mean_loss(words, incoming, future, key):
    blocks = defaultdict(list)
    for u in words:
        blocks[key(u)].append(u)
    avg = sum(Fraction(sum(incoming[u] for u in rows)
                       * sum(future[u] for u in rows), len(rows))
              for rows in blocks.values())
    return sum(incoming[u]*future[u] for u in words)-avg


def average(ways, key):
    blocks = defaultdict(list)
    for u in ways:
        blocks[key(u)].append(u)
    result = {}
    for rows in blocks.values():
        v = sum(ways[u] for u in rows)/Fraction(len(rows))
        result.update(dict.fromkeys(rows, v))
    return result


def contractions():
    for w in range(1, 6):
        words = list(product(DIGITS, repeat=w))
        start = dict.fromkeys(words, 1)
        f, g = advance(start, False), advance(start, True)
        assert all((f[u], g[u]) == (one(u, False), one(u, True)) for u in words)
        if w <= 3:
            assert all(g[u] == sum(transfer(u, v) for v in words) for u in words)
            assert all(f[v] == sum(transfer(u, v) for u in words) for v in words)
        r = start
        for _ in range(w-1):
            r = advance(r, True)
        z = sum(r.values())
        assert terminal(w)*z == evaluate(w)
        print("side, Z, A, bits", w, z, z*terminal(w), (z*terminal(w)).bit_length())
        if w == 3:
            for u in ((1, 1, 2), (1, 2, 1), (2, 1, 1)):
                print(u, f[u], g[u])
            assert mean_loss(words, f, g, sorted_key) == 222
        if w < 3:
            continue
        future = start
        for _ in range(w-2):
            future = advance(future, True)
        assert sum(f[u]*future[u] for u in words) == z
        for key in (sum, sorted_key, ends_total, ends_hist):
            loss = mean_loss(words, f, future, key)
            print(key.__name__, "loss after one averaging", loss)
            if w <= 4:
                state = start
                for _ in range(w-2):
                    step = advance(state, True)
                    state = average({u: step[u] for u in words}, key)
                print("loss after averaging at all internal rows",
                      z-sum(f[u]*state[u] for u in words))
        if w == 4:
            for u in ((1, 1, 2, 2), (1, 2, 1, 2)):
                print(u, f[u], g[u], future[u])


def sorted_key(u):
    return tuple(sorted(u))


def ends_total(u):
    return u[0], u[-1], sum(u)


def ends_hist(u):
    return u[0], u[-1], sorted_key(u)


def local_loss():
    u, v = (1, 2)*7, (1,)*7+(2,)*7
    first = matrix(u, N, False)
    second = matrix(v, N, False)
    assert min(map(min, first)) == 854569 > 348540 == max(map(max, second))
    assert all(x > 10*y for r, s in zip(first, second) for x, y in zip(r, s))
    assert not any(map(any, matrix(v, D, False)))
    assert not any(map(any, matrix(u, D, False)))
    print("incoming on alternating and sorted blocks", first, second)


if __name__ == "__main__":
    contractions()
    local_loss()
