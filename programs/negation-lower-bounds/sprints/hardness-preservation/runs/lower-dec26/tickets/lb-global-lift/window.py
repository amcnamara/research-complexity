"""Check the window identity and the two row invariants on finite sets."""
from itertools import combinations, permutations
from math import comb, factorial
from random import Random


def window(n):
    words = range(1 << n)
    checks = 0
    for y in words:
        r = y.bit_count()
        # Treat a candidate as successful on the designated sample only.
        # Also check the prescription with no successes.
        for correct in [None, *words]:
            for k in range(1, 4):
                hits = 0
                # The lower test uses only exact cardinality on the required
                # leaves. All off-promise leaves deliberately accept here.
                for j in range(n+k):
                    if j < r:
                        hits += 1
                        continue
                    passed = False
                    for a in range(max(0, j-k+1), min(j, r)+1):
                        all_b = True
                        for b in range(a, min(n, j)+1):
                            gap = b-a
                            v = {s: ((y & ~s).bit_count() != a or
                                     (y & ~s) == correct)
                                 for s in words if s.bit_count() == gap}
                            for i in range(gap-1, -1, -1):
                                for s in words:
                                    if s.bit_count() == i:
                                        v[s] = sum(v[s | (1 << x)] for x in range(n)
                                                   if not (s >> x) & 1) >= n-a-i
                            all_b &= v[0]
                        passed |= all_b
                    if passed:
                        assert correct is not None and (y & correct) == correct
                        assert correct.bit_count() >= j-k+1
                    hits += passed
                if correct == y:
                    assert hits == r+k
                if correct is None or (correct & y) != correct:
                    assert hits == r
                assert r <= hits <= r+k
                checks += 1
    return checks


def sample_checks():
    # Verify uniqueness of the two labels on actual relabelled rows.
    gen = Random(4539)
    n, a, r = 13, 3, 6
    tried = valid = 0
    for _ in range(50):
        graph = [set() for _ in range(n)]
        for i, j in combinations(range(n), 2):
            if gen.getrandbits(1):
                graph[i].add(j)
                graph[j].add(i)
        for _ in range(120):
            pi = gen.sample(range(n), n)
            roots = pi[:a]
            sample = pi[:r]
            nonroots = [x for x in range(n) if x not in roots]
            profile = lambda x: tuple(len(graph[x] & graph[z]) for z in roots)
            signature = lambda x: tuple(z in graph[x] for z in sample)
            tried += 1
            if len({profile(x) for x in nonroots}) != n-a:
                continue
            if len({signature(x) for x in pi[r:]}) != n-r:
                continue
            rows = [{j for j in range(n) if pi[j] in graph[x]} for x in sample]
            for i in range(a, r):
                local = tuple(len(rows[i] & row) for row in rows[:a])
                assert [x for x in nonroots if profile(x) == local] == [pi[i]]
            for i in range(r, n):
                local = tuple(i in row for row in rows)
                assert [x for x in pi[r:] if signature(x) == local] == [pi[i]]
            valid += 1
    assert valid > 0
    return tried, valid


def count_mean(n):
    count = 0
    pairs = list(combinations(range(n), 2))
    for x in ({(0, 1)}, {(0, j) for j in range(1, n)},
              {(i, i+1) for i in range(n-1)}):
        for m in range(len(pairs)+1):
            S = set(pairs[:m])
            total = sum(sum(tuple(sorted((p[i], p[j]))) in S for i, j in x)
                        for p in permutations(range(n)))
            assert total*comb(n, 2) == len(x)*m*factorial(n)
            count += 1
    return count


if __name__ == "__main__":
    print("window checks:", sum(window(m) for m in range(1, 6)))
    print("row samples, both conditions:", sample_checks())
    print("expectation identities:", sum(count_mean(n) for n in range(2, 7)))
