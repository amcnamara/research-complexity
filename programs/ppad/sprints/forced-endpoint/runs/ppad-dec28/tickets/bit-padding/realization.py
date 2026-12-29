"""Replay the finite synthetic checks in realization.md with python3 -B."""
from collections import Counter
from itertools import combinations, permutations, product

from padding import base, observe, signature


def decompose(a, d, v, rank):
    b = a - d
    assert b in (0, 1) and (v-b) % 2 == 0
    k, r = (v-b) // 2, rank-b
    q = d-k
    assert 0 <= q and 0 <= k <= 2*r <= 4*k
    return b, q, k, r


def expand(b, q, k, r):
    return q+k+b, q+k, 2*k+b, r+b


def counts(k, r):
    # BRR, BBRR, BRBR
    return (2*r-k, 0, k-r) if r <= k else (2*k-r, r-k, 0)


def normalize(h, q, k, r):
    return h-q, 2*h+3*r-2*k, 3*h+k-2*r


def matchings(h):
    for j in range(h+1):
        for rows in combinations(range(h), j):
            for cols in permutations(range(h), j):
                yield Counter(zip(rows, cols))


def pairs(h):
    # Superset test: arbitrary two directed partial matchings, no source needed.
    seen = set()
    checked = 0
    for a, d in product(list(matchings(h)), repeat=2):
        if len(a) - len(d) not in (0, 1):
            continue
        b, q, k, r = decompose(*signature(a, d))
        assert q == len(a.keys() & d.keys())
        t, u, v = counts(k, r)
        assert min(t, u, v) >= 0 and u*v == 0
        assert t+u+2*v == k and t+2*u+v == r
        i, j, l = normalize(h, q, k, r)
        assert 0 <= i <= h and 0 <= j <= 6*h and 0 <= l <= 3*h
        assert (q+i, k+2*j+3*l, r+j+2*l) == (h, 13*h, 8*h)
        seen.add((b, q, k, r))
        checked += 1
    print(f"{checked} pairs on {h}+{h} labels, {len(seen)} different tuples")


def payload(bits, cycle):
    return base(bits+1, list(zip(cycle, cycle[1:] + cycle[:1])))


def local_tables(n, supports, proposal):
    """Materialise one table per output. Cross-check all vertices against a direct map."""
    tables = []
    for bit, names in enumerate(supports):
        mask = sum(1 << i for i in names)
        table = {}
        for word in product((0, 1), repeat=len(names)):
            v = sum(x << i for x, i in zip(word, sorted(names)))
            table[v] = proposal(v) & (1 << bit)
        tables.append((mask, table))
    out = [sum(table[v & mask] for mask, table in tables) for v in range(1 << n)]
    assert all(out[v] == proposal(v) for v in range(1 << n))
    return out


def verify(ell, slots, *, b=None, old=None):
    """Layout from MSB to LSB: colour, p, 2-bit tag, x, y, w."""
    assert (b is None) != (old is None)
    width = 1 if old is None else 2
    n = 2*ell+4+width
    top = 2*ell+3
    mask = (1 << ell) - 1
    if old is None:
        m = 1
        centre = base(2, [(0, 2*b+1)])
    else:
        m, centre = old
        assert ell >= m-1
    suffix = (1 << (m-1)) - 1
    assert all(0 <= limit <= mask for limit, _ in slots)
    cycles = [None] + [payload(width, cycle) for _, cycle in slots]

    def proposal(v, side):
        w, y, x = v & 1, (v >> 1) & mask, (v >> (ell+1)) & mask
        tag, cp = (v >> (top-2)) & 3, v >> top
        if tag == 0:
            if side:
                y = w = 0
            if old is None:
                cp = centre[side][cp]
                if side:
                    x = 0
            else:
                target = centre[side][((cp >> width) << (m-1)) | (x & suffix)]
                cp = ((target >> (m-1)) << width) | (0 if side else cp % (1 << width))
                x = (target & suffix) | (0 if side else x & ~suffix)
        else:
            cp = cycles[tag][side][cp]
            if side:
                limit = slots[tag-1][0]
                prior = (y << 1) & mask
                # P uses the OLD comparison bits at every coordinate.
                w = 0 if y >> (ell-1) else 1-w
                y = ((~x & limit) | (~(x ^ limit) & prior)) & mask
        return (cp << top) | (tag << (top-2)) | (x << (ell+1)) | (y << 1) | w

    tags = {top-2, top-1}
    cp_bits = set(range(top, n))
    centre_input = {n-1} | set(range(ell+1, ell+m)) if old else set()
    names = [set() for _ in range(n)]
    names[0] = tags | {0, ell}
    for i in range(ell):
        names[1+i] = tags | {ell+1+i} | ({i} if i else set())
        names[ell+1+i] = tags | {ell+1+i} | (centre_input if i < m-1 else set())
    for i in tags:
        names[i] = {i}
    for i in cp_bits:
        names[i] = tags | cp_bits | (centre_input if i == n-1 else set())
    # S passes y through unchanged, P computes it from the preceding bit.
    s_names = names.copy()
    for i in range(ell):
        s_names[i+1] = {i+1}
    locality = 4 if old is None else m+5
    for supports in [s_names, names]:
        assert max(map(len, supports)) <= locality
    s = local_tables(n, s_names, lambda v: proposal(v, 0))
    p = local_tables(n, names, lambda v: proposal(v, 1))
    a, d, ends = observe(n, s, p)
    if old is None:
        assert s[0] >> (n-1) == b
        assert ends == {0: -1, (2*b+1) << top: 1}
    else:
        old_ends = observe(m, *centre)[2]
        assert ends == {((i >> (m-1)) << (n-1)) | ((i & suffix) << (ell+1)): sign
                        for i, sign in old_ends.items()}
    return signature(a, d)


def easy(ell, b, q, k, r):
    t, u, v = counts(k, r)
    slots = [(q, [0, 2]), (t, [0, 2, 3]), (u+v, [0, 1, 2, 3] if u else [0, 2, 1, 3])]
    assert verify(ell, slots, b=b) == expand(b, q, k, r)


def padded(m, edges):
    centre = base(m, edges)
    h = 1 << (m-1)
    a, d, _ = observe(m, *centre)
    b, q, k, r = decompose(*signature(a, d))
    i, j, l = normalize(h, q, k, r)
    slots = [(i, [0, 4]), (j, [0, 4, 1, 5]), (l, [0, 4, 1, 5, 2, 6])]
    assert verify(m+2, slots, old=(m, centre)) == expand(b, h, 13*h, 8*h)


if __name__ == "__main__":
    for h in range(1, 5):
        pairs(h)
    total = 0
    for b, q, k in product(range(2), range(4), range(4)):
        for r in range((k+1)//2, 2*k+1):
            easy(2, b, q, k, r)
            total += 1
    for b in (0, 1):
        for r in (4, 7, 14):
            easy(3, b, 7, 7, r)
            total += 1
    print(total, "locality-four realizations checked on all strings")
    controls = [
        (1, [(0, 1)]),
        (2, [(0, 1)]),
        (2, [(0, 2), (1, 3), (3, 1)]),
        (2, [(0, 2), (2, 1)]),
        (2, [(0, 1), (1, 2)]),
        (3, [(0, 4), (5, 6)]),
        (3, [(0, 1), (2, 4)]),  # mixed with cut sum 1
    ]
    for m, edges in controls:
        padded(m, edges)
    print(len(controls), "common targets checked on all strings, including mixed control")
