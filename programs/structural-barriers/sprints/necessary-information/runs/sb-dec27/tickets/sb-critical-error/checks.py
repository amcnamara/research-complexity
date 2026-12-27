"""Small binary-gate replays plus arithmetic checks. Run python3 -B checks.py."""

from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import comb, factorial


def label(word, group, q):
    bits = [word >> pos & 1 for pos in group]
    stage = next((j for j in range(len(bits)//q)
                  if not any(bits[j*q:(j+1)*q])), len(bits)//q)
    return stage, sum(bits) % 2


def compile_graph(n, order, p, q, trials):
    """Nodes zero and one are terminals. All arcs point to smaller numbers."""
    h, g = 1 << n, q*trials
    c = p*g
    assert sorted(order) == list(range(n)) and c <= n
    groups = [order[j:j+g] for j in range(0, c, g)]
    code = [tuple(label(i, group, q) for group in groups) for i in range(h)]
    buckets = defaultdict(list)
    for i, leaf in enumerate(code):
        for depth in range(p+1):
            buckets[leaf[:depth]].append(i)

    for cells in buckets.values():
        cells.sort(key=code.__getitem__)
    nodes = [0, 1]
    cost = Counter()

    def gate(tag, wire, low, high):
        assert 0 <= wire < 2*n+h and 0 <= min(low, high) <= max(low, high) < len(nodes)
        nodes.append((wire, low, high))
        cost[tag] += 1
        return len(nodes)-1

    def skip(tag, cells, continuation):
        for i in reversed(cells):
            continuation = tuple(gate(tag, 2*n+i, v, v) for v in continuation)
        return continuation

    def parity(wire, lo, hi):
        return tuple(gate("x", wire, lo[e], hi[1-e]) for e in (0, 1))

    # Build later-leaf chains backwards. Each valid sampled prefix
    # needs one pair-comparison subtree with its two possible flags.
    after = (0, 1)
    prefix_mask = sum(1 << pos for pos in order[:c])
    roots = {}

    def pairs(i, j):
        if j == n:
            return tuple(gate("target", 2*n+i, after[0], after[flag]) for flag in (0, 1))
        pos = order[j]
        left, right = pairs(i, j+1), pairs(i | (1 << pos), j+1)
        return tuple(gate("pairs", n+pos,
                          gate("pairs", pos, left[flag], left[0]),
                          gate("pairs", pos, right[0], right[flag])) for flag in (0, 1))

    def read_i(i, j):
        if j == c:
            return targets[i][1] if i in targets else rejected
        pos = order[j]
        return gate("i", n+pos, read_i(i, j+1), read_i(i | (1 << pos), j+1))

    leaves = sorted(set(code))
    for leaf in reversed(leaves):
        target_prefixes = sorted({i & prefix_mask for i in buckets[leaf]})
        targets = {i: pairs(i, c) for i in target_prefixes}
        rejected = targets[target_prefixes[0]][0]
        roots[leaf] = read_i(0, 0)
        after = skip("later", buckets[leaf], after)

    def descend(path):
        if len(path) == p:
            return roots[path]
        group = groups[len(path)]
        nxt = None
        for j in reversed(range(trials+1)):
            even, odd = path+((j, 0),), path+((j, 1),)
            # If a parity part is empty, its accumulator value cannot
            # occur upon choosing this class. Point both entries to the
            # only child without creating any empty read.
            if even not in buckets or odd not in buckets:
                dest = descend(even if even in buckets else odd)
                selected = (dest, dest)
            else:
                selected = (descend(even), skip("even", buckets[even], (descend(odd),))[0])
            if j == trials:
                nxt = selected
                continue
            cells = buckets.get(even, []) + buckets.get(odd, [])
            failure = skip("failed", cells, nxt)
            for bit in reversed(group[(j+1)*q:]):
                selected = parity(bit, selected, selected)
            for bit in reversed(group[j*q:(j+1)*q]):
                selected, failure = parity(bit, selected, failure), parity(bit, failure, failure)
            nxt = selected
        return nxt[0]

    start = descend(())
    omissions = max(len(buckets[leaf]) for leaf in leaves)-1
    assert cost["failed"] <= 2*p*h and cost["even"] <= p*h
    assert cost["x"] <= 8*g*len(leaves)
    assert cost["i"] == len(leaves)*((1 << c)-1)
    assert cost["target"] == 2*h and cost["pairs"] <= 6*h and cost["later"] <= 2*h
    assert 2+sum(cost.values()) == len(nodes)
    if 2*c <= n:
        assert len(nodes) <= (3*p+20)*h
    return nodes, start, omissions, code, prefix_mask, cost


def replay(n, order, p, q, trials):
    nodes, start, s, code, chosen, cost = compile_graph(n, order, p, q, trials)
    h = 1 << n
    # Every graph path, including wrong addresses and cleared flags.
    past, depth = {start: 0}, {start: 0}
    for v in range(start, 1, -1):
        if v in past:
            w, lo, hi = nodes[v]
            assert (past[v] >> w) & 1 == 0
            for child in (lo, hi):
                past[child] = past.get(child, 0) | past[v] | (1 << w)
                depth[child] = min(depth.get(child, h+2*n), depth[v]+1)
    mandatory, jump = [0, 0], [0, 1]
    for v, (w, lo, hi) in enumerate(nodes[2:], 2):
        mandatory.append((mandatory[lo] & mandatory[hi]) | (1 << w))
        jump.append(jump[lo] if w >= 2*n and lo == hi else v)
    assert mandatory[start] & ((1 << (2*n))-1) == (1 << (2*n))-1
    for terminal in (0, 1):
        assert depth[terminal] >= h+2*n-s

    # The only relevant table read, if any, must lead to both answers
    # after skipping ignored reads. This tests every binary table at once.
    errors = Counter()
    for data in range(h*h):
        x, i = data % h, data//h
        v = jump[start]
        while v > 1:
            wire, low, high = nodes[v]
            if wire >= 2*n:
                assert wire-2*n == i and (jump[low], jump[high]) == (0, 1)
                break
            v = jump[high if data >> wire & 1 else low]
        assert v != 1
        possible = (code[x] == code[i] and ((x ^ i) & ~chosen) == 0)
        assert (v > 1) == possible
        if x == i:
            assert v > 1
        elif v > 1:
            errors[(x ^ i).bit_count()] += 1
    assert not errors[1] and not any(d % 2 for d in errors)
    print(n, "bits", p, "groups", q, "chunk width", trials, "trials",
          len(nodes), "gates", s, "omission cap", dict(cost), "false pairs", dict(errors))
    return errors


def permutation_budget():
    n, p, g = 7, 2, 3
    c = p*g
    pairs = Counter()
    passed = Counter()
    groups = range(0, c, g)
    for order in permutations(range(n)):
        masks = [sum(1 << a for a in order[j:j+g]) for j in groups]
        for j in groups:
            for a, b in combinations(order[j:j+g], 2):
                pairs[tuple(sorted((a, b)))] += 1
        for diff in range(1, 1 << n):
            if diff >> order[-1] & 1:
                continue
            if all((diff & mask).bit_count() % 2 == 0 for mask in masks):
                passed[diff] += 1
    total = factorial(n)
    assert len(pairs) == comb(n, 2)
    assert all(a*n*(n-1) == total*p*g*(g-1) for a in pairs.values())
    for diff in range(1, 1 << n):
        d, hits = diff.bit_count(), passed[diff]
        if d == 1:
            assert hits == 0
        elif d == 2:
            assert hits*n*n <= total*p*g*g
        else:
            assert hits*n**3 <= total*c**3
    # Two differences in the same trailing positions of separate groups.
    # Both first chunks stay zero and the single global parity stays even.
    D = (1 << 2) | (1 << 5)
    assert D.bit_count() == 2 and D & 9 == 0 and passed[D] < total
    for group in ((0, 1, 2), (3, 4, 5)):
        assert label(D, group, 1) == (0, 1)
        assert label(0, group, 1) == (0, 0)
    print(total, "permutations, each fixed pair together", pairs[(0, 1)],
          "times, all", (1 << n)-1, "nonempty supports checked")


def counts(q):
    # Exact class sizes for a single group. A prescribed nonzero chunk
    # has R/2-1 even and R/2 odd possibilities. Track failure parity.
    R, T = 1 << q, q*(1 << q)
    even, odd = 1, 0
    for stage in range(T):
        remaining = T-1-stage
        if remaining:
            block = (even+odd) * R**remaining
            yield block//2, block//2
        else:
            yield even, odd
        even, odd = (even*(R//2-1)+odd*(R//2), odd*(R//2-1)+even*(R//2))
    yield even, odd


def assigned():
    # Include the first t for q=1,2,3. No h-sized object is allocated.
    for t in (2, 31, 32, 63, 64, 65, 1024, 4096, 4097, 1 << 18):
        n = 1 << (4*t)
        r = t.bit_length()-1
        assert t*2**r <= t*t < t*2**(r+1)
        if r < 6:
            assert (8+2*t)*(1+r) <= 200*t
            continue
        q = r//6
        T = q*(1 << q)
        g = q*T
        p = (t+q-1)//q
        c = p*g
        rows = list(counts(q))
        big = max(max(row) for row in rows)
        assert sum(a+b for a, b in rows) == 1 << g
        assert big*2**q <= 1 << g and p*q >= t and 2*c <= n
        assert max(a+b for a, b in rows) == 1 << (g-q)
        assert p*g*g <= t*t and c**3 <= n*t*t
        assert (3*p+20)*(1+r) <= 200*t
        print("t", t, "q", q, "depth", p, "group", g, "sample", c,
              "pair budget", p*g*g, "of", t*t)


def disjoint_supports():
    # Aiming a support at several nested intervals must not be allowed.
    # Enumerate the union of possible ranks in (7) over all offsets.
    scales = tuple(1 << j for j in range(10))
    b = 5*scales[-1]
    earlier = set()
    for d in scales:
        current = set()
        for off in range(1, d+1):
            time = b+d+off
            current.update(range(time-6*d, time-5*d))
        assert current.isdisjoint(earlier)
        earlier.update(current)
    for r in range(33):
        A = 2**(8+r)
        J = 100
        used = sum(3*(60+r+8*j)*2**(J-j) for j in range(J))
        assert used + 408 + 6*r + 48*J == (408+6*r)*2**J
        assert 6*(7*(417+6*r)+2) <= 18000*(1+r)
        assert 4096*A*2**19 == 2**31*A
    print("All offsets in", len(scales), "scales disjoint, 33 price checks")


if __name__ == "__main__":
    assert not replay(5, [0, 2, 3, 1, 4], 2, 1, 2)
    assert replay(7, [6, 0, 4, 2, 1, 3, 5], 2, 1, 3)[2]
    assert replay(9, [7, 3, 8, 4, 0, 2, 5, 1, 6], 2, 2, 2)[2]
    assert not replay(8, list(range(8)), 2, 1, 2)
    permutation_budget()
    assigned()
    disjoint_supports()
