"""Compare reverse affine observations with direct union in every cell."""
from itertools import product
from random import Random

from batch import READ, bit, linear, schedule


def back(labels, ops):
    for gate, depth in reversed(ops):
        length = len(labels) >> depth
        result = [0] * len(labels)
        perm = READ[gate]
        width = length // len(perm)
        for start in range(0, len(labels), length):
            for j, new in enumerate(perm):
                for delta in range(width):
                    result[start + new*width + delta] |= labels[start + j*width + delta]
        labels = result
    return list(labels)


def test_union():
    total = conflict = unseen = 0
    seed = Random(850)
    for j in range(1, 5):
        q = 1 << j
        cases = (product(range(q), repeat=j) if j <= 3 else
                 ([seed.randrange(q) for _ in range(j)] for _ in range(512)))
        for mat in cases:
            steps = schedule(mat)
            for b in range(q):
                ops = [('neg', i) for i in range(j) if b & bit(j, i)] + steps
                samples = (product((1, 2), repeat=q) if j <= 2 else
                           ([1 << seed.randrange(2) for _ in range(q)] for _ in range(3)))
                for obs in samples:
                    ref = [0] * q
                    for w, v in enumerate(obs):
                        ref[linear(mat, w) ^ b] |= v
                    assert back(obs, ops) == ref, (mat, b, ops, obs, back(obs, ops), ref)
                    total += 1
                    conflict += 3 in ref
                    unseen += 0 in ref
    print('reverse unions, conflicting, with unused coordinates', total, conflict, unseen)


def test_groups():
    rng = Random(510)
    count = compress = rejected = 0
    # Outer map shared across the inner slots, including a possible fixed offset.
    for low, sub, group, high in ((1, 0, 0, 1), (2, 1, 3, 3), (3, 2, 2, 0), (4, 3, 4, 2)):
        q = 1 << low
        for _ in range(20):
            f = low+2
            outer = [rng.randrange(1 << (low+group+high)) for _ in range(f)]
            shift = rng.randrange(1 << f)
            inner = [rng.randrange(1 << f) for _ in range(low)]
            matrix = [0]*low
            for a in range(low):
                for i in range(f):
                    if inner[a] & bit(f, i):
                        matrix[a] ^= outer[i] & (q-1)
            seed = [rng.randrange(2) for _ in range(q)]
            steps = schedule(matrix)
            obs = [0]*q
            seen = []
            for top in range(1 << high):
                fixed = shift ^ linear(outer, top << (low+group))
                columns = [linear(outer, 1 << (i+low)) for i in range(group)]
                for mid in range(1 << (group-sub)):
                    start = fixed
                    for i in range(group-sub):
                        if mid >> i & 1:
                            start ^= columns[sub+i]
                    offsets = [linear(inner, col) for col in columns[:sub]]
                    for v in range(1 << sub):
                        b = linear(inner, start)
                        for i, val in enumerate(offsets):
                            if v >> i & 1:
                                b ^= val
                        base = ((top << group) + (mid << sub) + v) << low
                        row = []
                        for w in range(q):
                            ix = linear(inner, shift ^ linear(outer, base+w))
                            assert ix == linear(matrix, w) ^ b
                            row.append(1 << seed[ix])
                            seen.append((ix, row[-1]))
                            count += 1
                        ops = [('neg', i) for i in range(low) if b & bit(low, i)] + steps
                        new = back(row, ops)
                        obs = [a | c for a, c in zip(obs, new)]
                        assert 3 not in obs
                        if top or mid or v:
                            wrong = row.copy()
                            wrong[0] ^= 3
                            changes = back(wrong, ops)
                            assert any(a | c == 3 for a, c in zip(obs, changes))
                            rejected += 1
            assert all(obs[ix] == v for ix, v in seen)
            compress += 1
    print('nested offset positions, reconstructible logs, conflicting replays', count, compress, rejected)


if __name__ == '__main__':
    test_union()
    test_groups()
