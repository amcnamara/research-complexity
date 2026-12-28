"""Exact finite counts, including nonuniform path multiplicities and defaults."""
from itertools import combinations, product
from math import prod

N, L, n = 8, 2, 3
p = 2*n + 2


def group_count(group, menus, R, C):
    # Slot + two bits choose any one of at most three paths to a given label.
    # The requested label is fixed per question, so each has at most six paths.
    J = len(group)
    suffix = J * (1 + 3 + p)
    extra = suffix + 2*n + 2
    slots = range(L)
    witnesses = {}
    for t in slots:
        ways = sum(prod(menus[t][x] for x in subset)
                   for subset in combinations(menus[t], R+1)
                   if any(x in group for x in subset))
        if ways:
            witnesses[t] = ways
    total = incomplete = bad_bit = 0
    proposed = dict.fromkeys(group, 0)
    for m in range(min(C, len(witnesses)) + 1):
        for dropped in combinations(witnesses, m):
            weight = prod(witnesses[t] << extra for t in dropped)
            ones = {x: sum(menus[t].get(x, 0) for t in slots if t not in dropped) << p
                    for x in group}
            ways = prod(1+ones[x] for x in group)
            total += weight * ways
            if m < len(witnesses):
                incomplete += weight * ways
            else:
                bad_bit += weight * (ways - prod(ones[x] or 1 for x in group))
            for x in group:
                proposed[x] += weight * prod(ones[y] if y < x else 1+ones[y]
                                             for y in group if x != y)
    assert sum(proposed.values()) <= total
    winners = [x for x in group if 2*proposed[x] > total]
    assert len(winners) <= 1
    complete = len(witnesses) <= C
    if complete:
        assert 4*incomplete < total and 4*bad_bit < total
        small = set().union(*(set(v) for v in menus if len(v) <= R))
        assert winners == [x for x in group if x not in small][:1]
    return complete, winners


def run():
    checked = enough = over = failures = 0
    for R, J in [(1, 3), (2, 4)]:
        groups = [range(0, J), range(J, 2*J)]
        masks = list(range(64)) + [64, 128, 192, 129, 254, 255]
        for pair in product(masks, repeat=L):
            menus = [{x: 1 + (x + t + mask) % 3 for x in range(N) if mask >> x & 1}
                     for t, mask in enumerate(pair)]
            for C in range(3):
                answers = [group_count(g, menus, R, C) for g in groups]
                covered = set().union(*(set(v) for v in menus if len(v) <= R))
                highs = set().union(*(set(xs) for _, xs in answers))
                assert len(highs) <= len(groups)
                checked += 1
                if J*sum(ok for ok, _ in answers) > L*R:
                    assert highs - covered
                    enough += 1
                else:
                    over += 1
                    failures += not (highs - covered)
    assert failures > 0
    print("instances", checked, "enough group capacity", enough,
          "outside", over, "without an exposed hole outside", failures)


if __name__ == "__main__":
    run()
