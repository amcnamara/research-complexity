"""Finite projection and tape-order checks for prescribed errors."""
from itertools import combinations


def mask_test():
    # Tiny legal projection sets, with the planted values always included.
    # The free tail does not enter either negative check.
    words = range(16)
    examples = alternatives = 0
    for seed in range(1, 16):
        values = {0, seed}
        for extra in combinations(sorted(set(words) - values), 2):
            allowed = values.union(extra)
            forbidden = {x ^ y for x in allowed for y in values}
            assert len(forbidden) <= len(allowed) * len(values)
            for e in set(words) - forbidden:
                examples += 1
                for y in values:
                    for mode in (0, 1):
                        for trail in range(16):
                            word = ((e ^ (y if mode else 0)) << 4) | trail
                            assert (word >> 4) not in allowed
                            assert word >> 4 in (e, e ^ y)
                            alternatives += 1
    return examples, alternatives


def one_batch(q, offsets, data):
    # Each slot contains the predicted row for one x. Exchange the halves of
    # dyadic blocks to add the indicated binary translation.
    slots = []
    for x in range(q):
        translated = data[x*q:(x+1)*q]
        block = q
        while block > 1:
            half = block // 2
            if offsets[x] & half:
                for i in range(0, q, block):
                    translated[i:i+block] = translated[i+half:i+block]+translated[i:i+half]
            block //= 2
        slots.append(translated)
    stream = [slots[x][w] for w in range(q) for x in range(q)]
    assert stream == [data[x*q+(w ^ offsets[x])] for w in range(q) for x in range(q)]
    # The physical slot mark at row w also names a precompiled mask bit.
    pattern = [(i*7+3) % 11 < 5 for i in range(q*q)]
    marks = [pattern[x::q] for x in range(q)]
    assert [marks[x][w] for w in range(q) for x in range(q)] == pattern
    return stream


def batches():
    positions = 0
    for j in range(1, 7):
        q = 1 << j
        data = list(range(q*q))
        for a in range(q):
            column = one_batch(q, [a ^ ((9*x) % q) for x in range(q)], data)
            assert sorted(column) == data
            positions += len(column)
    return positions


def margins():
    count = 0
    for exponent in range(30, 301):
        for s in (2**exponent-1, 2**exponent, 2**exponent+1):
            d = s*(s-1).bit_length()
            t = 1 << (2*((d.bit_length()-1)//2-8))
            assert (t << 16) <= d < (t << 18)
            for z in (d, 2*d, 3*d):
                width = ((z+t+1+t-1)//t)*t
                tail = ((2*z+t-1)//t)*t
                assert z+t < width and tail >= 2*z
                assert width+tail <= 4*z and (width+tail)//t <= 12*(1 << 18)
                count += 1
    return count


if __name__ == "__main__":
    print("absent masks, extensions", mask_test())
    print("batch positions", batches())
    print("rounding tests", margins())
