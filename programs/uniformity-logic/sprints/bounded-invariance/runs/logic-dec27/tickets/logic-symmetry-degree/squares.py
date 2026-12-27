"""Controls for cut permutations, diagonal signs and row carries."""
from fractions import Fraction
from itertools import permutations, product
from math import floor


def cycles(h):
    unseen = set(h)
    out = []
    while unseen:
        a = min(unseen)
        row = []
        while a in unseen:
            row.append(a)
            unseen.remove(a)
            a = h[a]
        assert a == row[0]
        out.append(row)
    return out


def cuts(h):
    # All sets invariant under h.
    rows = cycles(h)
    return [frozenset(a for i, row in enumerate(rows) if mask >> i & 1 for a in row)
            for mask in range(1 << len(rows))]


def paths(h, marked):
    segments, loops = [], []
    for row in cycles(h):
        if not marked.intersection(row):
            loops.append(row)
            continue
        for first in marked.intersection(row):
            segment = [first]
            while h[segment[-1]] not in marked:
                segment.append(h[segment[-1]])
            segments.append(segment)
    return segments, loops


def diagonal(h, marked, d, direction):
    # signs in traversal direction must progress from negative to positive
    for i, j in enumerate(h):
        a, b = d[i]*direction, d[j]*direction
        if i in marked and a > 0:
            return False
        if j in marked:
            if a < 0:
                return False
        elif (a, b) not in ((-1, -1), (-1, 0), (0, 1), (1, 1)):
            return False
    return True


def decompose(h, v, x, y):
    """Recover squares independently from corners, rejecting omission or overlap."""
    if {v[i] for i in x} != x or {h[i] for i in y} != y:
        return None
    if any(h[v[i]] != v[h[i]] for i in range(len(h))):
        return None
    seen, signs = set(), [None]*len(h)
    for a in x & y:
        start, t, width = a, 0, None
        while True:
            i, p = start, 0
            while True:
                if i in seen:
                    return None
                signs[i] = (p > t)-(p < t)
                seen.add(i)
                p += 1
                i = h[i]
                if i in x:
                    break
            if width is not None and width != p:
                return None
            width = p
            start = v[start]
            t += 1
            if start in y:
                break
        if width != t:
            return None
    return tuple(signs) if len(seen) == len(h) else None


def exhaustive():
    counts = [0]*6
    for n in range(1, 6):
        pts = range(n)
        perms = list(permutations(pts))
        allcuts = {h: cuts(h) for h in perms}
        every = set(product((-1, 0, 1), repeat=n))
        for h, v in product(perms, repeat=2):
            if any(h[v[i]] != v[h[i]] for i in pts):
                continue
            counts[0] += 1
            for x, y in product(allcuts[v], allcuts[h]):
                counts[1] += 1
                signings = {s for s in every if diagonal(h, x, s, 1) and diagonal(v, y, s, -1)}
                counts[2] += len(every)
                counts[3] += len(signings)
                hp, hl = paths(h, x)
                vp, vl = paths(v, y)
                loopy = {i for a in hl for i in a}
                if signings:
                    assert loopy == {i for a in vl for i in a}
                    if loopy:
                        counts[4] += 1
                rebuilt = decompose(h, v, x, y)
                if rebuilt is not None:
                    counts[5] += 1
                # A residual uncut orbit precludes the digit and carry equations.
                after = signings if not loopy else set()
                assert after == ({rebuilt} if rebuilt is not None else set())
    print("pairs, cuts, signs, valid signs, cyclic survivors before carries, squares", counts)


def multipliers():
    checks = 0
    for w in range(1, 101):
        # Exhaust possible positive row sums. Allow either mode on each step.
        totals = set(range(w, 6*w+1))
        while totals:
            after = {z for s in totals for z in (2*s, s//3)
                     if z in totals and (z == 2*s or 3*z == s)}
            checks += len(totals)
            assert after < totals
            totals = after
    print("closed-row totals examined", checks)


def digits(w, height):
    alpha = Fraction(1)
    result = []
    for _ in range(height):
        p, q = (2, 1) if alpha <= 3 else (1, 3)
        beta = alpha*p/q
        assert 1 <= beta <= 6
        def carry(i):
            return p*floor(i*alpha)-q*floor(i*beta)
        result.append([(floor((i+1)*alpha)-floor(i*alpha), p, q, carry(i), carry(i+1))
                       for i in range(w)])
        alpha = beta
    return result


def local_digits(rows):
    for t, row in enumerate(rows):
        for i, (d, p, q, a, b) in enumerate(row):
            if not (1 <= d <= 6 and -1 <= a <= 2 and -1 <= b <= 2
                    and (p, q) in ((2, 1), (1, 3))):
                return False
            if i+1 < len(row) and row[i+1][1:4] != (p, q, b):
                return False
            if t+1 < len(rows) and p*d-q*rows[t+1][i][0] != b-a:
                return False
    return True

def witness():
    total = changes = 0
    for size in range(1, 43):
        rows = digits(size, size)
        assert local_digits(rows)
        total += size*size
        # Perturb a single digit, leaving both carries in place.
        if 2 <= size <= 10:
            for row in rows:
                for i, old in enumerate(row):
                    row[i] = (1+old[0] % 6, *old[1:])
                    assert not local_digits(rows)
                    row[i] = old
                    changes += 1

        # Shear horizontal cyclic rows over height periods. Use several cuts.
        for factor in (1, 2, 3):
            n = factor*size**2
            w = factor*size
            h = tuple(i//w*w+(i+1) % w for i in range(n))
            v = tuple(i+w if i+w < n else (i+size) % w for i in range(n))
            x = set(range(0, n, size))
            y = set(range(w))
            signs = decompose(h, v, x, y)
            assert signs is not None
            assert diagonal(h, x, signs, 1) and diagonal(v, y, signs, -1)
            assert decompose(h, v, x, set()) is None
            assert decompose(h, v, set(), y) is None
            assert decompose(h, v, set(), set()) is None
    print("witness digits", total, "isolated digit errors", changes)


if __name__ == "__main__":
    exhaustive()
    multipliers()
    witness()
