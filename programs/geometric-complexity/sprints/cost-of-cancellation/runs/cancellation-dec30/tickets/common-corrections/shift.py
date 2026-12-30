"""Exact tests on small complete faces and the auxiliary short intervals."""
from itertools import accumulate, combinations, product
from private import mc_three
from routing import gather, routed


def counters(x, m, q, t):
    """Return twice the early and late counts, in units of price."""
    p = list(accumulate(x, initial=0))
    queries = [q] if m is None else [min(q, p[m+1]) - x[m], max(q, p[m+1])]
    def count(intervals):
        a = gather(intervals, queries)
        return a[0] if m is None else sum(a) - 2*m*t
    return (count([(a+t, a+2*t) for a in p[:-1]]),
            count([(a-2*t, a-t) for a in p[1:]]))


def count_tests():
    tests = good = 0
    for x in product((16, 24, 32), repeat=3):
        for m in (None, 0, 1, 2):
            order = list(range(3))
            if m is not None:
                order.insert(0, order.pop(m))
            answers = list(accumulate((x[k] for k in order), initial=0))
            for q in range(-4, sum(x)+5):
                r, = routed(x, [(m, q)])
                e, l = counters(x, m, q, 1)
                for n in range(int(m is not None), 4):
                    tests += 1
                    passing = e < 2*n+1 and l > 2*n-1
                    if passing:
                        good += 1
                        assert r == answers[n]
                    if q == answers[n]:
                        assert passing
    print(tests, "counter cases,", good, "accepted")


b = 3
labels = tuple(range(3*b))
sides = (tuple(range(3, 6)), tuple(range(6, 9)))
pairs = tuple(combinations(labels, 2))
keys = labels + pairs


def pair(u, v):
    return (min(u, v), max(u, v))


def binary(i, chosen):
    s = {i} | set(chosen)
    return {**{k: 2 * int(k in s) for k in labels},
            **{e: 2 * int(set(e) <= s) for e in pairs}}


def body(matches):
    # All coordinates multiplied by two. Free fractional triangles included.
    for i, f in enumerate(matches):
        fixed = set() if f is None else {f}
        yield binary(i, set())
        for side in (0, 1):
            for t, z in mc_three():
                if not side and f is not None and t[sides[0].index(f)] != 2:
                    continue
                v = binary(i, fixed if side else sides[1])
                v.update(zip(sides[side], t))
                v.update({e: v[e[0]]*v[e[1]]//2 for e in pairs})
                v.update(zip(combinations(sides[side], 2), z))
                yield v


def dot(y, v):
    return sum(y[k]*v[k] for k in keys)


def price(p, f, lengths):
    y = dict.fromkeys(keys, 0)
    for side, S in enumerate(sides):
        for k in S[:p]:
            for j in S[p:]:
                x = 128 + 8*((k+j) % 4)
                y[k, j] = x
                for i, match in enumerate((f, None, None)):
                    order = list(S[:p])
                    if match in order:
                        order.insert(0, order.pop(order.index(match)))
                    l = lengths[j] if i == 0 else 1
                    y[i, j if order.index(k) < l else k] -= x
    return y


def components(p, f, lengths, dummy):
    parts = []
    for side, S in enumerate(sides):
        order = list(S[:p])
        if f in order:
            order.insert(0, order.pop(order.index(f)))
        for l in set(lengths[j] for j in S[p:] if j != f):
            G = [j for j in S[p:] if lengths[j] == l and j != f]
            frozen = set(order[:l]) | {j for j in S[p:] if lengths[j] < l}
            frozen |= set(sides[1]) if not side else ({f} if f is not None else set())
            choices = ([G[:j] for j in range(len(G)+1)] if not dummy else
                       [set(u) for j in range(len(G)+1) for u in combinations(G, j)])
            group = {frozenset(frozen | set(u)) for u in choices}
            for part in parts.copy():
                if part & group:
                    group.update(part)
                    parts.remove(part)
            parts.append(group)
    return parts


def check(p, f, K, y0, group):
    G = set.union(*map(set, group)) - set.intersection(*map(set, group))
    mixed = {(k, j) for S in sides for k in S[:p] for j in S[p:]}
    targets = {j for S in sides for j in S[p:]}
    erase = set(combinations(labels[b:], 2)) - mixed
    prev = None
    for chosen in group:
        v = binary(0, chosen)
        assert v in K
        y = y0.copy()
        for k in labels:
            y[k] += (1 if v[k] else -1)*(128 if k < b else 4 if k in G else 32)
        for e in erase:
            y[e] = 2 if v[e] else -2
        a = min(abs(y[k]) for k in range(b))//8
        flag = {j: a-abs(y[j]) for j in targets}
        assert {j for j in targets if flag[j] > 0} == G
        t = min(a//16, min(y[e] for e in mixed)//16,
                min(abs(y[u]) for u in labels[b:])//4,
                min(abs(u) for u in flag.values())//4)
        assert t > 0
        d = {k: y[k] if k in erase else 0 for k in keys}
        for S in sides:
            m = S.index(f) if f in S[:p] else None
            order = list(S[:p])
            if m is not None:
                order.insert(0, order.pop(m))
            n = sum(y[u] > 0 for u in order)
            for j in S[p:]:
                if j not in G:
                    continue
                assert set(order[:n]) == set(order) & chosen
                if m is not None:
                    assert n
                x = [y[k, j] for k in S[:p]]
                q = -y[0, j]
                early, late = counters(x, m, q, t)
                assert early < (2*n+1)*t and late > (2*n-1)*t
                r, = routed(x, [(m, q)])
                d[j] = y[j] + y[0, j] + r
                assert abs(d[j]) < min(flag[j], y[0]) and d[j]*y[j] > 0
        z = {k: y[k]-d[k] for k in keys}
        assert prev is None or z == prev
        prev = z
        def mismatch(u):
            return sum(abs(v[k]-u[k]) for k in labels if k not in G)
        base = max(dot(z, u) for u in K)
        tilted = max(dot(z, u) + t*mismatch(u) for u in K)
        assert tilted < base+t
        assert all(not mismatch(u) for u in K if dot(z, u) == base)
        assert base == dot(z, v)
        assert dot(d, v) == 2*sum(max(0, val) for val in d.values())
        assert max(dot(y, u) for u in K) == dot(y, v) == base + dot(d, v)


def face_tests():
    groups = words = joins = 0
    for f, p, dummy in product((None, 3, 4, 5), (1, 2), (False, True)):
        if dummy and f in sides[0][p:]:
            continue
        K = list(body((f, None, None)))
        js = tuple(j for S in sides for j in S[p:])
        options = [([int(j in sides[0] and f is not None)] if dummy else
                    [0] if j == f else range(1, p+1)) for j in js]
        for values in product(*options):
            lengths = dict(zip(js, values))
            y = price(p, f, lengths)
            for group in components(p, f, lengths, dummy):
                G = set.union(*map(set, group)) - set.intersection(*map(set, group))
                joins += all(G.intersection(S) for S in sides)
                groups += 1
                words += len(group)
                check(p, f, K, y, group)
    print(groups, "components,", words, "strict words,", joins, "two-side joins")


if __name__ == "__main__":
    count_tests()
    face_tests()
