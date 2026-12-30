"""Finite checks for the marked strip face. No topology is assumed by the code.

Use all ambient marks, including reciprocal edges. Compare assignments,
not just counts. Maintaining explicit tied sets is for these small tests only.
"""

from functools import cache
from itertools import combinations, product
from math import comb
from random import Random

STATES = tuple(product(range(2), repeat=2))


def bit(value, i):
    return (value >> i) & 1


def marks(a):
    """Print each mark as the parity mask of its still free vertices."""
    n = 2 * a
    width = 2 * a + 1
    directed = {}
    result = []
    for i in range(n):
        row = [
            1 << ((i - a) * width + k) if i >= a and k < width else 0
            for k in range(2 * n - 1)
        ]
        result.extend(row)
        for d in (1, 2):
            result.extend(x ^ y for x, y in zip(row, row[d:]))
        others = [j for j in range(n) if i != j]
        directed.update({(i, j): row[2 * t + 1] for t, j in enumerate(others)})
    for i, j in combinations(range(n), 2):
        assert not (directed[i, j] and directed[j, i])
        result.append(directed[i, j] ^ directed[j, i])
    assert len(result) == 13 * comb(n, 2)
    assert len(set(result) - {0}) == 6 * a * a
    return result


def row_prices(a, keys, prices):
    """Group the prices. Check the resulting active marks have local scopes."""
    out = [{} for _ in range(a)]
    width = 2 * a + 1
    for key, price in zip(keys, prices, strict=True):
        if key:
            i = (key.bit_length() - 1) // width
            k = key >> (i * width)
            assert k << (i * width) == key
            low = (k & -k).bit_length() - 1
            assert k.bit_count() <= 2 and k.bit_length() <= low + 3
            out[i][k] = out[i].get(k, 0) + price
    return out


def best(candidates):
    maximum = None
    ties = set()
    for value, winners in candidates:
        if maximum is None or value > maximum:
            maximum = value
            ties = set(winners)
        elif maximum == value:
            ties.update(winners)
    return maximum, ties


def combine(*parts, bonus=0):
    return sum(v for v, _ in parts) + bonus, {
        sum(pieces) for pieces in product(*(tied for _, tied in parts))
    }


def tables(m, weights):
    """A layer j names the pair (x_j,x_{j+1}). A transition emits the new bit."""
    def price(k, y):
        return weights[k] * y

    @cache
    def segment(i, j):
        # Entry holds a score and the tied words on positions i+2 .. j+1.
        if i == j:
            return {(s, s): (0, {0}) for s in STATES}
        if i + 1 == j:
            result = {}
            for x, y, z in product(range(2), repeat=3):
                v = price(1 << (j + 1), z)
                v += price(3 << j, y ^ z) + price(5 << (j - 1), x ^ z)
                result[((x, y), (y, z))] = (v, {z << (j + 1)})
            return result
        k = (i + j) // 2
        left, right = segment(i, k), segment(k, j)
        return {(s, t): best(combine(left[s, h], right[h, t]) for h in STATES
                             if (s, h) in left and (h, t) in right)
                for s, t in product(STATES, repeat=2)}

    @cache
    def start(j, t):
        def initial(x, y):
            v = price(1, x) + price(2, y) + price(3, x ^ y)
            return v, {x + 2 * y}

        return best(combine(initial(*s), entry)
                    for (s, end), entry in segment(0, j).items() if end == t)

    @cache
    def finish(i, s):
        return best(entry for (begin, _), entry in segment(i, m).items() if begin == s)

    def join(i, j, hole):
        if hole is None:
            for (s, t), entry in segment(i, j).items():
                yield s, t, 0, entry
        else:
            for (u, v), mid in segment(hole - 1, hole).items():
                for (s, a), left in segment(i, hole - 1).items():
                    if u != a:
                        continue
                    for (b, t), right in segment(hole, j).items():
                        if v == b:
                            yield s, t, u[0] ^ v[1], combine(left, mid, right)

    def query(i, j, hole, scale):
        return best(combine(start(i, s), entry, finish(j, t),
                            bonus=scale * (s[0] ^ s[1] ^ t[0] ^ t[1] ^ skip))
                    for s, t, skip, entry in join(i, j, hole))

    return best(start(m, s) for s in STATES), query


def score(terms, word):
    return sum(cost * ((key & word).bit_count() % 2) for key, cost in terms)


def probes(m):
    for i, j in combinations(range(m + 1), 2):
        for h in [None, *range(i + 1, j + 1)]:
            key = (3 << i) ^ (3 << j)
            if h is not None:
                key ^= 5 << (h - 1)
            yield i, j, h, key


def check(a):
    rng = Random(41)
    m = 2 * a - 1
    width = m + 2
    keys = marks(a)
    seen = tied = 0
    for radius in (0, 1, 1, 4):
        prices = [rng.randint(-radius, radius) for _ in keys]
        rows = row_prices(a, keys, prices)
        computed = []
        for irow, row in enumerate(rows):
            raw = [score(row.items(), x) for x in range(1 << width)]
            plain, query = tables(m, row)
            assert plain == best((s, {x}) for x, s in enumerate(raw))
            computed.append(plain)
            for i, j, h, key in probes(m):
                for scale in (1, -2):
                    direct = best((s + scale * ((key & x).bit_count() % 2), {x})
                                  for x, s in enumerate(raw))
                    assert direct == query(i, j, h, scale), (irow, i, j, h, scale)
                    seen += 1
                    tied += len(direct[1]) > 1
        if a == 2:
            # Independently score every whole face vertex, before grouping.
            total = best((score(zip(keys, prices), x), {x}) for x in range(1 << (a * width)))
            assert total == combine(*[(v, {x << (width * i) for x in ties})
                                      for i, (v, ties) in enumerate(computed)])
    # Every possible exposure on one row. Compare to all competing rows.
    local = list(rows[0])
    readings = [sum(((k & x).bit_count() % 2) << j for j, k in enumerate(local))
                for x in range(1 << width)]
    for y in readings:
        base = y.bit_count()
        assert all(2 * (y & z).bit_count() - z.bit_count() <= base - 2
                   for z in readings if y != z)
    print(f"a={a} marks={len(keys)} row probes={seen} tied={tied} exposures={len(readings)}")


if __name__ == "__main__":
    for half in (2, 3, 4):
        check(half)
