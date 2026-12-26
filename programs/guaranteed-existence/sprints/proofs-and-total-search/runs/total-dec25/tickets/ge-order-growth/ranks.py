"""Signed ordered-rank tables by terminal interpolation, with direct moment checks."""

from functools import cache
from itertools import combinations
from math import prod


@cache
def lagrange(first, end, y, x):
    """Cardinal polynomial at integer x on the consecutive stencil [first,end)."""
    others = [j for j in range(first, end) if j != y]
    num = prod(x-j for j in others)
    den = prod(y-j for j in others)
    q, rem = divmod(num, den)
    assert rem == 0
    return q


def complete(previous, m, t, width):
    """Use degree width-1, with all retained ranks at least width."""
    def fill(k, suffix):
        end = suffix[0] if suffix else m
        result = {}
        if end-width < k:
            return result
        if k > 1:
            for last in range(width+k-1, end):
                result.update(fill(k-1, (last,) + suffix))
        first = max(end-width, width)
        for prefix in combinations(range(width, end), k-1):
            reduced = prefix + suffix
            scale = previous.get(reduced, 0)
            left = prefix[-1] + 1 if prefix else 0
            # For all moment tests, demand is computed using the FULL gap.
            # Interpolation for the residual only uses ranks still permitted.
            residual = {x: scale - result.get(prefix + (x,) + suffix, 0)
                        for x in range(left, end)}
            for y in range(first, end):
                correction = sum(v * lagrange(first, end, y, x)
                                 for x, v in residual.items() if v)
                if correction:
                    assert y >= left
                    key = prefix + (y,) + suffix
                    result[key] = result.get(key, 0) + correction
        return result

    return {key: v for key, v in fill(t, ()).items() if v}


def check(previous, current, m, t, width):
    assert all(len(s) == t and s[0] >= width and s[-1] < m and
               all(x < y for x, y in zip(s, s[1:])) for s in current)
    total = 0
    for s in combinations(range(m), t-1):
        fixed = previous.get(s, 0)
        for i in range(t):
            low = 0 if not i else 1+s[i-1]
            high = m if i == t-1 else s[i]
            for e in range(width):
                lhs = sum((x**e)*current.get(s[:i]+(x,)+s[i:], 0) for x in range(low, high))
                rhs = fixed * sum(x**e for x in range(low, high))
                assert lhs == rhs, (s, i, e, lhs, rhs)
                total += 1
    return total


def build(d, print_stats=False):
    m = 2**d
    weights = [{(): 1}]
    for t in range(1, d+1):
        width = 2**(d-t)
        current = complete(weights[-1], m, t, width)
        count = check(weights[-1], current, m, t, width)
        largest = max(map(abs, current.values()))
        assert largest <= (2*m)**(2*m)
        if print_stats:
            print(d, m, t, width-1, len(current), largest, count)
        weights.append(current)
    return weights


if __name__ == '__main__':
    print("depth ranks level degree nonzeros max_abs equations")
    for depth in range(1, 6):
        build(depth, True)
