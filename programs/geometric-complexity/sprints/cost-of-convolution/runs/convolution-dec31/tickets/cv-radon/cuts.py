"""Check labeled incidences of the two supplied cuts in doubled units."""

from itertools import product


def labels(d, upper, lower):
    for word in product((-2, 2), repeat=d):
        if abs(sum(word)) < 2*d:
            yield word
    for sign, move in ((1, upper), (-1, lower)):
        for i in range(d):
            yield tuple(move if k == i else 2*sign for k in range(d))


def cert(x, upper, lower):
    d = len(x)
    rows = [(2 - s*x[k], (s, k)) for k in range(d) for s in (-1, 1)]
    rows += [(2*(d-1)+upper-sum(x), (1, d)), (2*(d-1)-lower+sum(x), (-1, d))]
    assert all(t >= 0 for t, _ in rows)
    active = [label for t, label in rows if t == 0]
    assert len(active) == d
    return active


def check():
    count = forms = 0
    for d in range(2, 10):
        base = list(labels(d, 0, 0))
        assert len(base) == 2**d - 2 + 2*d
        assert len(set(base)) == len(base)
        for upper, lower in ((1, 0), (1, 1)):
            shifted = list(labels(d, upper, lower))
            assert len(set(shifted)) == len(base)
            paired = dict(zip(base, shifted, strict=True))
            for x, y in paired.items():
                active = cert(x, 0, 0)
                assert active == cert(y, upper, lower)
                count += 1
                if lower == upper:
                    z = paired[tuple(-a for a in x)]
                    assert all(c-e == 2*b for b, c, e in zip(x, y, z, strict=True))
                if x == y:
                    continue
                # Use only supplied nonnegative combinations of the known
                # active rows, including zero multipliers and tied normals.
                for weights in product((0, 1, 2), repeat=d):
                    v = [0]*d
                    shift = 0
                    for w, (s, k) in zip(weights, active, strict=True):
                        if k == d:
                            v = [a + s*w for a in v]
                            shift += w * (upper if s == 1 else -lower)
                        else:
                            v[k] += s*w
                    assert sum(a*(c-b) for a, b, c in zip(v, x, y, strict=True)) == shift
                    forms += 1
    return count, forms


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    print("labeled pairs and active-row combinations", check())
