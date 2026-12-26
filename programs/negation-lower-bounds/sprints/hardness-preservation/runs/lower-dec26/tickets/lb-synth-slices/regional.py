"""Scope control for extrapolating a literal restriction lemma to regional sums."""
from itertools import product


def parity_vector(x, regions):
    return tuple((x & region).bit_count() % 2 for region in regions)


def test(n, regions):
    assert sum(regions) == (1 << n)-1
    assert sum(r.bit_count() for r in regions) == n
    assert all(not (r & s) for i, r in enumerate(regions) for s in regions[i+1:])
    # Use every nonempty live set and every exterior word.
    tests = 0
    for assignment in product([0, 1, 2], repeat=n):
        live = sum(1 << i for i, v in enumerate(assignment) if v == 2)
        if not live:
            continue
        fixed = sum(1 << i for i, v in enumerate(assignment) if v == 1)
        size = live.bit_count()
        touched = sum(bool(r & live) for r in regions)
        coeff = {}
        y = live
        while True:
            x = fixed | y
            key = parity_vector(x, regions)
            assert sum(key) % 2 == x.bit_count() % 2
            coeff[key] = coeff.get(key, 0) + (-1)**(size-y.bit_count())
            if y == 0:
                break
            y = (y-1) & live
        assert len(coeff) == 1 << touched
        assert all(abs(v) == (1 << (size-touched)) for v in coeff.values())
        tests += len(coeff)
    return tests


if __name__ == "__main__":
    print("full degree accepting terms", test(8, [0b00000111, 0b00111000, 0b11000000]))
