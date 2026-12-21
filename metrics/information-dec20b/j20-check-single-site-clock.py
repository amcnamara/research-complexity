"""Integer complex score reconstruction with one-hot illegal coherences."""
from collections import defaultdict
from itertools import product


def terms(q, source, target, shift, flip):
    # layout: two clock bits, selector, q interleaved pointer/data pairs
    for p, b, z in product(range(q), range(2), range(1 << q)):
        def pack(i, s, r):
            return (1 << i) + (s << 2) + (1 << (3+2*r)) + sum(
                ((z >> t) & 1) << (4+2*t) for t in range(q))
        x = pack(source, b, p)
        y = pack(target, b ^ flip, (p+shift) % q)
        sign = (-1)**(((z >> p) & 1) + b*flip + target)
        yield (y, x), sign


def submasks(mask):
    i = mask
    while i:
        yield i
        i = (i-1) & mask
    yield 0


def check(ideal):
    # Cancel basis probabilities and work in Gaussian integers before 2^-k.
    groups = defaultdict(list)
    for (y, x), s in ideal.items():
        groups[x ^ y, x & y].append((y, s))
    rebuilt = defaultdict(complex)
    xonly = defaultdict(complex)
    for (mask, fixed), group in groups.items():
        k = mask.bit_count()
        assert len(group) <= 2**k
        for Y in submasks(mask):
            coeff = sum(s*1j**Y.bit_count()*(-1)**(y & Y).bit_count()
                        for y, s in group)
            assert abs(coeff) <= len(group)
            for val in submasks(mask):
                u = fixed | val
                pair = u ^ mask, u
                entry = 1j**Y.bit_count()*(-1)**(val & Y).bit_count()
                rebuilt[pair] += coeff*entry / (1 << k)
                if not Y:
                    xonly[pair] += coeff
    assert {k: v for k, v in rebuilt.items() if v} == ideal
    return sum(v != 0 and k not in ideal for k, v in xonly.items())


if __name__ == "__main__":
    count = spurious = 0
    for q in range(1, 8):
        for a, b, step, flip in product(range(2), range(2), range(q), range(2)):
            spurious += check(dict(terms(q, a, b, step, flip)))
            count += 1
    assert spurious > 0
    print("exact operators, extra entries without Y", count, spurious)
