"""Exact stress cases for the cycle restriction. No rank optimization."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

PIN = -1


def key(*v):
    return tuple(sorted(v))


def padded(t, r):
    """r(r-1) times mean clique edges, filling from labels 2r through 3r-1."""
    q = r - len(t)
    for u, v in combinations(t, 2):
        yield (u, v), r*(r-1)
    for u in t:
        for j in range(2*r, 3*r):
            yield (u, j), q*(r-1)
    for i, j in combinations(range(2*r, 3*r), 2):
        yield (i, j), q*(q-1)


def edges(weights, r):
    out = defaultdict(int)
    for t, w in weights.items():
        for e, value in padded(t, r):
            out[e] += value*w
    return {e: x for e, x in out.items() if x}


def bundle(e, variables):
    i, j = e
    terms = Counter([e, (PIN,), key(PIN, i), key(PIN, j), key(PIN, *e)])
    for a in variables:
        if a not in e:
            terms[key(*e, a)] += 2
    return terms


def signed(e, a):
    i, j = e
    b = Counter([key(PIN, *e), (PIN,)])
    b.subtract([key(PIN, i), key(PIN, j)])
    if a in e:
        b[e] += 1
        return b
    ans = Counter({key(*e, a): 2, e: -1})
    ans.subtract(b)
    return ans


def exercise_cycle(m):
    """No zero extension or decoding search. Pack both fields as integers."""
    r = max(3, (m+2)//2)
    order = [key(i, (i+1) % m) for i in range(m)]
    v = range(m)
    width = (8*r**3).bit_length()
    shifts = [1 << ((2*i+1)*width) for i in v]
    scales = [s * ((1 << width)+1) for s in shifts]
    weights = Counter({(PIN,): 3, (): -1})
    pos = Counter(edges({(PIN,): 3}, r))
    neg = edges({(): 1}, r)
    for e, s in zip(order, scales):
        terms = bundle(e, v)
        weights.update({t: c*s for t, c in terms.items()})
        for f, c in edges(terms, r).items():
            assert 0 < c < 1 << width
            assert pos[f] & (c*s) == 0
            pos[f] |= c*s
    value = edges(weights, r)
    assert (2*m+1)*width <= comb(3*r, 2)**2  # lower bound d^2 <= dJ
    assert all(pos[e] - neg.get(e, 0) == value.get(e, 0) >= 0 for e in pos.keys() | neg)
    for a in v:
        w = weights.copy()
        w[()] = 0
        for t in v:
            change = signed(order[(a+t) % m], a)
            w.subtract({mask: c*(-1)**t for mask, c in change.items()})
        assert min(w.values()) >= 0
        assert edges(w, r) == value
    return m


def network(m, h, bits):
    # Subdivide the ring. Each segment has one long path and h short paths.
    live, circuit, colors = set(), [], {}
    new = m
    shade = 1
    for j in range(m):
        b = bits[j*h:(j+1)*h]
        end = (j+1) % m
        colors[j] = shade
        length = h + int(h % 2 == 0)
        path = [j, *range(new, new+length-1), end]
        new += length-1
        link = list(zip(path, path[1:]))
        for q, e in enumerate(link):
            if q == h or b[q]:
                live.add(key(*e))
        if all(b):
            circuit.extend(key(*e) for e in link)
            shade *= -1
        # Color the active prefix from the left, other pieces from the right.
        for q in range(1, length):
            colors[path[q]] = (-1)**q * colors[j]
        if not all(b):
            for q in range(b.index(0)+1, length):
                colors[path[q]] = (-1)**(length-q) * shade
        for q, bit in enumerate(b):
            colors[new] = -shade
            if not bit:
                live.add(key(j, new))
                if q == b.index(0):
                    circuit.extend((key(j, new), key(new, end)))
            live.add(key(new, end))
            new += 1
    gip = sum(all(bits[j*h:(j+1)*h]) for j in range(m)) % 2
    assert (shade == -1) == bool(gip) == bool(len(circuit) % 2)
    assert len(set(circuit)) == len(circuit) and set(circuit) <= live
    if not gip:
        assert all(colors[i] == -colors[j] for i, j in live)
        chosen = {PIN} | {i for i, s in colors.items() if s > 0}
        assert all(len(chosen.intersection(t)) in (1, 2)
                   for e in live for t in bundle(e, range(new)))
    return gip, live, circuit, colors


def payments(m, h):
    samples = [network(m, h, u) for u in product(range(2), repeat=m*h)]
    yes = [(g, c) for f, g, c, _ in samples if f]
    no = [(g, z) for f, g, _, z in samples if not f]
    for row, c in yes:
        for col, z in no:
            s = 0
            for q, e in enumerate(c):
                i, j = e
                v = (z[i]+z[j])//2
                if v:
                    assert e in row - col
                s += (-1)**q * v
            assert s == 1
    return len(yes), len(no), len(yes)*len(no)


def shifts():
    count = 0
    for a, b in ((1, 1), (2, 2), (6, 2), (2**81-2, 2**77+2)):
        for u, v in product((-1, 0, 1), repeat=2):
            scale = 1 if a == 1 else 2
            for eps in (Q(1, 2**257), Q(1, 4), Q(1), Q(scale**2)):
                # Split a*b - eps*u*v into two supported products.
                terms = [(a+s*scale*u)*(b-s*eps*v/scale)/2 for s in (-1, 1)]
                assert min(terms) >= 0 and sum(terms) == a*b-eps*u*v
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print("Packed odd cycles, anchor cases", sum(exercise_cycle(m) for m in range(3, 16, 2)))
    for h in (2, 3):
        print("Rows, columns, payments at m=3, h=", h, payments(3, h))
    print("Scaled rectangle splits", shifts())
