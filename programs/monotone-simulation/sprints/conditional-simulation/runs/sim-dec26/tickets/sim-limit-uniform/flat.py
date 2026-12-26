"""Exact small flat groups with all signs. No numerical optimization."""
from itertools import product
from functools import lru_cache


def partitions(a, n):
    if n == 1:
        yield (a,)
    else:
        for i in range(a + 1):
            for b in partitions(a-i, n-1):
                yield (i,) + b


@lru_cache(maxsize=16384)
def triple(y, start):
    end = start + sum(y)
    s = 0
    for bits in product((0, 1), repeat=len(y)):
        mid = start + sum(v*t for v, t in zip(y, bits))
        s += abs(start) + abs(mid) + abs(end)
    return s


def cost(counts, k):
    # Sum all three unnormalized prefix discrepancies over groups and signs.
    # Divide by L * G * 2**k to recover the mean group cost.
    a, length = sum(counts), len(counts)
    y = [a - length * c for c in counts]
    value = start = 0
    for i in range(0, length, k):
        piece = tuple(y[i:i+k])
        value += triple(piece, start)
        start += sum(piece)
    assert start == 0
    return value


def main():
    allocations = marked = full = near = mixed = 0
    for k, g, limit in [(2, 1, 12), (2, 2, 12), (2, 3, 13), (2, 4, 11),
                        (2, 5, 10), (4, 1, 16), (4, 2, 11)]:
        length = k*g
        norm = length*g*2**k
        best = []
        for a in range(limit+1):
            r = a % length
            tau_g = min(r, length-r)
            flag = int(a % g != 0)
            # Compare squares against flag + tau, comparable to
            # (flag + sqrt(tau))**2, with integral arithmetic.
            ref = flag*g + tau_g
            floor = tuple(((i+1)*a)//length - (i*a)//length for i in range(length))
            upper = cost(floor, k)
            assert g*upper**2 <= 64*ref*norm**2
            low = upper
            for counts in partitions(a, length):
                v = cost(counts, k)
                assert 48**2*g*v**2 >= ref*norm**2
                low = min(low, v)
                allocations += 1
            assert (low == 0) == (a % length == 0)
            best.append(low)
            marked += 1
        for m in range(1, limit+1):
            for clips in (1, 2, length, 11*length):
                # h=1/clips. Test all possible marked totals.
                v = min(norm*(m-a)+clips*best[a] for a in range(m+1))
                assert (v == 0) == (m % length == 0)
                if m == length-1:
                    assert min(m, clips)*norm <= 48*v
                    assert v <= 12*min(m, clips)*norm
                    near += 1
                if m == length:
                    full += 1
                mixed += 1
    print("allocations, marked totals, mixtures, one missing, full:", allocations,
          marked, mixed, near, full)


if __name__ == "__main__":
    main()
