"""Compare merged signed lists and positive partitions with source priority."""
from collections import Counter
from itertools import combinations, product
from math import comb
from joint import expand


def stars(n):
    rows = [((1 << n)-1) << (i*n) for i in range(n)]
    cols = [sum(1 << (i*n+j) for i in range(n)) for j in range(n)]
    return rows, cols


def outputs(n, k, positive):
    """A generator of actual occurrences. Ignore the original witness labels at merge."""
    rows, cols = stars(n)
    for pos, neg, label in expand(n, n):
        if label != "rectangle":
            yield pos, neg, 1
            continue
        available = [(r, True) for r in rows if not neg & r]
        available += [(c, False) for c in cols if not pos & c]
        assert all(not (pos | neg) & mask for mask, side in available)
        assert len({side for mask, side in available}) <= 1
        if not available:
            yield pos, neg, 1
            continue
        row = available[0][1]
        free = [mask for mask, _ in available]
        p, q = (pos, neg) if row else (neg, pos)

        def put(a, b, sign):
            return (a, b, sign) if row else (b, a, sign)

        if positive:
            def inspect(a, b, left):
                if not left:
                    yield put(a, b, 1)
                    return
                mask = left[0]
                yield put(a | mask, b, 1)
                while mask:
                    bit = mask & -mask
                    mask ^= bit
                    yield from inspect(a, b | bit, left[1:])
                    a |= bit
            yield from inspect(p, q, free)
            continue

        yield pos, neg, 1
        for j in range(1, min(k, len(free))+1):
            for group in combinations(free, j):
                sign = (-1)**(j+1)
                yield put(p | sum(group), q, sign)
                gaps = [mask & -mask for mask in group]
                rest = sum(group) - sum(gaps)
                for bits in product([0, 1], repeat=j):
                    bad = sum(bit for bit, chosen in zip(gaps, bits) if chosen)
                    yield put(p | rest, q | bad, -sign * (-1)**sum(bits))


def check(n, k, positive):
    count = 0
    coefficients = Counter()
    for p, q, sign in outputs(n, k, positive):
        count += 1
        coefficients[p, q] += sign
    coeff = {key: val for key, val in coefficients.items() if val}
    cap = n*n if positive else (k+3)*n-k-2
    degree = max((p | q).bit_count() for p, q in coeff)
    assert degree == cap
    rows, cols = stars(n)
    size = 1 << (n*n)
    allcells = size-1
    total = [0]*size
    credit = [0]*size
    for (p, q), weight in coeff.items():
        assert not p & q
        has_star = any(p & r == r for r in rows) or any(q & c == c for c in cols)
        if not has_star:
            assert any((p & r) >> (i*n) & ((q & s) >> (j*n)) and
                       (q & r) >> (i*n) & ((p & s) >> (j*n))
                       for (i, r), (j, s) in combinations(enumerate(rows), 2))
        free = allcells ^ (p | q)
        x = free
        while True:
            total[p | x] += weight
            if has_star:
                credit[p | x] += weight
            if x == 0:
                break
            x = (x-1) & free
    assert set(total) == {1}
    uncredited = Counter()
    for x in range(size):
        h = sum(x & r == r for r in rows) + sum(x & c == 0 for c in cols)
        if h == 0:
            assert credit[x] == 0
        elif positive or h <= k or h >= n-1:
            assert credit[x] == 1
        elif credit[x] != 1:
            assert credit[x] == 1-(-1)**k * comb(h-1, k)
            uncredited[h] += 1
    if positive:
        assert len(coeff) == count and n**n <= count < 100*n**n
    else:
        assert count <= ((n-1)*comb(2*n, n)+2)*(2**n+3**n)
        if k < n-2:
            assert uncredited[k+1] > 0
    mass = sum(abs(c) for c in coeff.values())
    biggest = max(map(abs, coeff.values()))
    print(n, "positive" if positive else f"k={k}", degree, count, len(coeff), mass,
          biggest, dict(uncredited))


if __name__ == "__main__":
    print("side rule degree raw support mass maxabs credit-failures-by-multiplicity")
    for n in range(2, 5):
        for k in range(n-1):
            check(n, k, False)
        check(n, n, True)
