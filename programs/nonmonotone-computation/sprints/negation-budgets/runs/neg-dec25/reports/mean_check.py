"""Finite controls for the one-output expected NOT calculation."""
from fractions import Fraction


def sample_cells():
    cases = 0
    for r in range(1, 13):
        for k in range(1, 13):
            for t in range(k * (r - 1) + 1):
                w = t // r + 1
                low = (k - w) // 2
                for y in range(k + 1):
                    # Keep exactly the vote counts with the required strict gap.
                    if abs(2 * y - k) * r <= t:
                        continue
                    for a in range(t + 1):
                        cell = a // w
                        assert cell < r
                        assert (a + y >= (cell + 1) * w + low) == (2 * y > k)
                        cases += 1
    return cases


def tables(r):
    count = 0
    for b in range(r + 1):
        hits = [0] * (2 * r + 1)
        for start in range(r):
            for bit in (0, 1):
                word = [0]
                for pair in range(r):
                    word.extend((1, 0) if (pair - start) % r < b else (bit, bit))
                drops = 0
                last = 0
                for i, v in enumerate(word):
                    hits[i] += int(v == i % 2)
                    if i and word[i-1] > v:
                        drops += 1
                    score = 2 * drops + v
                    assert last <= score
                    last = score
                assert drops == b
                count += 1
        assert hits == [2 * r] + [r + b] * (2 * r)
    return count


def sharpness(j):
    r = 2 ** j
    # The mean optimum follows from the advantage per unit of NOT cost.
    for q in range(1, j + 3):
        assert Fraction(min(r, 2 ** q - 1), q) <= Fraction(r - 1, j)
    prob = Fraction(r, 3 * (r - 1))
    assert prob * Fraction(r - 1, r) == Fraction(1, 3)
    assert prob * j - Fraction(j, 3) == Fraction(j, 3 * (r - 1))


if __name__ == "__main__":
    print(sample_cells(), "strict-margin cell comparisons")
    print(sum(tables(r) for r in range(1, 33)), "parity tables")
    for j in range(1, 65):
        sharpness(j)
    print("integer boundary through j=64")
