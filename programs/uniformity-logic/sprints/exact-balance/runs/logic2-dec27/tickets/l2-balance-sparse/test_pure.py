"""Check small bands exhaustively and use real frames at nontrivial cutoffs."""
from itertools import product
from random import Random
from pure import Pure, light_in, lights, bands, scales


def digits():
    count = 0
    for p, r, q in product((1, 2, 3, 4), range(1, 5), range(6)):
        b, size = 1 << p, 1 << (p*r)
        if size > 1024:
            continue
        good = [x for x in range(size) if sum(x//b**j % b for j in range(r)) <= q]
        assert list(lights(p, r, q)) == good
        for radius in [0, 1, 3, 5]:
            end, unit = 7*size+2, 3
            blocks = list(bands(end, unit, p, r, q, radius))
            assert blocks == sorted(blocks)
            actual = {i for lo, hi in blocks for i in range(lo, hi+1)}
            for i in range(end):
                l, h = max(0, i//unit-radius), i//unit+radius
                expected = any(z % size in good for z in range(l, h+1))
                assert expected == (i in actual) == light_in(l, h, p, r, q)
                count += 1
    print("band, digit, direct checks", count)


def variation():
    # Occupy all gaps but one, including endpoints, at very different scales.
    rng = Random(32)
    count = 0
    for p, q in product((4, 6, 8, 24), (1, 2, 3, 15, 100)):
        n = 31*(4*p)**(2*q+1)
        cuts = list(scales(n, p, q))
        assert len(cuts) == 2*q+1
        for miss in range(2*q+1):
            ends = [4*p*r for j, r in enumerate(cuts) if j != miss]
            marks = [(ends[2*j], ends[2*j+1]-1) for j in range(q)]
            assert all(a % 2 == 0 and (b-a) % 2 == 1 and a+19 < b <= n
                       for a, b in marks)
            if marks:
                rng.shuffle(marks)
            free = [r for r in cuts if all(b <= r or b > 4*p*r
                                            for pair in marks for b in pair)]
            assert free == [cuts[miss]]
            count += 1
    print("staggered profiles with one gap", count)


def packed(e, m, payload, data, a):
    # Bit lengths and numerals of the two frames with arbitrary contents.
    first = ((1 << (e+1))-1) << (e+1) | payload
    body = (first << (2*m+1)) | (((1 << m)-1) << (m+1)) | data
    return (body+1) << a


def frames():
    p, d, length = 4, 2, 29
    n = 7*(4*p)**3
    top = 1 << (p*n-2)
    test = Pure(top, d, length, 1)
    assert test.n == n
    rng = Random(491)
    hits = misses = 0
    forms = [(9, 0), (9, 10000), (10000, 2), (0, 0), (100, 10000)]
    for off, (e, m) in product((0, 1, 8, 17, 50, 4444), forms):
        a = n-off-2*e-2*m-3
        if a < 0:
            continue
        y = packed(e, m, rng.getrandbits(e), rng.getrandbits(m), a)
        assert y.bit_length() == n-off
        mass = (1+length*((y+1)**d+2*y+1))**2
        for b in (-2, -1, 0, 1, 63180, 63181):
            if 0 <= mass+b < 2*top:
                assert test.contains(mass+b)
                hits += 1
    for _ in range(40):
        m = rng.getrandbits(p*n-1)
        misses += not test.contains(m)
    assert hits and misses
    print("large actual frames with signed errors", hits, "sample rejections", misses)


if __name__ == "__main__":
    digits()
    variation()
    frames()
