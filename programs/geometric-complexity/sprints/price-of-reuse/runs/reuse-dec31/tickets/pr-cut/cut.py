"""Small exact checks for the hand argument in cut.md. Standard library only."""

from fractions import Fraction as F
from itertools import combinations, permutations, product


def powers(xs):
    xs = tuple(xs)
    for size in range(len(xs) + 1):
        yield from combinations(xs, size)


def capacity(rows, m, quota, cap):
    def budget(X):
        return quota * (len(rows) - len(X)) + sum(
            min(cap, sum(j in rows[i] for i in X)) for j in range(m)
        )
    return min((budget(X), X) for X in powers(range(len(rows))))


def cuts():
    count = 0
    for rows in product(list(powers(range(3))), repeat=3):
        for quota, cap in product((1, 2), repeat=2):
            keep = [[s for s in powers(row) if len(s) <= quota] for row in rows]
            best = max(sum(map(len, q)) for q in product(*keep)
                       if all(sum(j in s for s in q) <= cap for j in range(3)))
            flow, X = capacity(rows, 3, quota, cap)
            assert flow == best
            H = [j for j in range(3) if sum(j in rows[i] for i in X) >= cap]
            assert flow == (quota * (3-len(X)) + cap * len(H)
                            + sum(j not in H for i in X for j in rows[i]))
            count += 1
    for n in range(2, 7):
        for k, cap in product(range(1, 5), range(1, n)):
            assert capacity([range(k)] * n, k, k, cap) == (k*cap, tuple(range(n)))
    return count


def table_tests():
    for k in range(2, 15):
        for ratio in (F(0), F(1), F(1, k)):
            energy = (k + k*(k-1)*ratio**2) / k**2
            if ratio == 0:
                assert 1/energy == k
            elif ratio == 1:
                assert energy == 1
            else:
                assert 1/energy >= F(k, 2)
    # One fixed table and two splits. A unit is admissible on either row.
    for k in range(2, 8):
        shared = [(0,)] * k
        private = [(i+1,) for i in range(k)]
        assert capacity(shared, k+1, 1, 1)[0] == 1
        assert capacity(private, k+1, 1, 1)[0] == k
        assert all(x <= y for x, y in zip((1, 0), (1, 1)))
        assert all(x <= y for x, y in zip((0, 1), (1, 1)))


def prefix(n, intervals):
    # D(k), with half-open interval indices 0 <= u < v <= n.
    scores = [F(0)]
    for k in range(1, n+1):
        scores.append(max([scores[-1]] + [scores[u] + w
                                          for u, v, w in intervals if v == k]))
    return scores


def packing():
    count = 0
    n = 24
    for kinds in product(range(6), repeat=3):
        # Unit intervals compete with longer intervals on the same list.
        jobs = [[(v-1, v, F(1 + (v + k) % 3, 3)) for v in range(1, n+1)]
                + [(v-2, v, F(1)) for v in range(2 + k % 3, n+1, 3)]
                + [(v-6, v, F(1)) for v in range(6+k, n+1, 7)] for k in kinds]
        D = [prefix(n, js) for js in jobs]
        g = [z[-1]/len(kinds)-1 for z in D]
        remaining = set(range(len(kinds)))
        left = 0
        while remaining:
            right, i = min((r, j) for j in remaining for r in range(left+1, n+1)
                           if D[j][r] - D[j][left] >= g[j])
            assert all(D[j][right] - D[j][left] <= g[j]+1 for j in remaining)
            inside = [e for e in jobs[i] if left <= e[0] and e[1] <= right]
            assert prefix(right, inside)[-1] >= g[i]-1 > 0
            left = right
            remaining.remove(i)
        count += 1
    return count


def strips():
    # The residual triples for one column have no directed two-coordinate rise.
    # Every set of them lies in the three strips through ANY one member.
    triples = tuple(product(range(2), repeat=3))
    good = 0
    for family in powers(triples):
        if any(sum(a < b for a, b in zip(x, y)) >= 2 for x, y in permutations(family, 2)):
            continue
        assert all(any(a == b for a, b in zip(x, y)) for x, y in permutations(family, 2))
        good += 1
    # Three arbitrary orders of masks, with single-hit columns. Keep the
    # largest family safe for each active mask set, test the rectangle removal.
    d = 2
    masks = tuple(range(1 << d))
    orders = list(permutations(masks))
    cases = 0
    for o1, o2 in product(orders, repeat=2):
        pos = {a: (a, o1.index(a), o2.index(a)) for a in masks}
        bins = {a: tuple(x//2 for x in pos[a]) for a in masks}

        def ahead(x, y):
            return sum(a < b for a, b in zip(x, y)) >= 2

        for active in powers(masks):
            marks = [(a, b) for a in active for b in masks if not a & b
                     and not any(ahead(pos[u], pos[a]) and (u & b).bit_count() == 1
                                 for u in active)]
            residual = set(marks)
            for box in set(bins.values()):
                pred = {a for a in active if ahead(bins[a], box)}
                cols = {b for a, b in marks if bins[a] == box}
                assert all((a & b).bit_count() != 1 for a in pred for b in cols)
                assert sum(not a & b for a in pred for b in cols) <= 2**d
                residual -= set(product(pred, cols))
            for b in masks:
                rows = [bins[u] for u, v in residual if v == b]
                assert all(any(a == c for a, c in zip(x, y))
                           for x, y in permutations(rows, 2))
            cases += 1
    return good, cases


if __name__ == "__main__":
    table_tests()
    print("cut values", cuts(), "quota families", packing(),
          "strip families and marked orders", strips())
