"""Finite checks of the addresses, the low-word walk and a wrong gap debit."""
from itertools import combinations, product
from random import Random


def sets(u, k):
    return list(map(frozenset, combinations(sorted(u), k)))


def dist(x, y):
    return sum(a != b for a, b in zip(x, y))


def step_checks():
    rails = list(map(frozenset, ((), (0,), (1,), (0, 1))))
    tests = sharp = 0
    for left, right, top in product(rails, repeat=3):
        if not left | right <= top:
            continue
        for x, y in product(left or (0, 1), right or (0, 1)):
            cost = (not left) + (not right) + (len(top) == 2)
            assert (x != y) <= cost
            tests += 1
            sharp += (x != y) == cost and cost == 1
    return tests, sharp


def slide(left, right, d):
    while left != right:
        out = sorted(left - right)[:d]
        inside = sorted(right - left)[:d]
        left = (left - set(out)) | set(inside)
        yield left


def connect(x, y, f, sx, sy, u, p, d):
    mid = f | sx | sy
    mid = mid | set(sorted(u - mid)[:p - len(mid)])
    return [x, *slide(x, mid, d), *slide(mid, y, d)]


def check_paths():
    rng = Random(32334)
    pairs = steps = changing = unused = 0
    m, p = 9, 5
    u = frozenset(range(m))
    f = frozenset({0})
    terms = sets(u - f, 2)[::7]
    xs = {x: next(s for s in terms if s <= x)
          for x in sets(u, p) if f <= x and any(s <= x for s in terms)}
    # A common positive source for each rail. Neither missing pairs nor
    # conflicts are removed. Bits absent on both rails are filled by zero.
    clauses = [rng.sample(sets(u, 2), 2) for _ in range(2*m)]
    def rails(x):
        high = [any(s <= x for s in group) for group in clauses]
        return [frozenset(i for i in range(2) if high[2*j+i]) for j in range(m)]
    low = {x: rails(x) for x in xs}
    holes = max(sum(not b for b in z) for z in low.values())
    words = {x: [int(1 in b) for b in z] for x, z in low.items()}
    for d in range(1, m-p+1):
        upper = {z: rails(z) for z in sets(u, p+d) if any(s <= z for s in terms)}
        bad = max(sum(len(b) == 2 for b in z) for z in upper.values())
        for x, y in product(xs, repeat=2):
            path = connect(x, y, f, xs[x], xs[y], u, p, d)
            assert len(path) <= 1 + 2*((p-len(f)+d-1)//d)
            assert all(z in xs for z in path)
            assert dist(words[x], words[y]) <= (len(path)-1) * (2*holes + bad)
            pairs += 1
            for l, r in zip(path, path[1:]):
                z = l | r
                assert len(z) <= p+d
                z |= set(sorted(u - z)[:p+d-len(z)])
                reasons = sum(not a or not b or len(c) == 2
                              for a, b, c in zip(low[l], low[r], upper[z]))
                diff = dist(words[l], words[r])
                assert diff <= reasons
                changing += diff > 0
                unused += any(not b for b in low[l] + low[r])
                steps += 1
    return pairs, steps, changing, unused


def stress():
    yes = no = ambiguous = wrong = 0
    for m in range(5, 10):
        u = frozenset(range(m))
        for p in range(2, m-1):
            # Positive gate for the zero rail = omission threshold,
            # for the one rail = the bit AND the answer x_0.
            def code(x):
                return [(len(x-{i}) >= p, 0 in x and i in x) for i in u]
            lows = [x for x in sets(u, p) if 0 in x]
            assert len({tuple(code(x)) for x in lows}) == len(lows)
            for x in lows:
                assert all(a != b for a, b in code(x))
                yes += 1
            for d in range(1, min(p, m-p+1)):
                for x in sets(u, p+d):
                    conflict = sum(a and b for a, b in code(x))
                    if 0 in x:
                        assert conflict == len(x)
                        ambiguous += 1
                    else:
                        assert not conflict
                        no += 1
                        # Wrong rule shrinks the gap on a PRESENT request.
                        for deleted in sets(x, d):
                            z = x - deleted
                            child = (len(z) > p-d) or (len(z) == p-d and 0 in z)
                            for i in reversed(sorted(deleted)):
                                child = (i in x and child)  # contradiction term
                            assert child
                            wrong += 1
    return yes, no, ambiguous, wrong


if __name__ == "__main__":
    print("rail tests, tight changes", step_checks())
    print("pairs, steps, changes, steps with holes", check_paths())
    print("low yes, upper no, upper yes, erroneous accepts", stress())
