"""Endpoint classification, deletion signs and orientation checks on small faces."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from random import Random
from subprocess import check_output
import sys

prior = Path(__file__).resolve().parents[1] / "l2-odd-test" / "examples.py"
assert check_output(["git", "hash-object", str(prior)], cwd=prior.parent,
                    text=True).strip() == "8a61896cf2a938d09be71e8ce82c881dd274635d"
sys.path.insert(0, str(prior.parent))
from examples import augment, bits, par, rank, vector


def data(c):
    m = len(c)
    theta = 1 << (2*m)
    t = (1 << m)-1
    cols = []
    for i, row in enumerate(c):
        a = 1 << i
        cols.extend((a, a ^ (row << m)))
    for j in range(m):
        b = 1 << (m+j)
        cols.extend((b, b ^ theta))
    return cols, t, t ^ theta


def classify(c, mask):
    # Empty left and doubled right pairs are forbidden.
    m = len(c)
    left = [(mask >> (2*i)) & 3 for i in range(m)]
    right = [(mask >> (2*(i+m))) & 3 for i in range(m)]
    if 0 in left or 3 in right:
        return None
    both = [i for i in range(m) if left[i] == 3]
    gone = vector(j for j in range(m) if right[j] == 0)
    if len(both) != gone.bit_count() or rank(c[i] & gone for i in both) != len(both):
        return None
    # Exhaust all candidate values of the normal on the right axes.
    matches = []
    for b in range(1 << m):
        if any(r and (1 << ((b >> j) & 1)) != r for j, r in enumerate(right)):
            continue
        if any(par(c[i] & b) for i in both):
            continue
        matches.append(sum(par(row & b) for i, row in enumerate(c) if left[i] == 2) % 2)
    assert len(matches) == 1
    return len(both), matches[0]


def dims(cols, t, w):
    return rank(cols), rank(cols+[t]), rank(cols+[w])


def expect(m, triple):
    d, dt, dw = triple
    if d != 2*m:
        return None
    if dt == d and dw > d:
        return 0
    if dw == d and dt > d:
        return 1
    return None


def all_small():
    checked = 0
    for m in (1, 2, 3):
        mid = [vector(s) for s in combinations(range(4*m), 2*m)]
        for c in product(range(1 << m), repeat=m):
            cols, t, w = data(c)
            for u in mid:
                r = classify(c, u)
                label = expect(m, dims([cols[i] for i in bits(u)], t, w))
                assert (None if r is None else r[1]) == label
                checked += 1
    print("small matrix and middle-layer pairs", checked)


def test_gate(word, pivot, zero_top, cols, w):
    # Truth-table evaluation of the monotone guards. The known two-rail
    # full-rank block is checked at its semantic interface.
    pairs = []
    for i in range(len(cols)):
        x = (word >> i) & 1
        y = int((word & ~(1 << i)).bit_count() >= len(cols)//2)
        on = (pivot & x) | (zero_top & y)
        off = (pivot & y) | (zero_top & x)
        assert on+off == 1
        pairs.append(on)
    yes = int(rank([col for col, bit in zip(cols, pairs) if bit]+[w]) == len(cols)//2+1)
    return (pivot & yes) | (zero_top & (1-yes))


def face():
    # Same P=16 instance as l2-law-cover/replay.py.
    p, g, m = 16, 2, 4
    c = (0b1011, 0b0110, 0b1101, 0b1100)
    cols, t, w = data(c)
    rng = Random(290)
    aux = [rng.randrange(1 << 10) for _ in range(18)]
    fixed = [1, 2]
    dcounts, acounts, profile = Counter(), Counter(), Counter()
    reps, data_reps = {}, {}
    for mask in range(1 << len(aux)):
        a = [aux[i] for i in bits(mask)]
        key = len(a), rank(a), rank(a+fixed)
        acounts[key] += 1
        reps.setdefault(key, mask)
    for u in range(1 << len(cols)):
        a = [cols[i] for i in bits(u)]
        triple = dims(a, t, w)
        dcounts[(len(a), *triple)] += 1
        desc = classify(c, u)
        actual = expect(m, triple) if len(a) == 2*m else None
        assert (None if desc is None else desc[1]) == actual
        if desc is None:
            continue
        profile[desc] += 1
        data_reps.setdefault(desc, u)
        assert test_gate(u, 1, 0, cols, w) == 1-actual
        assert test_gate(u ^ 65535, 0, 1, cols, w) == actual

    # Exhaust the product via additive rank signatures.
    count = [0, 0]
    for (a, d, dt, dw), mult in dcounts.items():
        for (b, e, ef), num in acounts.items():
            pos = a+b == p and dw+ef == p+g+1 and dt+e == p
            neg = (a+b == p+g and d+e == p+g and dw+ef == p+g
                   and dt+e == p+g+1)
            z = expect(m, (d, dt, dw)) if a == 2*m else None
            assert pos == (z == 0 and b == e == 8 and ef == 10)
            assert neg == (z == 1 and b == e == 10)
            count[0] += int(pos)*mult*num
            count[1] += int(neg)*mult*num
    assert sum(dcounts.values())*sum(acounts.values()) == 2**34
    # Independent minor count using the rank of the complementary Schur block.
    for size in range(5):
        minors = sum(rank(c[i] & vector(jj) for i in ii) == size
                     for ii in combinations(range(4), size)
                     for jj in combinations(range(4), size))
        for z in (0, 1):
            if minors:
                p = 2*(4-size)
                twice = (1 << p) + (-1)**z * (1 << (p-rank(c)+size))
                assert 2*profile[size, z] == minors*twice
            else:
                assert profile[size, z] == 0
    print("data counts by (exchanged pairs, normal bit)", sorted(profile.items()))
    print("all face words, ordinary positives and negatives", 2**34, *count)

    base = cols+[u << 9 for u in aux]+[w]+[u << 9 for u in fixed]+[t]
    aug = augment(base)
    high = vector(range(2*len(base)+1, len(aug)))
    var = vector(range(34)) | vector(range(len(base), len(aug)))
    f = vector(range(34, len(base)-1))
    target = 1 << (len(base)-1)
    def dim(x):
        return rank(aug[i] for i in bits(x))
    checked = 0
    for (_, z), u in data_reps.items():
        v = reps[(10, 10, 10) if z else (8, 8, 10)]
        e = u | (v << 16) | high
        for rev in (0, 1):
            x = e ^ (var if rev else 0)
            yes = int(z == rev)
            assert yes == int(x.bit_count() == 55 and dim(x | f) == 58
                              and dim(x | target) == 55)
            assert 1-yes == int(x.bit_count() == 57 and dim(x) == dim(x | f) == 57
                                and dim(x | target) == 58)
            assert yes == test_gate(x & 65535, int(bool(x & high)),
                                    (x >> (2*len(base))) & 1, cols, w)
            checked += 1
    print("augmented representatives across both orientations", checked)


if __name__ == "__main__":
    face()
    all_small()
