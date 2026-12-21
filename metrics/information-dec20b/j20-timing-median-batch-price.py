"""Finite checks for cyclic energy, adaptive reweighting, and ordered cells."""
from fractions import Fraction as F
from itertools import accumulate
from random import Random


def layers(values):
    """Binary channel reply means indexed by base-four prefixes."""
    tree = [values]
    while len(values) > 1:
        values = [sum(values[i:i+4])/4 for i in range(0, len(values), 4)]
        tree.insert(0, values)
    return tree


def test_block(q, w):
    d = q*w
    m = 4**d
    rng = Random(d*71+w)
    pilot, left, right = [layers([F(rng.randrange(4, 7), 10) for _ in range(m)])
                          for _ in range(3)]
    # The second batch has a distinct test for each pilot reply.
    tr = 0
    total = [F(0), F(0)]
    for group in range(q):
        lo = group*w
        for start in range(4**lo):
            sums = [[0, 0, 0, 0] for _ in range(3)]
            base = pilot[lo][start]
            for suffix in range(4**w):
                path = start*4**w+suffix
                for k, tree in enumerate((pilot, left, right)):
                    zero = contrast = energy = 0
                    for j in range(w):
                        t = path//4**(w-j-1)
                        row = tree[lo+j+1]
                        a = t//4*4
                        parent = tree[lo+j][a//4]
                        zero += parent
                        contrast += row[a+(t-1)%4]-row[a+(t+1)%4]
                        energy += (row[t]-parent)**2
                    zero /= w
                    avg = tree[lo][start] if k == 0 else zero
                    sq = sum((zero+s*contrast/(5*w)-avg)**2 for s in (-1, 1))/2
                    sums[k][0] += sq
                    sums[k][1] += contrast
                    sums[k][2] += contrast**2
                    sums[k][3] += energy
                    mass = (1 if k == 0 else (base if k == 1 else 1-base))
                    total[min(k, 1)] += mass*sq/(q*4**(lo+w))
                    tr += 2
            for k, (sq, contrast, second, energy) in enumerate(sums):
                assert contrast == 0 and second <= 4*energy
                assert sq <= (energy if k == 0 else 4*energy/(25*w*w))
    assert total[0] <= F(1, 100*q) and total[1] <= F(4, 2500*w*w)
    return tr


def partition(m, w, rng):
    # Counts in units of 1/200. Pilot errors are at most 1/200 per cell.
    q = ((m-1).bit_length()+w-1)//w
    arity = 2**w
    samples = [rng.randrange(m) for _ in range(125)]+[rng.randrange(m)]*75
    counts = [0]*m
    for x in samples:
        counts[x] += 1
    cdf = [0, *accumulate(counts)]
    active, closed = [(0, m)], []
    for i in range(q):
        step = arity**(q-i-1)
        following = []
        for a, b in active:
            for j in range(a, b, step):
                end = min(j+step, b)
                estimate = cdf[end]-cdf[j]+rng.choice([-1, 0, 1])
                (following if estimate > 2 else closed).append((j, end))
        active = following
        assert len(active) <= 200
    cells = sorted(closed+active)
    assert len(cells) <= 200*q*arity
    prev = 0
    for a, b in cells:
        assert a == prev < b
        for j in range(a, b):
            assert 0 <= cdf[b]-cdf[j+1] <= 3
        prev = b
    assert prev == m
    return len(cells)


if __name__ == "__main__":
    print("cyclic channel/sign cases", sum(test_block(*p)
          for p in [(2, 2), (2, 3), (3, 2), (4, 1)]))
    rng = Random(5527)
    print("ordered cells", sum(partition(m, w, rng)
          for w in range(1, 7) for m in range(2, 5000, 47)))
