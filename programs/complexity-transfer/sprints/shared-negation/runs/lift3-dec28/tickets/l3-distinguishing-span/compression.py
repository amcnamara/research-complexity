"""Finite structural replay for the live-residue projection and omission rule."""

from itertools import combinations, product


def span(xs):
    out = {0}
    for x in xs:
        out |= {x ^ y for y in out}
    return out


def project(xs):
    # Output U as columns and V as row masks.
    if len(xs) == 1:
        x, = xs
        return [x], [x & -x]
    l = len(xs)//2
    u, v = project(xs[:l])
    z, w = project([erase(u, v, x) for x in xs[l:]])
    return u+z, v+[a ^ combine(v, coords(u, a)) for a in w]


def combine(xs, bits):
    out = 0
    for i, x in enumerate(xs):
        if bits >> i & 1:
            out ^= x
    return out


def coords(v, x):
    return sum(((a & x).bit_count() % 2) << i for i, a in enumerate(v))


def erase(u, v, x):
    return x ^ combine(u, coords(v, x))


def matrices():
    count = 0
    for xs in product(range(8), repeat=4):
        u, v = project(xs)
        basis = span(xs)
        assert span(u) == basis
        assert len({coords(v, x) for x in basis}) == len(basis)
        for x in range(8):
            assert (erase(u, v, x) == 0) == (x in basis)
            count += 1
    return count


def tree(n, k):
    bins = [tuple(range(i, n, k)) for i in range(k)]
    root = frozenset(range(n))
    splits, parent = {}, {}
    while len(bins) < n:
        w = max(bins, key=len)
        bins.remove(w)
        a, b = w[::2], w[1::2]
        for other in combinations(bins, k-1):
            parts = [frozenset(z) for z in (*other, a, b)]
            s = frozenset.union(*parts)
            assert s not in splits
            splits[s] = parts
            for q in parts:
                parent.setdefault(s-q, (s, q))
        bins.extend([a, b])
    return root, splits, parent


def audit(n, k):
    root, splits, parent = tree(n, k)
    total = matches = 0
    for bits in range(1 << n):
        enabled = {i for i in root if bits >> i & 1}
        size = len(enabled)
        for anchor in range(max(0, size-k), size+1):
            mask = {i: ((i*i*5 + 3*i + 17*n + bits//11) % 31) for i in root}
            mark = (bits*7+anchor*3) % 32
            answer = mark in span(mask[i] for i in enabled)
            data = {}
            for s in sorted([root, *parent], key=len, reverse=True):
                live = {}
                for t in range(len(s)+1):
                    if len(enabled-s)+t >= anchor and len(enabled & s) >= t:
                        assert t % (k+1) not in live
                        live[t % (k+1)] = t
                t = anchor-len(enabled-s)
                if t < 0:
                    continue
                assert live[t % (k+1)] == t
                if s == root:
                    data[s] = (mask, mark)
                else:
                    p, q = parent[s]
                    guards = [(b, j) for b in live.values() if b % (k+1) == t % (k+1)
                              for j in range(len(q)+1)
                              if len(enabled-p)+b+j >= anchor and len(q & enabled) >= j]
                    assert guards == [(t, len(q & enabled))]
                    old, rhs = data[p]
                    u, v = project([old[i] if i in enabled else 0 for i in q])
                    rows = {i: erase(u, v, old[i]) for i in s}
                    target = erase(u, v, rhs)
                    _, h = project([*rows.values(), target])
                    data[s] = ({i: coords(h, x) for i, x in rows.items()}, coords(h, target))
                cur, rhs = data[s]
                assert (rhs in span(cur[i] for i in s & enabled)) == answer
                matches += 1
            # Arbitrary unmatched child bits. Try both extremes.
            for garbage in (0, 1):
                values = {}
                for s in sorted(data, key=len):
                    t = anchor-len(enabled-s)
                    if s not in splits:
                        cur, rhs = data[s]
                        val = rhs in span(cur[i] for i in s & enabled)
                    else:
                        score = 0
                        for q in splits[s]:
                            r = len(q & enabled)
                            score += max([0]+[j+1 for j in range(min(t,r)+1)
                                             if t-j <= len(s-q)
                                             and (values[s-q] if j == r else garbage)])
                        val = score >= t+k+1
                    values[s] = val
                    if not answer or size == anchor:
                        assert val == answer
                total += 1
            for i in root:
                if (size == anchor and answer) or (size == anchor+1 and not answer):
                    h = enabled-{i}
                    val = len(h) > anchor or (
                        len(h) == anchor and mark in span(mask[j] for j in h))
                    assert val == (i not in enabled)
    return total, matches


if __name__ == "__main__":
    print(matrices(), "projection tests")
    for width in (1, 2, 3, 4):
        print(width, "surplus, roots and matched nodes", audit(7, width))
