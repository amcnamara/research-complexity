"""Small exact controls for fixed incidence graphs and the split construction."""

from collections import Counter, defaultdict
from math import comb


def response(word, columns):
    value = 0
    for i, c in enumerate(columns):
        if (word >> i) & 1:
            value ^= c
    return value


def stars():
    # Union of d cyclic matchings on a complete bipartite graph, then truncate.
    # Compute both the all-even probability and the one-sided estimate.
    counts = Counter()
    for size in (3, 4, 5):
        for d in (2, 3):
            full = [(1 << i) | (1 << (size + (i + k) % size))
                    for i in range(size) for k in range(d)]
            for trim in range(d):
                n = len(full) - trim
                t = n // d
                even, left = Counter(), Counter()
                for word in range(1 << n):
                    z = response(word, full[:n])
                    j = word.bit_count()
                    even[j] += int(z == 0)
                    left[j] += int(z & ((1 << t) - 1) == 0)
                counts["graphs"] += 1
                for j in range(n + 1):
                    counts["weights"] += 1
                    assert even[j] <= left[j]
                    num, den = (n ** d + (n - 2 * j) ** d) ** t, (2 * n ** d) ** t
                    mass = j ** j * (n - j) ** (n - j)
                    assert left[j] * mass * den <= num * n ** n
                    assert (n + 1) * comb(n, j) * mass >= n ** n
                    assert left[j] * den <= (n + 1) * num * comb(n, j)
                    if d % 2 and 2 * j >= n:
                        assert num * (2 ** t) <= den
                if d % 2:
                    assert left[n] == 0
                elif trim == 0:
                    assert even[n] == 1
                    counts["even full misses"] += 1
    return dict(counts)


def split():
    # Two endpoint bits for each of the first six inputs, three per last input.
    mark = [(1 << i) | (1 << (2 + j)) for i in range(2) for j in range(3)]
    rest = [sum(1 << (2 * j + ((i >> j) & 1)) for j in range(3)) for i in range(8)]
    complement = [0] + [1 << j for j in range(8)]
    assert len({response(x, rest) for x in complement}) == len(complement)
    chunks = (3, 4, 8, 16, 32)

    def flags(x):
        return sum((1 << j) for j, mask in enumerate(chunks) if x & mask)

    def name(x, u):
        return response(x, mark), response(u, rest)

    differences = [v for v in range(64) if not response(v, mark)]
    recover = {flags(v): v for v in differences}
    assert len(recover) == len(differences)
    positives = {(x, u) for x in range(64) for u in complement
                 if (response(x, mark) + u.bit_count()) % 3 and (x + u) % 5}
    groups = defaultdict(list)
    for x, u in sorted(positives):
        groups[name(x, u)].append((x, u))
    cnt = Counter()
    nonlinear_names = set()
    for x in range(64):
        for u in range(256):
            cnt["tables"] += 1
            record = name(x, u)
            yes = (x, u) in positives
            if record not in groups:
                assert not yes
                continue
            y, w = groups[record][0]
            hit = flags(x ^ y)
            candidate = (y ^ recover[hit], w)
            accepted = u == w and candidate in positives
            assert accepted == yes
            cnt["false without complement check"] += int(candidate in positives and not yes)
            if yes:
                nonlinear_names.add((record, hit))
    cnt["positives"] = len(positives)
    cnt["records"] = len(groups)
    cnt["max list"] = max(map(len, groups.values()))
    assert cnt["false without complement check"] > 0
    assert len(nonlinear_names) == len(positives) > len(groups)
    return dict(cnt)


if __name__ == "__main__":
    print("stars", stars())
    print("split", split())
