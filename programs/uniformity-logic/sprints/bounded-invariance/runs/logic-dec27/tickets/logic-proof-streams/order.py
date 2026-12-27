"""Finite tests of masks, bit routing and schedule choice. No formula decisions."""
from itertools import permutations, product


def runs(side):
    left = 0
    for i in range(1, len(side)+1):
        if i == len(side) or side[i] != side[left]:
            yield side[left], left, i
            left = i


def masks(word):
    n = len(word)
    live = [set(word[:i]) & set(word[i:]) for i in range(n+1)]
    show = {(i, j): (live[i] | live[j]) & set(word[i:j])
            for i in range(n+1) for j in range(i, n+1)}
    for i, j in show:
        for k in range(i, j+1):
            assert show[i, j] == (live[i] | live[j]) & (show[i, k] | show[k, j])
    for side in product(range(2), repeat=n):
        seen = [set(), set()]
        for bit, l, r in runs(side):
            seen[bit] |= show[l, r]
        real = [{v for v, b in zip(word, side) if b == i} for i in range(2)]
        assert seen[0] & seen[1] == real[0] & real[1]


def cuts(text, steps, k):
    # A text entry gives a source step, completed name or None, and pending count.
    cost = {}
    for subset in range(1 << steps):
        done = tuple(subset >> i & 1 for i in range(steps))
        if sum(s for s, _, _ in runs(done)) > k:
            continue
        hit = [set(), set()]
        extra = 0
        for j, (i, x, pending) in enumerate(text):
            if x is not None:
                hit[done[i]].add(x)
            if j+1 < len(text) and done[i] != done[text[j+1][0]]:
                extra += pending
        cost[subset] = len(hit[0] & hit[1]) + extra
    return cost


def best(text, steps, k, check=True):
    cost = cuts(text, steps, k)
    worst = 1 + max(cost.values())
    val = {0: 0}
    for mask in cost:
        if mask:
            prev = (val.get(mask ^ (1 << i), worst)
                    for i in range(steps) if mask >> i & 1)
            val[mask] = max(cost[mask], min(prev))
    if check:
        def along(perm):
            mask = score = 0
            for i in perm:
                mask |= 1 << i
                score = max(score, cost.get(mask, worst))
            return score
        assert val[(1 << steps)-1] == min(map(along, permutations(range(steps))))
    return val[(1 << steps)-1]


def main():
    for n in range(6):
        for word in product(range(3), repeat=n):
            masks(word)
    # Within a gap only passing names can be charged by a union but absent here.
    assert set("ab") & set("ab") == {"a", "b"}
    assert cuts([(i, x, 0) for i, x in enumerate("abcab")], 5, 1)[4] == 0
    count = 0
    for routes in product(range(2), repeat=4):
        for reverse in product(range(2), repeat=2):
            for perm in permutations(range(2)):
                ids = []
                for lane in perm:
                    group = [i for i,j in enumerate(routes) if j == lane]
                    ids.extend(group[::-1] if reverse[lane] else group)
                assert sorted(ids) == list(range(4))
                text = list(zip(ids, (1, None, 1, 0), (1, 1, 2, 0)))
                for k in (1, 2):
                    best(text, 5, k)  # final step silent
                    count += 1
    # Two long disjoint halves. One contiguous region must finish one side
    # of many pairs. Two moving intervals zip together corresponding positions.
    table = []
    for g in range(2, 10):
        trace = [(i, i % g, 0) for j in range(g) for i in (j, g+j)]
        a, b = (best(trace, 2*g, k, g <= 3) for k in (1, 2))
        assert (a, b) == (g, 1)
        table.append((g, a, b))
    print("masks", sum(3**n for n in range(6)), "route checks", count)
    print("lanes, cost with 1 and 2 intervals", table)


if __name__ == "__main__":
    main()
