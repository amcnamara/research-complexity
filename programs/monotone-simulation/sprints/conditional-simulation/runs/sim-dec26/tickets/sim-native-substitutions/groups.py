"""Exact finite checks on the shared star and the two-choice construction."""
from itertools import combinations, product
from math import comb


def stars():
    count = 0
    for v in range(8, 13):
        # Vertex 0 is the center t. Each directed pair is a label and
        # the endpoint it omits from the star.
        oriented = [(i, j) for i in range(1, v) for j in range(1, v) if i != j]
        for pair in combinations(oriented, 2):
            if set(pair[0]) == set(pair[1]):
                continue
            ends = {x for e in pair for x in e}
            leg = next(x for x in range(1, v) if x not in ends)
            full = set(range(1, v))
            def read(present, spoke):
                return tuple((edge in present) or (full-{edge[0]} <= spoke) for edge in pair)
            assert read((), full) == (True, True)
            assert read((), full-{leg}) == (False, False)
            assert read(pair, full-{leg}) == (True, True)
            count += 1
    return count


def capacities():
    count = 0
    for v in range(1024, 20001):
        k, n = (v+1)//2, comb(v, 2)
        core = comb(k, 2)
        # The common-leg test excludes at most four vertices from fillers.
        forced = core + v-k
        assert forced <= (n+2)//3
        assert forced + (v-k-4)*(k-3) >= 2*n//3
        # At most v/64 old vertices are consumed on each side of the choices.
        slot = v//64
        fixed, spare = k-slot, v-k-slot
        assert core <= (n+2)//3
        assert core + fixed*spare >= 2*n//3
        count += 1
    return count


def slots():
    cases = 0
    for m, q, core in [(3, 1, 4), (4, 2, 5), (5, 3, 7), (6, 5, 8)]:
        def required(word):
            groups = [(i, word[i], j) for i in range(m) for j in range(q)]
            # Negative indices stand for mandatory core vertices.
            fixed = [(-1, 0, j) for j in range(core)]
            return set(combinations(fixed+groups, 2))
        choices = {w: required(w) for w in product((0, 1), repeat=m)}
        for s, old in choices.items():
            for i, j in combinations(range(m), 2):
                e = ((i, 1, 0), (j, 1, 0))
                assert (e in old) == bool(s[i] and s[j])
            for t, new in choices.items():
                diff = sum(i != j for i, j in zip(s, t))
                k = core+q*m
                assert len(new-old) == comb(k, 2)-comb(k-q*diff, 2)
                assert len(new-old) >= core*q*diff
                cases += 1
    return cases


if __name__ == "__main__":
    print("proxy pairs", stars())
    print("capacity cases", capacities())
    print("choice pairs", slots())
