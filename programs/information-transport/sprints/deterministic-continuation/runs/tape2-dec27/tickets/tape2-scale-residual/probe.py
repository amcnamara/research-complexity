"""Finite checks of the masks, the row mass, and the saturation path."""
from itertools import product
from math import isqrt


def truth_test():
    # Six payload coordinates, Z and y, one pair of two-bit bundles
    # and both D and r bits.  G at y=0 is a marker on Z=0 and a
    # constant payload on Z=1.  This tests word order, not minimality.
    a = h = 6
    k, m = 1, 1 << a
    s = (h-2)//2
    width = 1 << (4*k+4+a)
    first = 3*width-m
    second = 3*width
    terms = 0
    trials = 0
    for payload, selected in product((0, 1), (3, 12)):
        seen = set()
        words = bytearray(4*width)
        for index in range(second):
            z, y = divmod(index//width, 2)
            x = (index >> (a+4)) & 15
            words[index] = not y and (not z or payload) and (x & selected) == selected
        prefix = bytes(words[:first])
        reference = bytes(words[first:second])
        assert reference == bytes([payload])*m
        for f in product(range(a-s), repeat=s):
            mask = [int(all((p >> i | p >> (s+f[i])) & 1 for i in range(s)))
                    for p in range(m)]
            for i in range(s):
                for j in range(a-s):
                    key = ((1 << s)-1) ^ (1 << i) ^ (1 << (s+j))
                    assert mask[key] == (f[i] == j)
                    terms += 1
            for index in range(4*width):
                z, y = divmod(index//width, 2)
                x = (index >> (a+4)) & 15
                p = index % m
                base = bool(z if y else (not z or payload))
                words[index] = base and (not y or mask[p]) and (x & selected) == selected
            assert words[:first] == prefix and words[first:second] == reference
            seen.add(bytes(words[second:]))
            trials += 1
        assert len(seen) == (a-s)**s
    return trials, terms


def density():
    # q=4.  The table at a zero slope can use any intercept.  Slope
    # one is also enough to force rows to be constant if all x agree.
    q = 4
    seeds = 0
    for seed in range(1 << (q*q)):
        def read(x, v):
            return (seed >> (q*x+v)) & 1
        insensitive = all(read(x, t ^ (x if slope else 0)) == read(0, t)
                          for t, slope, x in product(range(q), (0, 1), range(q)))
        seeds += insensitive
    assert seeds == 2
    for m in range(1, 13):
        n = 1 << (m-1).bit_length()
        for h in range(n.bit_length()):
            size = 1 << h
            ok = 0
            for u in range(1 << m):
                padded = u << (n-m)
                if all((padded >> start) & ((1 << size)-1) in (0, (1 << size)-1)
                       for start in range(0, n, size)):
                    ok += 1
            assert ok == 1 << (m//size)
    return seeds


def point_path():
    # Compare cylinder endpoints with expanded point endpoints, while
    # explicitly detecting loss of the ignored coordinates mid-path.
    equal = uneven = 0
    for target in range(1 << 8):
        point = [0]*8
        cylinder = [0]*8
        for w in range(8):
            if target >> w & 1:
                for low in range(4):
                    point[w] |= 1 << low
                    uneven += point[w] not in (0, 15)
                cylinder[w] = 15
                assert point == cylinder
                equal += 1
    return equal, uneven


def margins():
    # epsilon=1/4.  No floating point powers or rounded exponents.
    records = []
    for n, den in product((1152, 4608, 18432, 73728), (9, 16)):
        S = 1 << (n//den)  # both denominators divide every n
        L = S.bit_length()-1
        m = 3*S*L//4
        a = (m-1).bit_length()
        h = ((S*L//32).bit_length()-1)//2
        assert 1 << h == 1 << (isqrt(S*L//32).bit_length()-1)
        assert a >= h and h >= 4
        s = (h-2)//2
        for k in (1, L//16):
            d = n-a-4*k-5
            c = S-2*k-1
            assert d-2+a-h > L + (4*L).bit_length()
            assert c-h+2*s+3+2*k <= S
            # The raw second ending has much more than the catalogue log.
            assert (1 << (4*k+4+a)) >= 4*S*L
        records.append((L, s*((a-s).bit_length()-1)))
    return records


if __name__ == "__main__":
    print("words, tests of map entries", truth_test())
    print("insensitive seeds among 65536", density())
    print("coincident endpoints, intervening unequal blocks", point_path())
    print("log S, lower bound for log count", margins())
