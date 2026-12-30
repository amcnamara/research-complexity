"""Exact arithmetic on an admissible instance. Divide all masses by their sum.
Check affine identities coefficientwise, and minimize each price over the box.
"""
from collections import Counter, defaultdict
from itertools import product

k = 7
m = p = 3 * k
d = m * m
N = d * (p + 1)
bits = range(m)
blocks = range(m // k)
pairs = list(product(bits, repeat=2))
cells = list(product(range(2), repeat=2))


def pricing(side, q, u, v):
    """Center in units of 1/m, derivative in units of 1."""
    fixed, free = (u, v) if side == 0 else (v, u)
    return int(fixed != q), (fixed - q) * free


def atoms():
    # Restrict characters to fixed patterns. Record free-coordinate masks,
    # ignoring the global sign, which does not affect the squared norm.
    for i, l in product(blocks, repeat=2):
        counts = Counter((a if a // k != i else None, b if b // k != l else None)
                         for a, b in pairs)
        assert counts[None, None] == k*k
        assert Counter(counts.values()) == {k*k: 1, k: 2*(m-k), 1: (m-k)**2}
    # Split a cell using three other bits. Include arbitrary binary decisions
    # on those bits, plus an interior split varying with the three bits.
    for side, q, mask in product(range(2), range(2), range(257)):
        center = responsive = l2 = 0
        for u, v in cells:
            w, slope = pricing(side, q, u, v)
            for r in range(8):
                z = 7 * ((mask >> r) & 1) if mask < 256 else r
                for slack in (z, 7 - z):
                    center += w * slack
                    if slope:
                        responsive += w * slack
                        l2 += slack * slack
        assert center * 2 == 32 * 7
        assert responsive * 4 == 32 * 7
        assert 4 * l2 <= 32 * 7**2  # Cauchy costs a factor 2 on squared sum


def tables(j, side, q, mode):
    def pat(bank, block, r):
        if mode != "cycle" and bank == side:
            w = q[block*k:(block+1)*k]
            if mode == "near" and j == block == r == 0:
                return (1-w[0],) + w[1:]
            return w
        return (r % 2, r // 2) + tuple(((1+r+j+bank)*(a+1)+block) % 5 < 2
                                       for a in range(2, k))

    # Three equally weighted edges per block pair, with a twist at (2,2).
    # In cycle mode both codes are injective. Every untwisted edge enforces
    # equal states and a path of three such edges contradicts the twisted one.
    tab = {}
    for i, l in product(blocks, repeat=2):
        tab[i, l] = [(pat(0, i, r), pat(1, l, (r + (i == l == 2)) % 3))
                     for r in range(3)]
    for i, l in tab:
        assert Counter(x for x, _ in tab[i, l]) == Counter(x for x, _ in tab[i, 0])
        assert Counter(y for _, y in tab[i, l]) == Counter(y for _, y in tab[0, l])
    if mode == "cycle":
        assert all(len(set(pat(bank, i, r) for r in range(3))) == 3
                   for bank, i in product(range(2), blocks))
        assert not any(all((a[2+l] - a[i]) % 3 == (i == l == 1)
                           for i, l in product(range(2), repeat=2))
                       for a in product(range(3), repeat=4))
    return tab


def active(test, mode):
    # All labels have positive unequal mass. Compute the objective from
    # singles and mixed coordinates separately from the price evaluation.
    loss = paid = reduced = 0
    target, slope = Counter(), Counter()
    for j, (side, q) in enumerate(test):
        tab = tables(j, side, q, mode)
        unit = j + 1
        x = [unit * sum(u[a % k] for u, _ in tab[a // k, 0]) for a in bits]
        y = [unit * sum(v[b % k] for _, v in tab[0, b // k]) for b in bits]
        loss += sum(3*unit*t + (1-2*t)*z for t, z in zip(q, (x, y)[side]))
        old = Counter()
        for a, b in pairs:
            i, l = a // k, b // k
            xy = [(u[a % k], v[b % k]) for u, v in tab[i, l]]
            target[a, b] += unit * sum(u*v for u, v in xy)
            target[a, b] -= q[a]*y[b] if side == 0 else q[b]*x[a]
            t = q[(a, b)[side]]
            for u, v in cells:
                mass = unit * xy.count((u, v))
                z = (a*b + j + u + 3*v) % (mass+1)
                w, g = pricing(side, t, u, v)
                assert 2*N*w >= m*abs(g) and (w == 0 or 2*N*w > m*abs(g))
                for f in (z, mass-z):
                    paid += w*f
                    slope[a, b] += g*f
                    if u or v:
                        reduced += w*f
                if not (u or v):
                    assert g == 0
                    for r, uv in enumerate(xy):
                        if uv == (0, 0):
                            old[i, l, r] += w
        reduced += unit * sum(old.values())
    assert m * loss == paid == reduced and target == slope
    assert (loss == 0) == (mode == "tie")
    if not loss:
        assert all(s == 0 for s in slope.values())
    else:
        assert 2*N*loss > sum(map(abs, slope.values()))

def guard(test, lam):
    # Work in units of 1/N at the center. Repeated bounds share one price.
    sel = [(j*17+2) % (lam+1) for j in range(p)]
    sq = lam - sum(sel) + p*(p-1)*(lam//2)
    assert sq >= lam
    expected = sq
    target = Counter()
    slack, constant, grad = {}, Counter(), defaultdict(Counter)

    def add(key, f, w, pair=None, g=0):
        assert slack.setdefault(key, f) == f >= 0
        constant[key] += w
        if g:
            grad[key][pair] += g

    def raw(key, y, ab, c):
        add(key, y, 1, ab, c)
        add(("upper", key), lam-y, 1)

    add("square", sq-lam, N)
    for a, b in pairs:
        value = (a + b*7) % (lam+1)
        raw(("mixed", a, b), value, (a, b), 1)
        target[a, b] = value
    for j, (side, q) in enumerate(test):
        for a, bit in enumerate(q):
            fixed = (3*a + j) % (sel[j]+1)
            expected += bit*sel[j] + (1-2*bit)*fixed
            add(("gap" if bit else "lower", j, a),
                sel[j]-fixed if bit else fixed, N)
            free = (5*a + j*2) % (sel[j]+1)
            for b, other in enumerate(q):
                ab = (b, a) if side == 0 else (a, b)
                raw(("other", j, a), free, ab, -other)
                target[ab] -= other * free
    assert sum(constant[i]*v for i, v in slack.items()) == expected*N
    coeff = Counter()
    for i, v in slack.items():
        assert 2*constant[i] > sum(map(abs, grad[i].values()))
        for ab, g in grad[i].items():
            coeff[ab] += g*v
    assert coeff == target
    assert 2*N*expected - sum(map(abs, coeff.values())) >= lam*N
    assert lam or not any(slack.values())


if __name__ == "__main__":
    atoms()
    for case in range(6):
        test = [(case % 2 if case < 4 else (case+j) % 2,
                 tuple(case // 2 if case < 4 else int((a*7+case+j) % 11 < 6)
                       for a in bits)) for j in range(p)]
        for mode in ("cycle", "tie", "near"):
            active(test, mode)
        for weight in (0, 84):
            guard(test, weight)
    print("k=7 m=p=21 | 9 masks, 1028 section cases, 18 active and 12 guard checks")
