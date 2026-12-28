"""Exact finite checks. None of these inputs supplies a decision oracle."""

from collections import Counter
from itertools import combinations, product
from fractions import Fraction
from math import ceil

N = 8
MASK = 255


def mul(a, b):
    # GF(16) with t^4+t+1
    z = 0
    while b:
        if b & 1:
            z ^= a
        a = (a << 1) ^ (19 if a & 8 else 0)
        b >>= 1
    return z


def draw(a, c):
    return sum(((v & c).bit_count() % 2) << i for i, v in enumerate((1, a, mul(a, a))))


def tribes(x, y, z, w):
    # Probability numerator, OR of two ANDs of three draws.
    a, b, c, d = x**3, y**3, z**3, w**3
    return (d-a)**2 + (d-b)**2 - 2*(d-a-b+c)**2


def shifts():
    w = 16**2
    counts = Counter(draw(a, c) for a, c in product(range(16), repeat=2))
    bias = max(abs(sum((-1)**((u & i).bit_count())*counts[i] for i in range(N)))
               for u in range(1, N))
    assert bias <= w*2//16
    freq = [[sum(counts[i ^ j] for i in range(N) if x >> i & 1)
             for j in range(N)] for x in range(256)]
    uniform = [x.bit_count() * (w//N) for x in range(256)]
    cases = 0
    for x, y in product(range(256), repeat=2):
        z = x & y
        types = [z, x ^ z, y ^ z, MASK ^ (x | y)]
        twice = sum(abs(t - uniform[a]) for a in types for t in freq[a])
        assert twice <= 2*N*bias
        target = N*tribes(uniform[x], uniform[y], uniform[z], w)
        # Condition on the base row before multiplying. Replacing by
        # unconditional marginals inside the powers would omit the TV test.
        actual = sum(tribes(a, b, c, w) for a, b, c in zip(freq[x], freq[y], freq[z]))
        assert abs(target - actual) <= 3 * twice * w**5
        cases += 1
    # The dual is obtained from the complemented pair, already in the list.
    print("paired strings, shift bias numerator/256", cases, bias)


def code(x, offsets, threshold):
    return sum(1 << i for i in range(N)
               if sum((x >> (i ^ t)) & 1 for t in offsets) >= threshold)


def repeated(c):
    return [v * 0x0101010101010101 for v in c]


def score(c, report):
    return max((x ^ y).bit_count() for x, y in zip(c, report))


def majority(report):
    return [sum(1 << j for j in range(N)
                if sum((v >> (N*i+j)) & 1 for i in range(8)) > 4)
            for v in report]


def decoder():
    # Same small family as CLOCK moving/decode.py. Here all 64 bits
    # are supplied per map. The contaminated row and edits vary by map.
    family = [(u, h) for k in (1, 2, 4) for u in combinations(range(N), k)
              for h in range(1, k+1)]
    codes = [[code(x, *f) for f in family] for x in range(256)]
    images = [repeated(c) for c in codes]
    dist, a, b = min((score(images[x], images[y]), x, y)
                     for x, y in combinations(range(256), 2))
    assert dist == 32
    edits = [repeated([1 << j])[0] ^ sum(1 << (i*N+(j+1) % N) for i in range(7))
             for j in range(N)]
    for x, original in enumerate(images):
        rx = [v ^ edits[(j+x) % N] for j, v in enumerate(original)]
        scores = [score(c, rx) for c in images]
        assert scores[x] == min(scores) == 15 and scores.count(15) == 1

    # Force up to three majority flips toward a second candidate.
    rx = []
    for v, u in zip(codes[a], codes[b]):
        move = [j for j in range(N) if (v ^ u) >> j & 1][:3]
        rx.append(repeated([v])[0] ^ sum(1 << (j+N*i) for j in move for i in range(5)))
    assert score(images[a], rx) == 15 < score(images[b], rx)
    reduced = majority(rx)
    assert score(codes[a], reduced) == 3 and score(codes[b], reduced) == 1
    print("messages, maps, least max distance, full scores, majority scores",
          len(codes), len(family), dist, score(images[a], rx), score(images[b], rx),
          score(codes[a], reduced), score(codes[b], reduced))

    # One spoiled set of labels at a time, counted across leaf occurrences.
    tested = 0
    for bad in range(256):
        for offsets, h in family:
            dirty = sum(any(bad >> (j ^ t) & 1 for t in offsets) for j in range(N))
            assert dirty <= len(offsets) * bad.bit_count()
            tested += 1
    print("leaf incidence cases", tested)


def boundaries():
    # Exhaust discrete fractions at both edges and throughout the middle.
    # The symbolic scale q^7 expresses labels exactly, independently of N.
    q = 4
    R = q**6
    near = total = 0
    for r in range(3*q*R+1):
        col = r//(3*q)
        assert 0 <= r - col*3*q < 3*q
        count = 0
        for i in range(max(1, col-1), min(R, col+1)+1):
            if abs(r-3*q*i) <= 3:
                count += 1
            else:
                assert (r-3 >= 3*q*i) == (r >= 3*q*i) == (r+3 >= 3*q*i)
            total += 1
        assert count <= 1
        near += count
    print("grid comparisons, near", total, near)
    # Check charges for a fixed collection of eta and dyadic boundaries.
    sizes = 0
    for h in (1, 2, 7, 128):
        for n in (127, 128, 129, 1024, 65536, 131072):
            tau = Fraction(1, 128*h)
            b = ceil(n*tau)
            assert b == (n+128*h-1)//(128*h)
            cap = (n+1).bit_length()
            assert 2**(cap-1) < n+2 <= 2**cap
            assert 70*tau < Fraction(1, h) and 25*tau < Fraction(1, h)
            assert 24*b + int((1+tau)*(n+1)) <= (1+25*tau)*n + 26
            assert 20*b <= n and 36*b < n
            assert 4*(1 << n) + (1 << (20*b)) - 1 <= 8*(1 << n)
            sizes += 1
    print("leading exponent and seed cases", sizes)


if __name__ == "__main__":
    shifts()
    decoder()
    boundaries()
