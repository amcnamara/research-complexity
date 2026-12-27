"""Scaled finite tests of the order, grouped layout, and raw address map.

Small examples vary the substring length and prefix width separately.
This uses random access for checking the combinatorics only.
"""
from collections import Counter
from itertools import product
from math import comb

from controls import pi


def parts(v, length, k):
    return tuple((v >> (length-k-j)) & ((1 << k)-1) for j in range(length-k+1))


def order(w, k):
    """Greedy conditional expectation. Scores scaled by the common list length."""
    size = w-k+2
    count = 1 << (w+1)
    all_cases = [parts(v, w+1, k) for v in range(count)]
    unresolved = [s for s in all_cases if len(set(s)) == size]
    repeats = count-len(unresolved)
    assert (repeats << k) <= comb(size, 2)*count
    score = repeats*size + len(unresolved)*2
    ranks = {}
    while len(ranks) < 1 << k:
        delta = {v: 0 for v in range(1 << k) if v not in ranks}
        for s in unresolved:
            for v in s:
                delta[v] -= 2
            delta[s[0]] += size
            delta[s[-1]] += size
        assert sum(delta.values()) == 0
        chosen = min(delta, key=lambda v: (delta[v], v))
        assert delta[chosen] <= 0
        score += delta[chosen]
        ranks[chosen] = len(ranks)
        unresolved = [s for s in unresolved if chosen not in s]
    failures = 0
    for s in all_cases:
        left = min(range(size-1), key=lambda j: ranks[s[j]])
        right = min(range(1, size), key=lambda j: ranks[s[j]])
        failures += (left != right)
    assert size*failures <= score <= repeats*size + (count-repeats)*2
    return ranks, failures, count


def layout(d, w, k, r):
    p, m = w+r, 1 << d
    assert 1 <= k <= w and p < d
    ranks, shifts, cases = order(w, k)
    def key(chunk):
        s = parts(chunk >> r, w, k)
        pos = min(range(len(s)), key=lambda j: ranks[s[j]])
        return parts(chunk, p, k+r)[pos]
    chunks = 1 << p
    B = m // chunks
    keys = [key(h) for h in range(chunks)]
    ordering = sorted(range(chunks), key=lambda h: (keys[h], h))
    address = {h: j*B for j,h in enumerate(ordering)}
    max_group = max(Counter(keys).values())*B
    assert (max_group << (k+r)) <= (w-k+1)*m
    def physical(i):
        return address[i//B] + i%B
    bad = [i for i in range(m) if keys[i//B] != keys[pi(i,m)//B]]
    bad_set = set(bad)
    assert len(bad)*cases <= shifts*m
    assert d*len(bad) >= m-max_group
    # The comparisons per source chunk are two runs of B/2, if retained.
    kept = set()
    span = 0
    for h in range(2*chunks):
        start = h*(B//2)
        end = pi(start, m)
        for j in range(B//2):
            i = start+j
            y = end+2*j
            assert pi(i, m) == y
            assert physical(i) == physical(start)+j
            assert physical(y) == physical(end)+2*j
            assert (i in bad_set) == (start in bad_set)
            if i in bad_set:
                continue
            assert abs(physical(y)-physical(i)) < max_group
            kept.add((physical(i),physical(y)))
            span += abs(physical(y)-physical(i))+1
    assert len(kept)+len(bad) == m and span <= m*max_group
    return bad, physical, kept, shifts, cases, max_group


def tiny():
    checked = 0
    for d in (1, 2):
        m = 1 << d
        # Test the branch logic on all subsets of omitted comparisons.
        for bits in product(range(2), repeat=m):
            holes = {i for i in range(m) if bits[i]}
            both = 0
            for D in product(range(2), repeat=3*m):
                x, z, y = D[:2*m:2], D[1:2*m:2], D[2*m:]
                first = x == y
                second = all(i in holes or z[i] == y[pi(i,m)] for i in range(m))
                both += first and second
                checked += 1
            assert both == 1 << (m+len(holes))
    return checked


def raw(d, w, k, r):
    bad, physical, kept, shifts, cases, width = layout(d,w,k,r)
    m, n = 1 << d, d+3
    N = 1 << n
    b = (m//2)+1
    base = N-1-3*m
    assert base >= b
    B = m >> (w+r+1)
    # Choose a cutoff through the interior of a half chunk when possible.
    cut = 2*B + B//2
    holes = sorted(set(bad) | set(range(cut)))
    labels = {j:rank for rank,j in enumerate(sorted({i//B for i in bad}))}
    overlap = sum(i < cut for i in bad)
    # Independent symbols for all virtual lookup positions.
    virtual = list(range(b+m+len(holes)))
    def route(a, flag):
        if a < b:
            return virtual[a]
        if a < base:
            return -1
        if a == N-1:
            return -1-flag
        j = a-base
        if j >= 2*m:
            return virtual[b+j-2*m]
        i, z = divmod(j,2)
        if not z:
            return virtual[b+i]
        if i < cut:
            return virtual[b+m+i]
        if i//B in labels:
            return virtual[b+m+cut+labels[i//B]*B+i%B-overlap]
        return virtual[b+pi(i,m)]
    z = [b+pi(i,m) for i in range(m)]
    for h,i in enumerate(holes):
        z[i] = b+m+h
    pairs = [v for i in range(m) for v in [b+i,z[i]]]
    expected = list(range(b))+[-1]*(base-b)+pairs+list(range(b,b+m))
    for flag in (0,1):
        table = [route(a, flag) for a in range(N)]
        assert table == expected+[-1-flag]
    # On the shared words, all retained index comparisons line up.
    ycells = [None]*m
    zcells = [None]*m
    for i in range(m):
        ycells[physical(i)] = i
        zcells[physical(i)] = pi(i,m)
    assert all(zcells[s] == ycells[t] for s,t in kept)
    print("d, w, k, r, changes, windows, omitted, largest group, addresses",
          d, w, k, r, shifts, cases, len(bad), width, 2*N)
    return 2*N


if __name__ == "__main__":
    print("membership tests", tiny())
    samples = [(7,4,2,1), (10,6,4,2), (12,8,5,2),
               (14,10,6,2), (16,11,7,3), (18,13,8,3)]
    print("raw address tests", sum(raw(*a) for a in samples))
