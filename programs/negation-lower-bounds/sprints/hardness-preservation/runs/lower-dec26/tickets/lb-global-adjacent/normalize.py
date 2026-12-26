"""Test the matched additions and the availability of unused roles."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def path(s, r):
    out = set()
    for i in range(s):
        for j, k in combinations(range(r), 2):
            out.add((i*r+j, i*r+k))
        if i+1 < s:
            out.update((i*r+j, (i+1)*r+j) for j in range(r))
    return out


def matched(s, r, pairs, add):
    n = pairs*s*r
    src = set().union(*({(u+i*s*r, v+i*s*r) for u, v in path(s, r)}
                        for i in range(pairs)))
    before = [0]*n
    after = [0]*n
    for u, v in src:
        before[u] += 1
        before[v] += 1
    for u, v in src | add:
        after[u] += 1
        after[v] += 1
    assert not src & add
    assert set(before) == {r, r+1} and set(after) <= {r, r+1}
    assert after.count(r+1)-before.count(r+1) == 2*len(add)
    assert len({v for e in add for v in e}) == 2*len(add)
    if pairs == 2:
        assert src | add == path(2*s, r)
    if pairs == 1 and len(add) == r:
        # A rotation moves the absent link in the source to any cycle link.
        for j in range(s):
            def turn(u):
                return (u+j*r) % n
            rotated = {tuple(sorted([turn(u), turn(v)])) for u, v in src}
            assert rotated < src | add
            assert len((src | add)-rotated) == r


def roles(m):
    # The first u positions are closures, then j ordered joins,
    # then individual unchanged paths. Fix images of up to two sources.
    count = Counter()
    for u in range(1, m-1):
        for j in range(1, (m-u)//2 + 1):
            joins = [(u+2*l, u+2*l+1) for l in range(j)]
            for k in range(3):
                # Source symmetry lets us take the first k in order.
                completions = {}
                for p in permutations(range(m)):
                    closures, bridge = completions.setdefault(p[:k], (set(), set()))
                    closures.update(p[k:][i] for i in range(m-k) if p[k:][i] < u)
                    q = {v: i for i, v in enumerate(p)}
                    bridge.update(tuple(sorted([q[a], q[b]])) for a, b in joins
                                  if min(q[a], q[b]) >= k)
                for old, (closures, bridge) in completions.items():
                    assert closures == set(range(u))-set(old)
                    if any(a not in old and b not in old for a, b in joins):
                        assert bridge == set(combinations(range(k, m), 2))
                        count['free_join'] += 1
                    else:
                        assert not bridge
                    count['states'] += 1
    return count


if __name__ == "__main__":
    graphs = 0
    for n, degree in product(range(4, 14), range(1, 7)):
        for length in range(1, degree+1):
            matched(n, degree, 1, {(i, (n-1)*degree+i) for i in range(length)})
            graphs += 1
        matched(n, degree, 2, {((n-1)*degree+i, n*degree+i)
                                for i in range(degree)})
        graphs += 1
    print("product checks", graphs)
    print("assignment checks", sum((roles(m) for m in range(3, 8)), Counter()))
