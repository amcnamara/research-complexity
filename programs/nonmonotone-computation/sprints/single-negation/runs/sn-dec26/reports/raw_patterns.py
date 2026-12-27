"""Finite controls for raw-patterns.md. Run under Python 3 without -O."""
from collections import Counter
from itertools import product


def signs(x):
    return tuple(1 << ((x >> bit) & 1) for bit in range(4))


def xor(a, b):
    # Bits of one mask say which of zero and one are present.
    return int(bool(a & b)) + 2 * int(bool((a & 1 and b & 2) or (a & 2 and b & 1)))


def signal(x, a, b):
    # f is AND of two bits. Index zero is least significant.
    return bool((a & b & 2) or (x & 1 and a & 1) or (x & 2 and b & 1))


def validation(x, y, left, right):
    a, b, c, d = (xor(u, v) for u, v in zip(left, right))
    return signal(x, a, b) or signal(y, c, d)


def pairs():
    # All active pairs, including conflicting signs. An absent position
    # disables the type, as does a missing marker. G(x) is the low bit.
    checked = 0
    for bits in product((1, 2, 3), repeat=8):
        for x, y in product(range(4), repeat=2):
            if not validation(x, y, bits[:4], bits[4:]):
                assert x != 3 and y != 3
            checked += 1
    # Inactive/one active cases with arbitrary missing positions.
    for bits in product(range(4), repeat=4):
        for marker, x in product(range(2), range(4)):
            active = marker and all(bits)
            guard = active and x & 1
            # H(x,z) = x0*x1 or z*x0. B=x0 and A=x0*x1.
            upper = guard or (active and x & 1)
            lower = guard and x == 3
            assert bool(lower or (upper and not guard)) == bool(active and x == 3)
            checked += 1
    return checked


def path():
    counts = Counter()
    for x, y, z in product(range(3), repeat=3):
        for r, s in product(range(16), repeat=2):
            # Only the two indicated types become active at each join.
            a, b = signs(r), signs(r ^ x ^ (2**2 * y))
            c, d = signs(s), signs(s ^ y ^ (2**2 * z))
            assert not validation(x, y, a, b)
            assert not validation(y, z, c, d)
            counts[x, a, z, d] += 1
    assert len(counts) == 48**2 and set(counts.values()) == {3}
    return sum(counts.values())


def cuts():
    count = 0
    for q in range(6):
        for w, i, answer in product(range(1 << q), range(1 << q), range(2)):
            # Every possible frozen suffix after the first mismatch.
            suffix = (1 << max(0, (w ^ i).bit_length() - 1)) - 1
            for tail in range(suffix + 1):
                frozen = (w & ~suffix) | tail
                for z in range(2) if i != w else [answer]:
                    even, odd = True, bool(z)
                    for j in range(q):
                        bit = bool(frozen & (1 << j))
                        if i & (1 << j):
                            even, odd = even and bit, odd and bit
                        else:
                            even, odd = even or bit, odd or bit
                    assert even == (w >= i)
                    assert odd == (2*w + answer >= 2*i + 1)
                    count += 1
    return count


if __name__ == "__main__":
    print("port cases", pairs(), "path samples", path(), "cut cases", cuts())
