"""Check the integer budget, clipped cuts and final sorting interface."""

from itertools import product


def ceil_div(n, d):
    return (n + d - 1) // d


def cap(r, b, u):
    # ceil(log2(r+b*u)) including b*u=0 and r=1.
    return (r + b * u - 1).bit_length()


def arithmetic():
    cases = powers = divisible = 0
    for m in range(1, 65):
        for width in range(1, m + 2):
            u = ceil_div(m, width) - 1
            for j in range(1, 6):
                b = 2 * ((1 << j) - 1)
                assert b * u + 1 <= ceil_div(b * m, width)
                for q in range(9):
                    r = 1 << q
                    total = cap(r, b, u)
                    need = r + b * u
                    assert need <= 1 << total
                    assert total == 0 or 1 << (total - 1) < need
                    assert total <= (r + ceil_div(b * m, width) - 2).bit_length()
                    assert 0 <= b * u <= b * m
                    cases += 1
                    powers += int(need == 1 << total)
                    divisible += int(m % width == 0)
    print(f"{cases} integer budgets, {powers} powers of two, {divisible} divisible")


def clipped():
    cases = 0
    for m in range(1, 65):
        for width in range(1, m + 2):
            u = ceil_div(m, width) - 1
            for t in range(m + 1):
                rank = max(t - 1, 0) // width
                assert 0 <= rank <= u
                for bit in (False, True):
                    if (t == 0 and bit) or (t == m and not bit):
                        continue
                    for i in range(u + 1):
                        a = i * width + 1
                        odd = t >= a and (t >= a + width or bit)
                        assert odd == (2 * rank + bit >= 2 * i + 1)
                        assert (i == 0 or t >= (i * width + 1)) == (rank >= i)
                        cases += 1
    print(f"{cases} clipped seed tests")


def sort_bits(data):
    # Bitonic sorting with zeros padded to the next power of two.
    n = 1 << (max(len(data), 1) - 1).bit_length()
    work = data + [False] * (n - len(data))
    saved = []
    length = 2
    while length <= n:
        gap = length // 2
        while gap:
            for i in range(n):
                j = i ^ gap
                if j <= i:
                    continue
                high, low = (j, i) if i & length else (i, j)
                a, b = work[high], work[low]
                saved.append((high, low, a, b))
                work[high], work[low] = a or b, a and b
            gap //= 2
        length *= 2
    return work, saved


def recover(data, d, w, h):
    ordered, saved = sort_bits(data)
    assert ordered == sorted(ordered, reverse=True)
    # Use only the specified entries of SYNTH's D_0. Padding is known zero.
    neg = [w + h + j >= (1 << d) for j in range(1, len(data) + 1)]
    neg += [True] * (len(ordered) - len(data))
    assert all(a != b for a, b in zip(ordered, neg, strict=True))
    for high, low, a, b in reversed(saved):
        nh, nl = neg[high], neg[low]
        neg[high] = nh or (b and nl)
        neg[low] = nh or (a and nl)
    assert all(x != neg[i] for i, x in enumerate(data))
    return neg


def terminal():
    count = bits = 0
    for b, u in ((2, 0), (2, 1), (2, 2), (2, 7), (6, 1), (6, 2), (6, 3)):
        for ranks in product(range(u + 1), repeat=b):
            data = [x >= a for x in ranks for a in range(1, u + 1)]
            for q in range(4):
                r = 1 << q
                d = cap(r, b, u)
                for h in range(r):
                    ell = sum(ranks) + h
                    w = (1 << d) - 1 - ell
                    assert 0 <= w < (1 << d)
                    neg = recover(data, d, w, h)
                    count += 1
                    for i, x in enumerate(ranks):
                        # Test both answer choices at each leaf independently.
                        for f in (False, True):
                            output = any(
                                (2 * x + f >= 2 * a + 1) and
                                (a == u or neg[i * u + a])
                                for a in range(u + 1)
                            )
                            assert output == f
                            bits += 1
    print(f"{count} terminal interfaces, {bits} recovered leaf tests")


if __name__ == "__main__":
    arithmetic()
    clipped()
    terminal()
