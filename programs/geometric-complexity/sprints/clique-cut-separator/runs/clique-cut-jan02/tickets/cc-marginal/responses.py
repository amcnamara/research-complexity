"""Exercise the triangular argument where identical terminal values can move between words."""
from fractions import Fraction
from itertools import product
from packed import constants, codes


def reading(row, words, partition):
    # The two pieces are rational in the row. On the samples, the
    # loss in each cell is a nonnegative sum and its designated zero is unique.
    out = [[], []]
    for j, w in words:
        f = (row[j]-w)*(row[j]-w+1)
        z = (row[j] + 2*w - partition)**2
        out[0].append(Fraction(f*z, 1+z))
        out[1].append(Fraction(f, 1+z))
        assert out[0][-1] + out[1][-1] == f
    return out


def representatives(values):
    first = {}
    for i, value in enumerate(values):
        if value:
            first.setdefault(value, i)
    return tuple(first.values())


def check(r):
    m = r-2
    values = codes(constants(r)[0])
    words = list(product(range(m), values))
    samples = []
    for row in product(values, repeat=m):
        data = reading(row, words, values[2])
        reps = [representatives(f) for f in data]
        zeros = [i for i, (j, w) in enumerate(words) if w == row[j]]
        assert len(zeros) == m
        assert all(f[i] == 0 for f in data for i in zeros)
        samples.append((sum(map(len, reps)), reps, zeros, data))
    samples.sort(key=lambda p: p[0])
    assert len({p[0] for p in samples}) > 1
    count = 0
    for i, (height, reps, zeros, _) in enumerate(samples):
        for j, (height2, _, _, tested) in enumerate(samples):
            if height2 > height:
                break
            nonzero = True
            for indices, vals in zip(reps, tested):
                # Check the factors of the product without large multiplications.
                used = {vals[k] for k in indices}
                if 0 in used or len(used) != len(indices) or any(vals[k] in used for k in zeros):
                    nonzero = False
                    break
            assert nonzero == (i == j)
            count += 1
    return count


if __name__ == '__main__':
    print('Diagonal or forced zero checks', check(3)+check(4))
