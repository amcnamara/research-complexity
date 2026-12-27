"""Check the mixed-radix complement construction from layers.md.

Symmetry reduces all inputs for a distinguished port to its bit and total weight.
Enumerate each full layer capacity and also smaller, truncated widths.
"""
from itertools import product
from math import prod


def replay(n, widths):
    # Only the initial segment ending at first sufficient product is needed.
    bases, size = [], 1
    for width in widths:
        base = min(width + 1, (n + size) // size)
        if base > 1:
            bases.append(base)
            size *= base
        if size > n:
            break
    assert n < size <= 2 * n
    places = [prod(bases[i+1:]) for i in range(len(bases))]
    last = None
    changes = 0
    cases = 0
    for weight in range(n + 1):
        offset = 0
        total = 0
        outputs = []
        for base, place in zip(bases, places):
            threshold_base = total
            negated = [int(weight + offset < threshold_base + j * place)
                       for j in range(1, base)]
            assert (base - 1 - sum(negated)) == (weight // place) % base
            outputs.extend(negated)
            offset += place * sum(negated)
            total += place * (base - 1)
        assert total == size - 1 and weight + offset == total
        for bit in range(2):
            if 0 <= weight - bit < n:
                assert int(weight - bit + offset >= total) == 1 - bit
                cases += 1
        if last is not None:
            assert last > outputs
            changes += 1
        last = outputs
    assert changes == n
    return cases


if __name__ == "__main__":
    count = profiles = 0
    for d in range(1, 5):
        for widths in product(range(4), repeat=d):
            capacity = prod(1 + w for w in widths)
            if capacity == 1:
                continue
            profiles += 1
            for ports in range(1, capacity):
                count += replay(ports, widths)
    print(profiles, "profiles,", count, "distinguished-bit cases")
