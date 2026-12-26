"""Independent finite check of the one-pin inequality using entire truth tables."""
from functools import cache
from itertools import combinations, combinations_with_replacement, product

M = 4
ROWS = 1 << M
ALL = (1 << ROWS) - 1
RAW = tuple(sum(1 << x for x in range(ROWS) if x & (1 << i)) for i in range(M))
PINS = tuple(product((-1, 0, 1), repeat=M))  # -1 means free


@cache
def differences(f):
    # Bits indicate starting assignments where toggling variable i changes f.
    return tuple(sum(1 << x for x in range(ROWS)
                     if ((f >> x) ^ (f >> (x ^ (1 << i)))) & 1)
                 for i in range(M))


@cache
def count_with_pins(outputs):
    diff = [0] * M
    for f in outputs:
        for i, d in enumerate(differences(f)):
            diff[i] |= d
    by_pins = [M] * (M + 1)
    for pins in PINS:
        domain = ALL
        for i, b in enumerate(pins):
            if b != -1:
                domain &= RAW[i] if b else ALL ^ RAW[i]
        free = [i for i, b in enumerate(pins) if b == -1]
        hidden = 0
        for i in free:
            sensitive = diff[i] & domain
            if not sensitive or any((sensitive & RAW[j]) in (0, sensitive)
                                    for j in free if j != i):
                hidden += 1
        c = M - len(free)
        by_pins[c] = min(by_pins[c], hidden)
    return tuple(by_pins)


def networks(bits, needed, limit):
    # Each emitted signal must be used by another gate or supplied directly.
    yield bits, needed
    if len(bits) == M + limit:
        return
    for i, j in combinations_with_replacement(range(len(bits)), 2):
        next_needed = (needed - {i, j}) | {len(bits)}
        for value in (bits[i] & bits[j], bits[i] | bits[j]):
            yield from networks(bits + (value,), next_needed, limit)


def main():
    cases = sharing = positive = 0
    for bits, needed in networks(RAW, set(), 3):
        g = len(bits) - M
        for arity in range(1, M):
            for ports in combinations(range(len(bits)), arity):
                if not needed.issubset(ports):
                    continue
                l = sum(i >= M for i in ports)
                sharing += any(i >= M and i not in needed for i in ports)
                by_pins = count_with_pins(tuple(sorted({bits[i] for i in ports})))
                for c, count in enumerate(by_pins):
                    rhs = 3 * (M - arity) + l - 2 * g - 3 * c
                    assert 3 * count >= rhs
                    positive += rhs > 0
                cases += 1
    assert sharing > 0 and positive > 0
    print("DAG and port choices, internal taps, positive lower bounds", cases, sharing, positive)
    print("distinct output families and pin assignments",
          count_with_pins.cache_info().currsize, len(PINS))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    main()
