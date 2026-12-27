"""Printed endpoints, reverse steps, and the exceptional-pair calculation."""
from collections import Counter
from itertools import permutations, product


def second_word(letters, printed):
    # A single prime marks the rear side.
    if printed:
        # In (2) each endpoint condition is existential with an implication.
        first = any(i != 0 or len(s) == 1 for i, s in enumerate(letters))
        last = any(i+1 != len(letters) or len(s) == 2 for i, s in enumerate(letters))
    else:
        first, last = len(letters[0]) == 1, len(letters[-1]) == 2
    if not first or not last:
        return False
    for x, y in zip(letters, letters[1:]):
        if len(x) == 1:
            if y != x + "'":
                return False
        elif len(y) != 1 or (printed and y != x[0]):
            return False
    return True


def printed_examples():
    for alphabet_word in (('a', 'a', "a'"), ('a', 'b', "a'", "b'")):
        hits = [[], []]
        for p in permutations(range(len(alphabet_word))):
            # Clause (3a). The first traversal is a single tile.
            if any(j < i and len(alphabet_word[i]) == len(alphabet_word[j])
                   for h, i in enumerate(p) for j in p[h+1:]):
                continue
            word = tuple(alphabet_word[i] for i in p)
            for j in (0, 1):
                if second_word(word, printed=not j):
                    hits[j].append(word)
        print("tile", alphabet_word, "printed / corrected", hits)
        if len(alphabet_word) == 3:
            assert hits == [[('a', "a'", 'a')], []]
        else:
            assert hits == [[], [('a', "a'", 'b', "b'")]]


def capped_bins():
    # Visible order is natural. Coalesce all overlaps by complete diagrams.
    probes = 0
    for n in range(1, 7):
        d = range(n)
        for first in permutations(d):
            rank = {x: i for i, x in enumerate(first)}
            for x in d:
                roles = {y: (rank[y]-rank[x] == 1, rank[x]-rank[y] == 1,
                             y-x == 1, x-y == 1) for y in d if y != x}
                assert len({r for r in roles.values() if any(r)}) == sum(
                    any(r) for r in roles.values())
                for bits in product((0, 1), repeat=n):
                    bins = Counter((bits[y], y < x) for y in roles)
                    used = Counter((bits[y], y < x) for y in roles if any(roles[y]))
                    remote = Counter((bits[y], y < x) for y in roles if not any(roles[y]))
                    for key, m in bins.items():
                        c, left = key
                        arm = range(x) if left else range(n-1, x, -1)
                        # Reachable chain lengths using only earlier colour hits.
                        sizes = {0}
                        for y in arm:
                            if bits[y] == c:
                                sizes |= {j+1 for j in sizes}
                        assert sizes == set(range(m+1))
                        for k in (0, 1, 2, n+1):
                            assert min(k, min(k+4, m)-used[key]) == min(k, remote[key])
                            probes += 1
    print("capped bin tests", probes)


if __name__ == "__main__":
    printed_examples()
    capped_bins()
