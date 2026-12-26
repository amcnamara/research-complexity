"""Small exhaustive checks of the transfers. Use Python 3 without -O."""
from itertools import combinations_with_replacement, permutations, product

from graphs import bits, tiny_tables


def dense(n, x, j, defect, diagonals):
    extra = {(u, v) for u in range(n+j) for v in range(n+j) if max(u, v) >= n}
    extra.update((i, i) for i in range(n+j, 2*n))
    assert len(extra) == 2*n*j + j*j + n-j
    # All partial matchings on this board extend to some full diagonal.
    assert 2*n - max(len(p & (x | extra)) for p in diagonals) == max(0, defect-j)
    return len(extra)


def sparse(n, x, j, matched, cover):
    # Two tiny networks with every input-output arc. The row and column
    # of a vertex have the same label. Old labels occupy [0,n).
    h = 5*n
    a, b, c, d = (range(i*n, (i+1)*n) for i in range(1, 5))
    extra = set(product(a, b)) | set(product(c, d))
    extra.update((i, i) for i in range(n, h))
    extra.update((i, a[i]) for i in range(n))
    extra.update((d[i], i) for i in range(n))
    extra.update((b[i], c[i]) for i in range(j))
    assert len(extra) == 4*n + 2*n*n + 2*n + j and not x & extra

    rows = sorted(set(range(n)) - {u for u, _ in matched})
    cols = sorted(set(range(n)) - {v for _, v in matched})
    delta = n-len(matched)
    k = min(j, delta)
    assert len(rows) == len(cols) == delta
    witness = set(matched)
    # Use opposite orders of the unmatched endpoints on the two sides.
    for i in range(k):
        u, v = rows[i], cols[delta-1-i]
        path = [u, a[u], b[i], c[i], d[v], v]
        witness.update(zip(path, path[1:]))
    used = {u for u, _ in witness if u >= n}
    witness.update((u, u) for u in range(n, h) if u not in used)
    assert witness <= x | extra
    assert len({u for u, _ in witness}) == len({v for _, v in witness}) == len(witness)
    assert len(witness) == h-max(0, delta-j)

    if j < delta:
        left = {u//2 for u in cover if not u % 2} | set(c) | set(d) | set(b[:j])
        right = {v//2 for v in cover if v % 2} | set(a) | set(b)
    else:
        left, right = set(range(h)), set()
    assert len(left)+len(right) == len(witness)
    assert all(u in left or v in right for u, v in x | extra)
    return len(extra)


def padding():
    cases = forcings = 0
    for n in range(1, 4):
        idx = list(product(range(n), repeat=2))
        table = tiny_tables(n, idx)
        diagonals = [set(enumerate(p)) for p in permutations(range(2*n))]
        for word in range(1 << len(idx)):
            x = {idx[i] for i in bits(word)}
            match, cover = table(word)
            matched = {idx[i] for i in match}
            defect = n-len(match)
            for j in range(n+1):
                cd = dense(n, x, j, defect, diagonals)
                cs = sparse(n, x, j, matched, cover)
                cases += 1
                # Every start that sees this input and every source span
                # that reaches it. Include truncated intervals.
                for off, h, m in [(cd, 2*n, 4*n*n), (cs, 5*n, 3*n*n+7*n)]:
                    assert len(x)+off <= m
                    for start in range(len(x)+1):
                        t = len(x)-start
                        r = 8*m-3*h-(start+off)
                        base = 132*m+10*h+len(x)+off
                        for span in range(t, n*n+1):
                            lo, hi = r-t, r+span-t
                            assert 3*m <= lo <= r <= hi <= 9*m
                            assert base+lo == 140*m+7*h == base+hi-span
                            forcings += 1
            assert (defect == 0) == all(max(0, defect-j) != 1 for j in range(n))
    print("padding comparisons per construction", cases, "translated starts and spans", forcings)


def adverse():
    tested = 0
    for width in range(1, 13):
        for o in range(1, width+1):
            for f in range(min(o, width-o+1)):
                for fixed in range(width-o-f+1):
                    for floor in range(width+1):
                        extra = 0 if floor > fixed+f else o
                        for free in range(f+1):
                            assert fixed+extra+free != floor
                            tested += 1
    print("adverse group counts", tested)


def coupling():
    pairs = tight = cuts = 0
    size = 5
    for r in range(1, 5):
        laws = list(combinations_with_replacement(range(r, -1, -1), size))
        for e in range(1, 6):
            ts = range(1, r+e+1)
            for t in ts:
                a = max(0, t-e)
                for w in range(r+1):
                    for sign in (False, True):
                        for off in (False, True):
                            c = sign if a <= w < a+e else off
                            g = w >= t or (w >= a and c)
                            assert g == (w+e*sign >= t)
                            cuts += 1
            y_tails = {y: [sum(w+e >= t for w in y) for t in ts] for y in laws}
            z_tails = {z: [sum(w >= t for w in z) for t in ts] for z in laws}
            for y, z in product(laws, repeat=2):
                k = max([0] + [p-q for p, q in zip(y_tails[y], z_tails[z], strict=True)])
                rotated = z[size-k:] + z[:size-k]
                assert sorted(rotated, reverse=True) == list(z)
                assert all(y[i]+e <= rotated[i] for i in range(k, size))
                # A cut attaining k forces at least k failed pairs.
                assert sum(w+e > v for w, v in zip(y, rotated, strict=True)) == k
                rhs = e*(size-k)-r*k
                assert sum(z)-sum(y) >= rhs
                pairs += 1
                tight += sum(z)-sum(y) == rhs
    print("cut truth table", cuts, "rotations", pairs, "tight mean bounds", tight)


if __name__ == "__main__":
    assert __debug__
    padding()
    adverse()
    coupling()
