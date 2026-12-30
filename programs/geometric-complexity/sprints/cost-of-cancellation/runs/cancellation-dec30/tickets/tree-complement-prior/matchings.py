"""Exact checks for the exchange of cyclic matching classes."""
from itertools import combinations, permutations, product


def conditional(k):
    # Vectors and their transforms are in the natural permutation action.
    labels = range(k)
    pairs = list(combinations(labels, 2))
    group = [p for p in permutations(labels)
             if sum(p[i] > p[j] for i, j in pairs) % 2 == 0]
    h = len(group)
    total = [[0] * k for _ in labels]
    selected = [[[[0] * k for _ in labels] for _ in labels] for _ in labels]
    for p in group:
        for i, x in enumerate(p):
            total[x][i] += 1
            for s, a in enumerate(p):
                selected[a][s][x][i] += 1
    for a, s, x, i in product(labels, repeat=4):
        # Clear the denominator of (k-1)/k times conditional minus uniform.
        lhs = k * (k-1) * (k * selected[a][s][x][i] - total[x][i])
        assert lhs == h * (k * (x == a) - 1) * (k * (i == s) - 1)
    return h


def exchange(k):
    labels = range(k)
    count = 0
    tests = list(permutations(labels)) if k == 4 else [
        tuple(j if t == i else i if t == j else t for t in labels)
        for i, j in combinations(labels, 2)]
    # Use every basis vector of the space of matching values.
    for sigma, s in product(tests, labels):
        def delta(a, b):
            t = (b-a) % k
            return int(sigma[t] == s) - int(t == s)

        for x, y in product(labels, repeat=2):
            effect = sum((k * (x == a) - 1) * (k * (y == b) - 1) * delta(a, b)
                         for a, b in product(labels, repeat=2))
            assert effect == k*k*delta(x, y)
        count += 1
    return count


def forests(k):
    def rank(residues):
        # Component count, including the empty set of selected edges.
        neighbors = [set() for _ in range(2*k)]
        for t, i in product(residues, range(k)):
            j = k + (i+t) % k
            neighbors[i].add(j)
            neighbors[j].add(i)
        unseen = set(range(2*k))
        c = 0
        while unseen:
            c += 1
            todo = [unseen.pop()]
            while todo:
                for j in neighbors[todo.pop()] & unseen:
                    unseen.remove(j)
                    todo.append(j)
        return 2*k - c

    even = range(2, k, 2)
    count = 0
    for t in range(k//2+1):
        choices = [set()] if not t else [set(z) | {0} for z in combinations(even, t-1)]
        for s in choices:
            a, b = {1}, {k-1}
            assert rank(s | a) + rank(s | b) > rank(s) + rank(s | a | b)
            count += 1
    return count


if __name__ == "__main__":
    for k in (4, 6, 8):
        print(f"k={k}, even permutations {conditional(k)}, class tests {exchange(k)}")
    for k in (4, 6, 8, 10, 12, 16, 24):
        print(f"k={k}, strict tree rank tests {forests(k)}")
