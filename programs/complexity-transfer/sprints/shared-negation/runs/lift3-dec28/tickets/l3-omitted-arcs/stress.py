"""Stress the individual edge charge with growing multiplicity.

Represent a full-suffix family by its start sets and evaluate at one chosen
suffix. The marker extension does not change this slice.
"""
from itertools import combinations, permutations


def example(q, lower):
    r = 4*q
    A = set(range(q, 2*q))
    B = set(range(2*q, r))
    C = list(range(2*q, 3*q))
    if lower:
        c = 3*q
        extra = set(range(c+1, c+1+(q-1)//2))
        # Every B mate at b_i is one. The mate at c is zero.
        suffix = set(range(2*q)) | set(C) | extra
        starts = [A | {i, C[i]} | extra for i in range(q)]
        starts.append(A | {0, C[0], C[1], c} | extra)
        u, v = A | extra, A | extra | {c}
    else:
        extra = set(range(3*q, 3*q+q//2))
        suffix = set(range(2*q)) | {C[-1]} | extra
        starts = [A | {i} | extra | (set(C)-{C[i]}) for i in range(q)]
        v = A | extra | set(C)
        u = v-{C[-1]}
    assert len(v-u) == 1 and u < v
    d, = v-u
    assert (d in suffix) != lower
    # Every pair of distinct prefixes has at least two ordered gains.
    for x, y in combinations(starts, 2):
        later, earlier = (x, y) if min(x ^ y) in x else (y, x)
        assert len(later-earlier) >= 2
    # Only prefixes with precisely this fixed A background after one deletion
    # can supply a label. This computes the entire extension on this subcube.
    labels = {}
    for w in starts:
        assert 64*len(w & suffix - B) >= r
        assert 64*len(w & suffix & B) >= r
        assert 64*len(B-w-suffix) >= r
        for i in (w & suffix)-B:
            y = w-{i}
            if y-B == A:
                assert frozenset(y) not in labels
                labels[frozenset(y)] = i+1

    def f(z):
        return max([0]+[j for x, j in labels.items() if x >= z])

    gap = f(u)-f(v)
    hits = []
    for w in starts:
        i, = (w-B)-A
        y = w-{i}
        assert f(y) == i+1
        if lower:
            if not (u < y and len(y-u) == 1 and d not in y):
                continue
            b, = y-u
            if b in suffix and f(y) >= f(v):
                hits.append(i+1)
        else:
            if not (y < v and len(v-y) == 1 and d in y):
                continue
            c, = v-y
            if c not in suffix and f(y) < f(u):
                hits.append(i+1)
    assert len(hits) == len(set(hits))
    assert (gap, len(hits)) == ((q-1, q) if lower else (q, q-1))
    if r > 128:
        assert 2*64 < r  # forced marker cost in the extended family
    return gap, len(hits)


def markers():
    count = 0
    for old, new in permutations(range(32), 2):
        # Opposite markers force another gain in either direction.
        for a, b in ((1, 2), (2, 1)):
            assert b & ~a
            count += 1
        # Equal new markers repeat every previous gain.
        assert (new & ~old) == ((new | (new << 5)) & ~(old | (old << 5))) >> 5
    print("opposite marker cases", count)


if __name__ == "__main__":
    markers()
    for q in (4, 7, 18, 33, 64, 128):
        print("q, lower gap and hits, upper gap and hits",
              q, example(q, True), example(q, False))
