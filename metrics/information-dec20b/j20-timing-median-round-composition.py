"""Adversarial histories and endpoint grids for the batch composition proof."""
from bisect import bisect_left, bisect_right
from itertools import product
from random import Random


def push_and_pop(weights):
    """Exhaust the stack abstraction, including tags hidden by later merges.

    Labels 0, 1, 2 indicate ordinary, gray and severe births. We allow a
    positive vote for any surviving tag even if no cell carries it now.
    A gray-born alert can be counted at zero cost as a gray record.
    """
    seen = {()}
    pending = [()]
    blocks = steps = 0
    worst = 0

    def suffix_cost(nodes, first):
        return sum(weights[first:len(nodes)])

    def check_group(nodes, first):
        nonlocal blocks, worst
        if first == len(nodes):
            return
        blocks += 1
        votes = sum(v for _, v in nodes[first:])
        worst = max(worst, votes-suffix_cost(nodes, first))
        # Votes at ordinary tags must be errors, gray tags pay for
        # themselves. Every frame of a severe suffix is a failed push.
        severe = next((j for j in range(first, len(nodes))
                       if nodes[j][0] == 2), len(nodes))
        assert votes <= 2*suffix_cost(nodes, severe) + sum(
            v for tag, v in nodes[first:] if tag != 2)

    while pending:
        cur = pending.pop()
        k = len(cur)
        check_group(cur, 0)
        price = weights[min(k, len(weights)-1)]
        choices = []
        if k < len(weights):
            choices.extend(cur+((tag, 0),) for tag in range(3))
        for j, (tag, votes) in enumerate(cur):
            moved = cur[:j]+((tag, votes+price),)+cur[j+1:]
            for i in range(k):
                assert sum(v for _, v in moved[i:]) <= 2*suffix_cost(moved, i)
            first = next((i for i in range(k) if
                          sum(v for _, v in moved[i:]) >= suffix_cost(moved, i)), k)
            check_group(moved, first)
            choices.append(moved[:first])
        for nxt in choices:
            steps += 1
            assert all(sum(v for _, v in nxt[i:]) < suffix_cost(nxt, i)
                       for i in range(len(nxt)))
            if nxt not in seen:
                seen.add(nxt)
                pending.append(nxt)
    return len(seen), blocks, steps, worst


def trim_test(rng, trial):
    m = 200+trial
    mass = [rng.randrange(8) for _ in range(m)]
    mass[trial] += sum(mass)//3
    acc = [0]
    for n in mass:
        acc.append(n+acc[-1])
    def measure(a, b):
        return max(0, acc[b]-acc[a])

    # Repeated endpoints and reversed inward brackets are both legal.
    records = []
    for i in range(150):
        a = rng.randrange(m)
        b = rng.randrange(a+1, m+1)
        records.append((a, b, rng.randrange(1, 6)))
    records += [(0, trial+1, 100), (trial, m, 80), (trial, trial+1, 41)]
    gap = rng.randrange(1, 50)
    counts = [0]*(m+1)
    for a, b, w in records:
        counts[a] += w
        counts[b] += w
    grid = [0]
    current = 0
    for i in range(1, m):
        current += counts[i]
        if current >= gap:
            grid.append(i)
            current = 0
    grid.append(m)
    assert (len(grid)-2)*gap <= sum(counts)
    assert all(sum(counts[a+1:b]) < gap for a, b in zip(grid, grid[1:]))
    lost = 0
    charged = [0]*m
    reverse = 0
    for a, b, w in records:
        x = grid[bisect_left(grid, a)]
        y = grid[bisect_right(grid, b)-1]
        assert x >= a and y <= b
        reverse += (x >= y)
        lost += w*(measure(a, b)-measure(x, y))
        for t in range(a, b):
            charged[t] += w*(not x <= t < y)
    assert max(charged) <= gap
    assert lost == sum(c*p for c, p in zip(charged, mass))
    assert lost <= gap*acc[-1]
    return len(records), reverse


def nested(q, w, r):
    """Reference hides a uniform terminal block under all earlier cuts."""
    blocks = list(product(range(q), repeat=r-1))
    hits = 0
    for depth in range(r-1):
        for history in product(range(q), repeat=depth):
            matches = [b for b in blocks if b[:depth] == history]
            for next_index in range(q):
                s = [b for b in matches if b[depth] == next_index]
                assert q*len(s) == len(matches)
                a = blocks.index(s[0])*w
                assert all(a <= blocks.index(b)*w < a+len(s)*w for b in s)
                hits += 1
    return hits


if __name__ == "__main__":
    for prices in [(5, 4, 3, 2), (8, 4, 2, 1), (4, 2, 1, 1, 1), (3,)*6]:
        print("stack", prices, push_and_pop(prices))
    rng = Random(9201)
    print("trimmed, empty", [sum(r) for r in zip(
        *(trim_test(rng, i) for i in range(500)))])
    print("reference children", sum(nested(q, 3, r)
          for q in range(2, 6) for r in range(1, 6)))
