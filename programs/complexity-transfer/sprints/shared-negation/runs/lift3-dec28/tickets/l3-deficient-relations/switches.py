"""Replay rank shrink on all type-size-two choices. No spacing claim at this size."""
from itertools import combinations


def dot(x, y):
    return (x & y).bit_count() % 2


def rows(m):
    return [sum(1 << (2*i+(a ^ (m >> (3*i+j) & 1))) for i in range(3))
            for j in range(3) for a in range(2)]


def transpose(A):
    return [sum(1 << i for i, r in enumerate(A) if r >> j & 1) for j in range(6)]


def kernel(A):
    return {v for v in range(64) if not any(dot(x, v) for x in A)}


def replay():
    ks = {m: (kernel(rows(m)), kernel(transpose(rows(m)))) for m in range(512)}
    fixed = {0, 15, 51, 60}
    extra = choices = increments = witnesses = 0
    controls = set()
    for m, (right, left) in ks.items():
        assert fixed <= right and fixed <= left
        if right == fixed:
            assert left == fixed
            # Two distinct checks of a type have equal values on all left words.
            for b in [3, 12, 48]:
                assert all(not dot(b, v) for v in left)
                assert any(sum(dot(x, u) << i for i, x in enumerate(rows(m))) == b
                           for u in range(64))
                witnesses += 1
            continue
        extra += 1
        for x in right-fixed:
            for y in left-fixed:
                choices += 1
                valid = 0
                for i in range(3):
                    for j in range(3):
                        u, v = 3 << (2*i), 3 << (2*j)
                        if not dot(x, u) or not dot(y, v):
                            continue
                        b = m ^ (1 << (3*i+j))
                        assert ks[b][0] == {a for a in right if not dot(a, u)}
                        assert ks[b][1] == {a for a in left if not dot(a, v)}
                        assert 2*len(ks[b][0]) == len(right)
                        valid += 1
                        controls.add((m, b))
                assert valid > 0
                increments += valid
    print("graphs", len(ks), "extra", extra, "pairs", choices, "rank increases", increments,
          "distinct switches", len(controls), "two-bit queries", witnesses)
    # Two nonconstant binary columns always have two positions differing on both.
    count = 0
    for n in range(2, 8):
        for x in range(1, 2**n-1):
            for y in range(1, 2**n-1):
                assert any(dot(x, 2**i+2**j) and dot(y, 2**i+2**j)
                           for i, j in combinations(range(n), 2))
                count += 1
    print("binary-column tests", count)


if __name__ == "__main__":
    replay()
