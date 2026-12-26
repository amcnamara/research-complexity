"""Check the packing implication only. The graph hypotheses are external."""


def least_gain(indices, width, exact_only=False):
    # Least possible integer sequence, normalized to zero at the first entry.
    scores = {}
    for i in indices:
        scores[i] = max((s + int(i-j == width if exact_only else i-j >= width)
                         for j, s in scores.items()), default=0)
    return scores[indices[-1]]


def main():
    cases = tight = wings = 0
    for size in range(4, 13):
        h = size // 4
        for mask in range(1, 1 << size):
            good = [i for i in range(size) if mask >> i & 1]
            for f in range(1, size+1):
                gain = least_gain(good, f)
                lower = (len(good)-1) // f
                assert lower <= gain
                tight += int(gain == lower)
                cases += 1
                if good[0] < h and good[-1] >= size-h:
                    wings += 1
                    assert len(good) <= (1+gain)*f
                    old = (size-2*h)//(f+1) - (size-len(good))
                    assert lower >= old
                else:
                    assert size-len(good) >= h
                if len(good) == size:
                    assert gain == lower
    print("cases, sharp, both ends:", cases, tight, wings)
    holes = set(range(16, 46, 5))
    good = [i for i in range(64) if i not in holes]
    old = 32//5 - len(holes)
    new = (len(good)-1)//4
    assert old == 0 and new == 14 and least_gain(good, 4) >= new
    even = list(range(0, 12, 2))
    assert least_gain(even, 3, exact_only=True) == 0
    assert least_gain(even, 3) == 2
    print("six missing endpoints:", old, new)
    print("even indices, exact jump vs all longer jumps:", 0, 2)


if __name__ == "__main__":
    main()
