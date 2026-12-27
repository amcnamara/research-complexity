"""Finite controls for head distance, independent of the opening review.

Compare explicit words with a graph retaining only the substring between heads.
Check the growing-row schedule separately. This does not implement a universal
machine compiler or verify the equivalence with proof translation.
"""
from itertools import product
from random import Random


def moves(q, i, j, left, right, length, table):
    state, a, b = table[q, left, right]
    return state, min(i+a, length+1), min(j+b, length+1)


def direct(word, table, cap):
    s = '<' + word + '>'
    q = i = j = 0
    seen = set()
    while abs(i-j) <= cap and (q, i, j) not in seen:
        if q >= 4:
            return q == 4
        seen.add((q, i, j))
        q, i, j = moves(q, i, j, s[i], s[j], len(word), table)
    return False


def graph(length, table, cap):
    pending = [(0, 0, 0, '<')]
    seen = set()
    while pending:
        item = pending.pop()
        if item in seen:
            continue
        seen.add(item)
        q, i, j, segment = item
        if q == 4:
            return True
        if q == 5:
            continue
        lo, hi = min(i, j), max(i, j)
        assert len(segment) == hi - lo + 1
        nxt, a, b = moves(q, i, j, segment[i-lo], segment[j-lo], length, table)
        if abs(a-b) > cap:
            continue
        extra = ['']
        if max(a, b) > hi:
            extra = ['>'] if hi == length else ['0', '1']
        for char in extra:
            rest = (segment + char)[min(a, b)-lo:]
            pending.append((nxt, a, b, rest))
    return False


def main():
    rng = Random(1389)
    cases = 0
    for _ in range(64):
        table = {(q, x, y): (rng.randrange(6), rng.randrange(2), rng.randrange(2))
                 for q, x, y in product(range(4), '<01>', '<01>')}
        for length in range(9):
            for cap in sorted({0, 1, (length+1).bit_length(), length+1}):
                expected = any(direct(''.join(w), table, cap)
                               for w in product('01', repeat=length))
                assert expected == graph(length, table, cap)
                cases += 1
    rows = 0
    for width in [1, 2, 5, 8, 16, 31]:
        end = 0
        for t in range(2000):
            previous = end
            end += width*(2*t+2)
            assert end == width*(t+1)*(t+2) and previous < end
            assert (width*(2*t+8))**2 <= (10*width)**2*(end+1)
            rows += 1
    print(f"{cases} bounded searches, {rows} history sizes")


if __name__ == '__main__':
    main()
