"""Finite checks of rank capacity and pointwise tolerance in boundary.md."""
from itertools import product


def check_capacity():
    cases = 0
    for q in range(4):
        k = 1 << q
        for mask in range(1, 1 << k):
            values = [i for i in range(k) if (mask >> i) & 1]
            for p in range(max(1, q), q+3):
                n = 1 << p
                share = values[0] == 0
                length = n-len(values)-int(not share)
                if length < n//2:
                    continue
                start = n-len(values)
                assert set(range(length+1)) | set(range(start, n)) == set(range(n))

                def cut(d, high, j, a, r, f):
                    if d <= 2*length or (not share and d == 2*length+1):
                        return high or 2*j+a >= d
                    if share and d == 2*length+1:
                        return 2*r+f >= 1 and (high or (j == length and a))
                    return high and 2*r+f >= 2*values[d//2-start]+d%2

                for high in (0, 1):
                    for j, r, f, a in product(range(length+1),
                                               values if high else range(k),
                                               range(2), range(2)):
                        if not high and f != a:
                            continue
                        target = start+values.index(r) if high else j
                        for d in range(2*n):
                            assert cut(d, high, j, a, r, f) == (2*target+f >= d)
                            cases += 1
    print("Occupied comparison checks", cases)


def check_errors():
    words = 0
    for length in range(1, 65):
        for r in range(length.bit_length()+1):
            kept = min(length, (1 << r)-1)
            misses = [0]*(2*length+2)
            for start, coin in product(range(length), range(2)):
                word = [0]
                for i in range(length):
                    word.extend((1, 0) if (i-start) % length < kept else (coin, coin))
                word.append(1)
                assert sum(x > y for x, y in zip(word, word[1:])) == kept
                for i, val in enumerate(word):
                    misses[i] += val != i%2
                words += 1
            assert misses == [0] + [length-kept]*(2*length) + [0]
    print("Pointwise decoder words", words)


if __name__ == "__main__":
    check_capacity()
    check_errors()
