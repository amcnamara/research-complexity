"""Small exact barycenter and uniqueness checks using ordinary mask pairs."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import sys


def thin(q, feature):
    # Stop at dissociated support even if the theoretical bound is much larger.
    sums = {}
    keys = list(q)
    for n in range(len(keys)+1):
        for sub in combinations(keys, n):
            col = tuple(map(sum, zip(*(feature(a) for a in sub))))
            if col not in sums:
                sums[col] = set(sub)
                continue
            old, new = sums[col] - set(sub), set(sub) - sums[col]
            assert old and new
            a, b = min(q[i] for i in old), min(q[i] for i in new)
            for step, prob in ((a, F(b, a+b)), (-b, F(a, a+b))):
                t = {i: v + step*((i in new)-(i in old)) for i, v in q.items()}
                assert min(t.values()) == 0
                for factor, small in thin({i: v for i, v in t.items() if v}, feature):
                    yield prob*factor, small
            return
    yield F(1), q


def edges(q):
    y = Counter()
    for k, w in q.items():
        for e in combinations(sorted(k), 2):
            y[e] += w
    return y


def verify(q, seen, y, marks):
    r = len(next(iter(q)))
    z = edges(q)
    assert all(z[e] == y[e] for e in seen)
    assert sum(z.values()) == sum(q.values())*r*(r-1)//2
    recovered = {}
    for k in marks:
        row = {j if i == k else i: v for (i, j), v in z.items() if k in (i, j)}
        assert len(row) == r-1 and len(set(row.values())) == 1
        recovered[frozenset(row) | {k}] = next(iter(row.values()))
        assert not any(j in row for j in marks)
    assert recovered == q


def bits(n):
    return product(range(2), repeat=n)


def mask(u, start=0):
    return frozenset(2*(j+start)+b for j, b in enumerate(u))


def run():
    count = 0
    for seen in (((0, 2), (2, 6)), ((4, 6), (0, 7)), ((1, 4), (2, 5))):
        old = {mask(u): 1+i % 3 for i, u in enumerate(bits(3)) if "--full" in sys.argv or sum(u) % 2 == 0}
        base = {k | mask(t, 3): v for k, v in old.items() for t in bits(1)}
        full = {k | mask(t, 4): v for k, v in base.items() for t in bits(4)}
        feature = lambda k: (1, *(int(set(e) <= k) for e in seen))
        y, avg = edges(full), Counter()
        for prob, law in thin(base, feature):
            assert len(law) <= 4
            for flip in bits(4):
                row, marks = {}, []
                for i, (a, weight) in enumerate(law.items()):
                    tag = tuple(b ^ (i == j) for j, b in enumerate(flip))
                    row[a | mask(tag, 4)] = weight*16
                    marks.append(2*(4+i)+tag[i])
                verify(row, seen, y, marks)
                for k, v in row.items():
                    avg[k] += v*prob/16
                count += 1
        assert avg == full
    print(f"{count} rigid laws, three two-edge projections and full barycenters checked")


if __name__ == "__main__":
    run()
