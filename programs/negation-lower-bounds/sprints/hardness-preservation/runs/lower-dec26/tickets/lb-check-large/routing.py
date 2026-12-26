"""Independent descriptor audit in dimension two, base four.

Reference chunks come from sorting the actual edges. The proposed display is
decoded without the edge list, including guesses for absent colors and tails.
"""

from collections import Counter, defaultdict
from itertools import product


P = 4
D = P**2
V = range(D)


def point(i):
    return i % P, i // P


def color(i):
    x, y = point(i)
    return x + 2*y


def band(x, y):
    # The mean is 5 and the half-width is 2.
    return 3 <= x*x + y*y <= 7


def edges():
    groups = defaultdict(list)
    for i, j in product(V, repeat=2):
        x, y = point(i)
        u, v = point(j)
        if i != j and color(i) == color(j):
            assert (x-u)**2 + (y-v)**2 > 4
        if band(x-u, y-v):
            groups[x+u, y+v, color(i)].append((i, j))
    return groups


def decode(a, b, c):
    rank = {}
    for i in V:
        x, y = point(i)
        if (color(i) == c and 0 <= a-x < P and 0 <= b-y < P
                and band(2*x-a, 2*y-b)):
            rank[i] = len(rank)
    return rank


def shift(left, offset):
    # Evaluate the image of every stored one in an array of length 2D-1.
    dest = {D-1-i+offset for i in left}
    assert all(D-1 <= j <= 2*D-2 for j in dest)
    return {j-(D-1) for j in dest}


def check():
    groups = edges()
    charged = {pair for group in groups.values() for pair in group}
    stats = Counter()
    for key in product(range(2*P-1), range(2*P-1), range(12**2)):
        a, b, c = key
        rank = decode(*key)
        ordered = sorted(groups.get(key, []))
        for m, z in product(range(1, D+1), V):
            chunk = ordered[z*m:z*m+m]
            if (z+1)*m > len(rank):
                assert len(chunk) < m
                stats["rejected"] += 1
                stats["partial"] += bool(chunk)
                continue
            left = [i for i in V if i in rank and z*m <= rank[i] < (z+1)*m]
            right = shift(left, a+P*b)
            assert len(chunk) == len(left) == len(right) == m
            assert left == [i for i, _ in chunk]
            assert right == {j for _, j in chunk}
            assert charged.intersection(product(left, right)) == set(chunk)
            stats["complete"] += 1
            stats["later"] += z > 0
            stats["low digit carry"] += a >= P
            stats["two-bit"] += m == 2
            # If the sum were reduced modulo D, high offsets would lose mates.
            wrong = {((a+P*b) % D)-i for i in left}
            stats["modular shift fails"] += wrong != right
            # Dropping even a single mate leaves its positive bit untested.
            for j in right:
                forced = charged.intersection(product(left, right-{j}))
                assert len(forced) == m-1
                stats["dropped mate"] += 1
    assert stats["complete"] + stats["rejected"] == (2*P-1)**2 * 12**2 * D**2
    assert all(stats[k] for k in ("two-bit", "later", "partial", "low digit carry",
                                  "modular shift fails", "dropped mate"))
    print(dict(stats))


if __name__ == "__main__":
    check()
