"""Exhaust weighted peeling on small tables. Only the gate reduction is tested."""

from functools import cache
from itertools import product


def simulate(weights, table, a, d):
    n = len(weights)
    cube = range(1 << n)
    bit = [1 << i for i in range(n)]

    @cache
    def peel(remaining, forced, width):
        total = sum(remaining)
        scores = [sum(w for w, b in zip(remaining, bit) if x & b) for x in cube]
        f = [q > a + width or (q >= a and table[x | forced])
             for x, q in enumerate(scores)]
        if total < a:
            assert not any(f)
            return [False] * len(cube)
        # A pair of monotone encodings reverses the order on every layer.
        # Zero coefficients correspond to bits already forced.
        mask = sum(b for w, b in zip(remaining, bit) if w)
        enc = [(q * len(cube) + (x & mask), q * len(cube) - (x & mask))
               for x, q in enumerate(scores)]
        accepted = [enc[x] for x, q in enumerate(scores) if q == a and f[x]]
        sl = [q > a or any(u <= s and v <= t for u, v in accepted)
              for (s, t), q in zip(enc, scores)]
        if not width:
            assert sl == f
            return sl
        counts = [0] * len(cube)
        for i, w in enumerate(remaining):
            if w:
                new = remaining[:i] + (w - 1,) + remaining[i+1:]
                child = peel(new, forced | bit[i], width - 1)
                for x in cube:
                    counts[x] += w * child[x]
        result = [sl[x] and counts[x] >= total-a for x in cube]
        assert result == f
        return result
    result = peel(weights, 0, d)
    assert list(table) == result
    return peel.cache_info().currsize


def main():
    tests = nodes = 0
    for n in range(1, 5):
        cube = range(1 << n)
        patterns = list(product(range(1, 4), repeat=n)) if n <= 3 else [
            (1, 1, 1, 1), (1, 2, 2, 5), (13, 1, 4, 2)]
        tables = [t for t in product((False, True), repeat=len(cube))
                  if all(not t[x] or t[x | (1 << i)] for x in cube for i in range(n))]
        for weights in patterns:
            scores = [sum(w for i, w in enumerate(weights) if x >> i & 1) for x in cube]
            for t in tables:
                first = min((q for q, b in zip(scores, t) if b), default=sum(weights)+1)
                last = max((q for q, b in zip(scores, t) if not b), default=-1)
                for d in range(4):
                    for a in range(max(0, last-d), first+1):
                        tests += 1
                        nodes += simulate(weights, t, a, d)
    # Arbitrarily expensive to expand into individual positions.
    huge = 1 << 256
    nodes += simulate((huge, huge, 1), (0, 1, 0, 1, 0, 1, 0, 1), huge, 1)
    print("weighted intervals, subproblems including large control", tests, nodes)


if __name__ == "__main__":
    main()
