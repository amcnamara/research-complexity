"""Translation groups. Exhaustive endpoint and graph checks, no LP oracle."""
from itertools import product

from squares import BITS

START = (0, 0, ())


def step(state, s, t, advice):
    parity, corrected, stored = state
    return (parity ^ t,
            corrected ^ t ^ (0 if advice is None else advice*s),
            stored+(s,) if advice is None else stored)


def graph(m, h):
    states = {START}
    size = 0
    for i in range(m):
        letters = list(product(BITS, BITS, BITS if i < h else (None,)))
        size += len(states)*len(letters)
        states = {step(q, *a) for q, a in product(states, letters)}
    assert size <= 32*h + 16*(2**(m-h)-1)
    return size


def parity(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True)) % 2


def check(m, h):
    words = list(product(BITS, repeat=m))
    signs = {b: [1-2*parity(b, s) for s in words] for b in words}
    for prefix in product(BITS, repeat=h):
        rows = [b for b in words if b[:h] == prefix]
        assert len(rows) == 2**(m-h)
        for b, c in product(rows, repeat=2):
            assert sum(x*y for x, y in zip(signs[b], signs[c], strict=True)) == (
                2**m if b == c else 0)
    count = 0
    for b, v, s, t in product(words, repeat=4):
        q = START
        left = right = 0
        for i in range(m):
            advice = b[i] if i < h else None
            q = step(q, s[i], t[i], advice)
            left ^= t[i] ^ b[i]*v[i]
            right ^= t[i] ^ b[i]*s[i]
            pt, pc, stored = q
            assert left == (pt ^ parity(b[:i+1], v[:i+1]))
            assert right == (pc ^ parity(b[h:i+1], stored))
        count += 1
    return count


if __name__ == "__main__":
    print("four-layer arc counts", [graph(4, h) for h in range(5)])
    print("endpoint transfers", sum(check(m, h) for m in range(1, 5)
                                    for h in range(m+1)))
