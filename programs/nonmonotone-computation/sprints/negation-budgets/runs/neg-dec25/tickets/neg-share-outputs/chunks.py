"""Exercise every code branch of (11) and both forms of local star repair."""
from collections import Counter
from itertools import combinations
from outputs import boards, cube


def wins(u, vertices):
    return {(u, v) for v in vertices if u != v}


def choices(n):
    for mask in range(1 << (n-1)):
        ends = [i+1 for i in range(n-1) if mask & (1 << i)] + [n]
        yield ends


def run(n):
    count = Counter()
    for x in boards(n):
        leader = {m: next((u for u in range(m) if wins(u, range(m)) <= x), None)
                  for m in range(1, n+1)}
        for ends in choices(n):
            h = next((h for h in ends if leader[h] is None), n)
            m = max([0] + [t for t in ends if t < h])
            assert m == 0 or leader[m] is not None
            v = leader.get(m)
            block = list(range(m, h)) + ([] if v is None else [v])
            # Local check uses every possible local star, independently
            # of refinements or coefficients in a particular identity.
            active = False
            for u in block:
                if not wins(u, block) <= x:
                    continue
                assert not active
                active = True
                alternatives = [(wins(u, range(n)), "star")]
                if m and u != v:
                    for t in range(m):
                        if t == v:
                            continue
                        w = cube(wins(v, range(m)), wins(u, block),
                                 [(t, u)], wins(u, range(t)))
                        assert {(t, u), (u, v), (v, t)} <= w
                        alternatives.append((w, "triangle"))
                result = [kind for w, kind in alternatives if w <= x]
                assert len(result) == 1
                assert (result[0] == "star") == (leader[h] == u and h == n)
                count[result[0]] += 1
                if h < n and leader[n] is not None:
                    count["early failure before global star"] += 1
            if not active:
                assert leader[h] is None
                assert any((a, b) in x and (b, c) in x and (c, a) in x
                           or (b, a) in x and (c, b) in x and (a, c) in x
                           for a, b, c in combinations(block, 3))
                count["no local star"] += 1
    return count


if __name__ == "__main__":
    print(sum((run(n) for n in range(3, 7)), Counter()))
