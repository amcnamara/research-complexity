"""Named physical positions for the one-path test in shared.md, in doubled units."""
from itertools import product
from fractions import Fraction as F
from deletion import rank, parameters

d, m, t, U = 2, 2, 2, 3
path = (1, 2)
bits, stages, readings = range(d), range(t), range(m+1)
masks = range(1 << d)
K = 2*d + 2*U + 1
R = (d+U+1)**2
length = 4*(d*K + R)


def bit(a, i):
    return (a >> i) & 1


def gap(mask, x, y, u, j):
    q = (mask & x).bit_count()-u
    return 2*q*q if j == m else q*(q+1-2*bit(y, j))


def wt(h, j, g, k):
    a = (m+1)*(h-g) + j-k
    return 0 if a < 0 else 3**a


def cost(h, j, g, p):
    raw = sum(wt(h, j, g, k) for k in range(m))*(1-2*p)
    raw += 4*wt(h, j, g, m)*(1-p)
    return length*abs(raw)


def reading(h, A, j):
    row = {}
    dev = A != path[h]
    c = 0
    reserve = 0
    for k in readings:
        a = wt(h, j, h, k)
        c += (2 if k == m else 1)*a
        reserve += 2*R*a
        row["own", h, k] = a
        row["repair", h, k, dev] = a
        for g in range(h):
            row["prior", g, k] = wt(h, j, g, k)
    debit = d*K*c + reserve
    for g in range(h):
        for i in bits:
            w = cost(h, j, g, bit(path[g], i))
            row["marked", g, i] = w - (debit if dev else 0)
            row["rest", g, i] = w
    if dev:
        later = -debit
        for i in bits:
            p = bit(A, i)
            w = cost(h, j, h, p)
            if p != bit(path[h], i):
                later += w
            row["same", h, i, p] = w-K*c
            row["before", h, i, p] = w
            row["refund", h, i, p] = K*c
            for l in bits:
                row["data", i, p, l, bit(A, l)] = c
            row["mask", i, p] = c
            row["register", i, p, h] = 2*c
            for k in range(m):
                row["payload", i, p, k] = wt(h, j, h, k)
            row["square", i, p] = 2*wt(h, j, h, m)
        row["later", h] = later
    else:
        for i in bits:
            w = cost(h, j, h, bit(A, i))
            row["local", h, i] = w-reserve
            row["others", h, i] = w
    assert min(row.values()) >= 0
    return row


def column(B, x, y, u):
    f = {}
    differences = [(g, i) for g in stages for i in bits if bit(B[g] ^ path[g], i)]
    first = differences[0] if differences else (t, 0)
    ell = first[0]
    C = B[ell] if ell < t else 0
    for g in stages:
        for k in readings:
            base = gap(B[g], x, y, u[g], k)
            prev = gap(path[g], x, y, u[g], k)
            f["own", g, k] = base
            f["prior", g, k] = prev
            f["repair", g, k, False] = (B[g] != path[g])*(2*R+prev-base)
            f["repair", g, k, True] = (ell != g)*(2*R+gap(C, x, y, u[g], k)-base)
        f["later", g] = int(ell > g)
        local = True
        for i in bits:
            if (g, i) in differences:
                f["marked" if (g, i) == first else "rest", g, i] = 1
                f["local" if local else "others", g, i] = 1
                local = False
            if ell <= g:
                f["same" if ell == g else "before", g, i, 1-bit(B[g], i)] = 1
            if ell != g:
                f["refund", g, i, bit(C, i)] = 1
    for i in bits:
        p = 1-bit(C, i)
        s = (2*p-1)*bit(x, i)
        for l in bits:
            for val in (0, 1):
                f["data", i, p, l, val] = 1+s*val*bit(x, l)
        f["mask", i, p] = d+s*(C & x).bit_count()
        for g in stages:
            f["register", i, p, g] = U-s*u[g]
        for k in range(m):
            f["payload", i, p, k] = 1+s*(1-2*bit(y, k))
        f["square", i, p] = 1
    assert min(f.values()) >= 0
    return f


def cells():
    rows = {(h, A, j): reading(h, A, j) for h, A, j in product(stages, masks, readings)}
    count = 0
    keys = set().union(*rows.values())
    assert len(keys) <= 4*t*(m+1)+10*t*d+t+2*d*(2*d+t+m+2)
    for B in product(masks, repeat=t):
        for x, y, u in product(masks, range(1 << m), product(range(U+1), repeat=t)):
            z = column(B, x, y, u)
            for (h, A, j), row in rows.items():
                direct = 0
                for g, a in enumerate(path[:h]+(A,)):
                    direct += sum(cost(h, j, g, bit(a, i))
                                  for i in bits if bit(a ^ B[g], i))
                    direct += sum(wt(h, j, g, k)*gap(a, x, y, u[g], k) for k in readings)
                assert direct == sum(v*z.get(k, 0) for k, v in row.items())
                count += 1
    print(count, "crossed readings,", len(keys), "named positions")


def uses():
    scale = 10**9
    choices = list(product(masks, repeat=t))
    count = 0
    for h, j, B, x in product(stages, range(m), choices, masks):
        if B[:h] != path[:h] or B[h] & x:
            continue
        V = B[h]
        end = reading(h, V, j)
        u = [(B[g] & x).bit_count() if g < h else int(g == h) for g in stages]
        loser = column(B, x, 1 << j, u)
        wins = [column(B, w, 0, [(a & w).bit_count() for a in B]) for w in masks]
        pos = {k: F(loser.get(k, 0), 1+scale)
               + F(scale*sum(win.get(k, 0) for win in wins), (1+scale)*len(wins))
               for k in end}
        key = ("own", h, j)
        assert (1+scale)*pos[key]*end[key] == 2
        assert (1+scale)*sum(v*pos[k] for k, v in end.items()) == 2
        for A in masks:
            if (A & x).bit_count() != 1:
                continue
            start = reading(h, A, j)
            assert start[key] == end[key] == 1
            assert sum(v*loser.get(k, 0) for k, v in start.items()) >= 2
            # Raw contribution of the extra target copy plus the unscaled box.
            paid = sum(cost(h, j, h, bit(A, i)) for i in bits if bit(A ^ V, i))
            paid += F(scale, len(wins))*sum(v*w.get(k, 0)
                                           for w in wins for k, v in start.items())
            actual = F(1+scale)*sum(cost(h, j, h, bit(A, i))
                                     for i in bits if bit(A ^ V, i))
            actual += F(scale, len(wins))*sum(
                wt(h, j, h, k)*gap(A, w, 0, (V & w).bit_count(), k)
                for w in masks for k in readings)
            assert paid == actual
            count += 1
    print(count, "padded marked comparisons")


def tagged_pairs():
    # Use a separate small register experiment to test the long orders.
    data, tags, stages_count, payload = 8, 3, 2, 4
    mcount = data-tags
    hist = set()
    for i in range(mcount):
        for suffix in range(1 << data):
            if suffix >> mcount != i or bit(suffix, i):
                continue
            start = suffix | (1 << i)
            assert start not in hist and suffix not in hist
            hist.update((start, suffix))
    assert len(hist) == mcount*(1 << mcount)
    mult = payload*(1 << (mcount-1))
    nrows = mcount*stages_count
    test = [[int(i == k) for k in range(nrows) for _ in range(mult)] for i in range(nrows)]
    assert parameters(test) == (mult, 1, 1)
    assert rank(test) == nrows
    print(len(test[0]), "one-bit switches,", nrows, "active recipients")


if __name__ == "__main__":
    cells()
    uses()
    tagged_pairs()
