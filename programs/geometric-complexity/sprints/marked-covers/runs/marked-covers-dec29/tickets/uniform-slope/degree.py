"""Largest simultaneous symmetric degree for the derived-subgroup test."""
import argparse
from math import lcm


def exponents():
    """Pairs (d, exponent of A_d) for d >= 5."""
    d, common = 5, 60
    while True:
        power = 1 << (d.bit_length() - 1)
        yield d, common // 2 if d < power + 2 else common
        d += 1
        common = lcm(common, d)


def cutoff(budget):
    """Return degree and one slope denominator. Require all five-sheet actions."""
    if budget < 30:
        raise ValueError("the five-sheet test needs at least 30")
    last = None
    for d, q in exponents():
        if q > budget:
            return last
        last = d, q


def partitions(n, high):
    if not n:
        yield ()
    for part in range(min(n, high), 0, -1):
        for tail in partitions(n - part, part):
            yield (part, *tail)


def verify():
    count = 0
    for d, q in exponents():
        if d > 40:
            break
        observed = 1
        for parts in partitions(d, d):
            if (d - len(parts)) % 2 == 0:
                count += 1
                observed = lcm(observed, lcm(*parts))
        assert observed == q
        assert cutoff(q)[0] >= d
        if q > 30:
            assert cutoff(q - 1)[0] < d
    print("even cycle types through 40 checked:", count)
    for limit in [30, 60, 420, 1000, 10**6, 10**12, 10**30]:
        d, q = cutoff(limit)
        print(f"budget={limit} d={d} q={q}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("budget", type=int, nargs="?")
    args = parser.parse_args()
    if args.budget is None:
        if not __debug__:
            raise RuntimeError("Assertions must be enabled")
        verify()
    else:
        print(*cutoff(args.budget))
