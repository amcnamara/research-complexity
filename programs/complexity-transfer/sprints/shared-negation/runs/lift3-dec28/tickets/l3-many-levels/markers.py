"""Finite control of the monotone marker and its horizontal falls."""
from itertools import product


def tag(bits, sign):
    pairs = list(zip(bits[::2], bits[1::2]))
    n = 1 << len(pairs)
    if any(a and b for a, b in pairs):
        return 2*n+2
    if not all(a or b for a, b in pairs):
        return 0
    i = sum(b << j for j, (_, b) in enumerate(pairs))
    return 2*i+2+sign


def check(m):
    n = 1 << m
    codes = {(tuple((i >> j) & 1 for j in range(m)), 2*i+2)
             for i in range(n)}
    edges = 0
    for bits in product(range(2), repeat=2*m):
        pairs = list(zip(bits[::2], bits[1::2]))
        high = any(a and b for a, b in pairs)
        for sign in (0, 1):
            z = tag(bits, sign)
            terms = [v+sign for pattern, v in codes
                     if all(pair[t] for pair, t in zip(pairs, pattern))]
            implemented = max(([2*n+2] if high else [0]) + terms)
            assert implemented == z
            assert z % 2 <= sign
            if not sign:
                assert z <= tag(bits, 1)
                edges += 1
            for i, x in enumerate(bits):
                if not x:
                    assert z <= tag(bits[:i]+(1,)+bits[i+1:], sign)
                    edges += 1
    forced = [j % 2 for j in range(2, 2*n+2)]
    assert sum(a > b for a, b in zip(forced, forced[1:])) == n-1
    return edges


if __name__ == '__main__':
    print("cube edges checked", sum(check(m) for m in range(1, 6)))
