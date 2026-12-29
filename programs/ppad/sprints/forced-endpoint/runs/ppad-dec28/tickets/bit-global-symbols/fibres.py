"""Exact integer checks for the projection and entropy inequalities."""
from check import check_cover, graph_cover, words, apart
from itertools import combinations


def partitions(total, slots, cap):
    # Positive digit multiplicities in nonincreasing order.
    if total == 0:
        yield ()
    elif slots:
        for h in range((total+slots-1)//slots, min(total, cap)+1):
            for tail in partitions(total-h, slots-1, h):
                yield (h,) + tail


def gap_bound(n, k, caps):
    # caps contains the upper bounds after deleting each used digit.
    # Assume the current list is strictly shorter than C_n(k).
    raw = (n-1)*caps[0] + caps[1]
    q = n**k
    low_dimension = q - (n-1)**k
    if raw <= low_dimension:
        return raw
    b = q*(k+1)
    a = min(b, q*k + max(0, raw-q))  # upper bound a/b on full-fibre fraction
    total = 0
    best = raw
    for j, value in enumerate(caps, 1):
        total += value
        if j >= 2:
            den = j*a + n*(j-1)*(b-a)
            best = min(best, n*b*total//den)
    return max(low_dimension, best)


def bound(n, k, maximum):
    assert n >= 3 and k >= 1
    upper = [0, 1]
    for m in range(2, maximum+1):
        # The entry at m only needs m < C_n(k), hence the same premise
        # holds for every shorter list in the recursion.
        best = 1
        for hs in partitions(m, n, m-1):
            caps = sorted(upper[m-h] for h in hs)
            best = max(best, gap_bound(n, k, caps))
        if n == 3 and m == 4:
            best = min(best, 11)
        upper.append(best)
    return upper


def small_ternary():
    domain = words(3, 3)
    boxes = [{z for z in domain if apart(d, z)} for d in domain]
    assert max(sum(box <= set.union(*p) for box in boxes)
               for p in combinations(boxes, 4)) == 11


if __name__ == "__main__":
    small_ternary()
    for k, upper, graph in [
        (7, 29, [62, 49, 41, 21, 75, 71, 48]),
        (8, 44, [62, 49, 169, 149, 75, 71, 176, 76]),
        (9, 68, [62, 305, 425, 149, 331, 71, 176, 76, 22]),
        (10, 104, [574, 817, 425, 149, 843, 71, 176, 76, 22, 19]),
    ]:
        assert all((m >> j & 1) == (graph[j] >> i & 1) and not (m >> i & 1)
                   for i, m in enumerate(graph) for j in range(k))
        check_cover(3, k, list(graph_cover(graph)), upper)
        u = bound(3, k, upper-1)
        through = next((i for i, v in enumerate(u) if v >= 3**k), upper)-1
        assert through == {7: 28, 8: 43, 9: 67, 10: 101}[k]
        print("Length, last excluded size under strict shortfall, bound, target:",
              k, through, max(u[:through+1]), 3**k)
        if through+1 < upper:
            print("First inconclusive size and bound:", through+1, u[through+1])
