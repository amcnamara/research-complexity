"""One edited slot, with explicit cap, reflected copy, wiring and preferred traces."""

from math import lcm

from blocks import (conjugator, data, frame, inv, mul, pairs, perm, power,
                    propagate, reverse, route, trace)


def transitive(top):
    gens = set(top)
    orbit = {0}
    queue = [0]
    for i in queue:
        for g in gens:
            if g[i] not in orbit:
                queue.append(g[i])
                orbit.add(g[i])
    return len(orbit) == len(top[0])


def joined(parts):
    top, joins, word = [], [], []
    for labels, braid in parts:
        n = len(top)
        if n:
            assert top[-2:] == labels[:2]
            joins.extend((n, n+1))
            labels = [labels[1], labels[0]] + labels[2:]
        top.extend(labels)
        word.extend(i+n if i > 0 else i-n for i in braid)
    return top, joins + word


def cap(x, vs):
    """k connected torus caps, relabeled later to match at their last port."""
    k = len(x)
    s = perm(k)
    comb = [2, 3, 4, 5, 3, 4]
    braid = comb + [1, 2] * 5 + reverse(comb)
    parts = []
    assert len(vs) <= k
    for v in vs + [perm(k)] * (k-len(vs)):
        labels = [frame(x, s), frame(x, mul(v, s))]
        s = mul(power(v, 2), s)
        labels.append(frame(x, s))
        parts.append((pairs(*labels), braid))
    return joined(parts)


def old_cap(k):
    m = (k-1) // 4
    edges = [(i, i+1) for i in range(2, 4*m+1, 2)]
    x = perm(k, *edges)
    sets = [(edges[2*i], edges[2*i+1], 1) for i in range(m)]
    for spare in range(4*m+2, k+1):
        sets.extend([(edges[0], edges[1], spare)] * 2)
    vs = [mul(inv(perm(k, (a[0], b[0], o))), perm(k, a, b)) for a, b, o in sets]
    return cap(x, vs)


def fold(n, w, t):
    # The disjoint fourth generator makes the edited positive slot maximal.
    return reverse(w) + [-2, 4] + [2]*(1+t) + [-4] + w + list(range(1, n))


def mirror(n, braid):
    return [i-n if i > 0 else i+n for i in braid]


def check(k, r, P):
    v, w, _ = route(k, r, P)
    n = len(v)
    u = propagate(v, w)
    assert transitive(u)
    # Reflection reverses the order and inverts the geometric labels.
    reflected = [inv(a) for a in reversed(u)]
    q = P % (2*lcm(4, r))
    fixed = mirror(n, fold(n, w, q))
    left = reflected[0]
    cap_top, cap_word = cap(left, [b for _, b in data["factors"](left)])
    g = conjugator(cap_top[-2], left)
    cap_top = [frame(a, g) for a in cap_top]
    assert trace(reflected, fixed) is not None
    new_top, word = joined([(cap_top, cap_word), (reflected, fixed), (u, fold(n, w, P))])
    old_top, old_word = old_cap(k)
    constant = pairs(*([old_top[-2]]*(n//2)))
    old_top, before = joined([(old_top, old_word), (constant, fixed),
                              (constant, fold(n, w, 0))])
    pos = len(before) - (len(w) + n + 1)
    assert before[pos] == len(old_top)-n+2
    assert word == before[:pos] + [before[pos]] * P + before[pos:]
    assert len(new_top) == len(old_top) == 6*k+2*n <= 22*k
    assert len(before) <= 601000*k*k
    assert len(word) == len(before)+P
    assert transitive(old_top) and transitive(new_top)
    for top, braid in ((old_top, before), (old_top, word), (new_top, word)):
        result = trace(top, braid)
        assert result is not None
        assert mul(top[0], power(result[3], 15)) == perm(k)
    # A noncyclic coloring on the edited factor cannot close on the source unknot.
    assert trace(new_top, before) is None
    return n, q, len(before), len(word)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    for case in [(5, 3, 20), (6, 4, 60), (7, 7, 120),
                 (9, 9, 840), (10, 8, 2520), (11, 11, 5040)]:
        print("k, r, P, ports of L, mirror slot increment, old, new:",
              *case, *check(*case), flush=True)
