"""One member of an OR bank. Exhaust the extremal arm charge on finite grids."""
from collections import Counter
from itertools import combinations, product


def subsets(seq):
    for k in range(len(seq)+1):
        yield from combinations(seq, k)


def antichains(h):
    for rows in subsets(range(h)):
        for cols in combinations(range(h), len(rows)):
            yield tuple(zip(rows, reversed(cols)))


def arms(h):
    pts = list(product(range(h), repeat=2))
    down = {(i, j): {(x, y) for x, y in pts if x <= i and y <= j}
            for i, j in pts}
    up = {(i, j): {(x, y) for x, y in pts if x >= i and y >= j}
          for i, j in pts}
    choices = [(set(mins), set().union(*(up[x] for x in mins)))
               for mins in antichains(h) if 1 <= len(mins) <= 2]
    count = 0
    for seq in antichains(h):
        k = len(seq)
        cost = {p: min(t, k-t-1) for t, p in enumerate(seq)}
        assert sum(cost.values()) == (k-1)**2//4
        for mins, free in choices:
            if not all(p in free for p in seq):
                continue
            for taken in subsets(seq):
                if not taken:
                    continue
                paid = free.intersection(set().union(*(down[x] for x in taken))) - mins
                assert sum(cost[p] for p in taken) <= 2*len(paid)
                count += 1
    return count


def split(h, d, w):
    tests = 0
    # Each positive coordinate has score d*(h-index), either negative
    # replacement may increase it by any integer from zero through d.
    for k in range(1, h+1):
        b = d*(2*h-k-1)
        hits = 0
        for i, j in product(range(1, h+1), repeat=2):
            for change in range(d+1):
                u = d*(h-i) + change
                v = d*(h-j)
                veto = any(u >= t and v >= b+w-t
                           for t in range(b+w+1))
                assert veto == (u+v >= b+w)
                if veto:
                    assert i+j <= k+1
                if change == 0:
                    hits += int(u+v >= b and not veto)
                tests += 1
        assert hits == k
    return tests


def threshold_grid(h, t, g):
    k = t*g
    d, w = 5, 2
    b = (2*h-k-1)*d
    starts = [i*g+1 for i in range(t)]
    terms = [((h-a)*d+w, (h-(k+1-(a+g-1)))*d+w) for a in starts]
    # All split vetoes have two product arms. Their multiplicities enter
    # only through the tested threshold t.
    def trial(u, v, pos):
        base = sum(u >= x or v >= y for x, y in terms)
        extra = t*sum(1 for z in range(b+w+1) if u >= z and v >= b+w-z)
        a = t if u+v >= b+w or (u+v >= b and pos) else base
        return int(a+extra >= t > base+extra), a-base

    checked = hits = 0
    leakage = Counter()
    for i, j in product(range(1, h+1), repeat=2):
        u, v = (h-i)*d, (h-j)*d
        vhit, _ = trial(u, v, True)
        assert vhit == (i+j == k+1)
        hits += vhit
        for step in range(-2, d+1):
            for axis in range(2):
                hit, loss = trial(u+step*(axis == 0), v+step*(axis == 1), False)
                assert not hit
                leakage[axis, step] += loss
                checked += 1
    assert hits == k
    assert max(leakage.values()) <= t*g*(g+1)//2
    return checked


def grouped_cost():
    # A group's distance sum is minimized by consecutive ranks.
    tested = 0
    for t in range(1, 5):
        for sizes in product(range(4), repeat=2*t):
            k = sum(sizes)
            cost = sum(x*(x-1)//2 for x in sizes)
            assert max(0, k-2*t)**2 <= 4*t*cost
            tested += 1
    return tested


if __name__ == "__main__":
    print("antichains, simple vetoes, assigned subsets", arms(6))
    print("threshold splits and replacements",
          sum(split(9, d, w) for d in range(1, 8) for w in range(1, d+1)))
    print("group sizes", grouped_cost())
    print("threshold trials", sum(threshold_grid(h, t, g)
          for h in range(1, 14) for t in range(1, h+1) for g in range(1, 1+h//t)))
