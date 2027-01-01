"""Exact arithmetic checks of the weight-disagreement construction. No rank search."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from random import Random


def circle(m, t):
    z = t % m
    return min(z, m-z)


def square(t):
    return t*t - t % 2


def cutoff(k):
    return 8 + (4*k+4)//5


def folded(a, c, lo, hi):
    assert lo <= a <= hi and lo <= c <= hi
    a, c, width = a-lo, c-lo, hi-lo
    price = 0
    while width > 1:
        z = width//2
        price += 4*(max(0, a-z)*max(0, z-c) + max(0, z-a)*max(0, c-z))
        a, c, width = abs(a-z), abs(c-z), (width+1)//2
    assert a in (0, 1) and c in (0, 1)
    return price


def line(v, w):
    return abs(v) + abs(w) - abs(v+w)


def chart(b, i, a, j, c, seen):
    """Centers i*b and j*b mod 16*b, with errors a and c."""
    m, h = 16*b, 8*b
    if j == 8 and i != 8:
        i, j, a, c = j, i, c, a
    w = (j if j < 8 else j-16)*b + c
    if i != 8:
        seen["ordinary"] += 1
        v = (i if i < 8 else i-16)*b + a
        assert abs(v) <= h and abs(w) <= h
        return line(v, w) + 2*max(0, abs(v+w)-h)
    v = a
    if abs(j-8) >= 2:
        seen["one"] += 1
        assert abs(w) <= h-b and abs(v+w) <= h
        return line(-w, v+w)
    seen["two"] += 1
    w = (j-8)*b+c
    parts = b-abs(v), 2*b-abs(w), 3*b-abs(v+w), 2*h-6*b
    assert min(parts) >= 0
    return sum(parts)


def check_charts():
    seen = Counter()
    for b in (1, 2, 4, 8):
        # Every possible center difference and within-bin offset, independently.
        entries = list(product(range(16), range(1-b, b)))
        for (i, a), (j, c) in product(entries, repeat=2):
            t, u, m = i*b+a, j*b+c, 16*b
            z = chart(b, i, a, j, c, seen)
            assert z == circle(m, t)+circle(m, u)-circle(m, t+u) >= 0
    print("Cyclic charts", dict(seen))


@lru_cache(None)
def trace(size, a, b):
    """Positive and negative comparator orientations on a single side."""
    bits = [int(i < a) for i in range(size)] + [int(i >= size-b) for i in range(size)]
    plus = minus = 0
    step = size
    while step:
        for start in range(0, 2*size, 2*step):
            for i in range(start, start+step):
                x, y = bits[i], bits[i+step]
                plus = 2*plus + (x > y)
                minus = 2*minus + (x < y)
                bits[i], bits[i+step] = x | y, x & y
        step //= 2
    assert bits == [int(i < a+b) for i in range(2*size)]
    return plus, minus


def check_lines():
    checked = 0
    for size in (1, 2, 4, 8, 16):
        for a, b, c, f in product(range(size+1), repeat=4):
            ra, rb = trace(size, a, b)
            ca, cb = trace(size, c, f)
            assert line(a-c, b-f) == 2*((ra & cb).bit_count() + (rb & ca).bit_count())
            checked += 1
    print("Unary merges", checked)


@lru_cache(None)
def scale(k):
    j, jp = cutoff(k), cutoff(k+1)
    denom = 16**(k+2) * 3**jp
    a, ap = (denom * 7**i // 16**(i+1) for i in (k, k+1))
    gamma = a - 2*ap
    weights = [denom * 2**(i-1) // 3**i for i in range(1, jp)]
    weights.append(denom * 2**(jp-1) // 3**(jp-1))
    assert sum(weights) == denom and weights[0] >= 2*ap
    assert gamma * 2**(2*j) >= 32 * 2**j * (denom * 2**j // 3**j)
    return denom, a, ap, gamma, weights


@lru_cache(maxsize=50000)
def potential(k, t):
    """Independent evaluation via increments, with denominator scale(k)[0]."""
    denom, a, *_ = scale(k)
    total = a*square(t)
    m = 1
    for i in range(cutoff(k)):
        total += (denom * m // 3**i) * (circle(2*m, t) - circle(m, t))
        m *= 2
    assert total >= denom * bool(t)
    if abs(t) <= 1:
        assert total == denom * abs(t)
    return total


def remainder(k, a, c, seen):
    s, j = 2**k, cutoff(k)
    denom, _, _, gamma, _ = scale(k)
    q, width = 2**j, 2**(j-3)
    t = a-c
    # The nearest distance between two entire cyclic bins, with integer endpoints.
    nearest = max(0, circle(2*q, (a//width-c//width)*width) - width + 1)
    tau = denom * 2**j // 3**j if cutoff(k+1) > j else 0
    delta = tau * (circle(2*q, t)-circle(q, t))
    if tau == 0 or 4*nearest < q:
        seen["unchanged" if tau == 0 else "near"] += 1
        assert delta == 0
        return gamma * folded(a, c, 0, s)
    seen["far"] += 1
    if a//(2*q) != c//(2*q):
        seen["far, unequal quotients"] += 1
    high, low = max(a, c), min(a, c)
    first = high//width * width + high % 2
    last = min(s, (low//width+1)*width-1)
    last -= (last-low) % 2
    gap, z, w = first-last, high-first, last-low
    assert 4*gap >= q and min(z, w) >= 0
    terms = (q*tau-delta, gamma*(gap**2-t % 2)-q*tau,
             gamma*z*(2*gap+z), gamma*w*(2*gap+w), 2*gamma*z*w)
    assert min(terms) >= 0
    return sum(terms)


def check_merges():
    rng, seen = Random(177), Counter()
    checks = 0
    for k in (*range(7), 16, 25, 29, 30, 31, 34, 35, 39, 40, 41, 44, 45, 50, 65, 83, 100):
        s, q = 2**k, 2**cutoff(k)
        denom, _, ap, _, weights = scale(k)
        if k <= 6:
            # Every ordered pair of signed lags.
            pairs = [(max(t, 0), max(-t, 0)) for t in range(-s, s+1)]
            entries = product(pairs, repeat=2)
        else:
            # Bin boundaries, antipodes, multiples and distant quotients.
            points = {v for hi in (0, s-2*q) for i in range(17) for d in (-1, 0, 1)
                      if 0 <= (v := hi+i*(q//8)+d) <= s}
            pairs = list(product(sorted(points), repeat=2))
            pairs.extend((rng.randrange(s+1), rng.randrange(s+1)) for _ in range(160))
            entries = ((p, rng.choice(pairs)) for p in pairs)
        for (a, c), (d, f) in entries:
            t, u = a-c, d-f
            terms = remainder(k, a, c, seen) + remainder(k, d, f, seen)
            terms += ap * folded(a-d, c-f, -s, s)
            for ell, w in enumerate(weights, 1):
                m = 2**ell
                loss = circle(m, t)+circle(m, u)-circle(m, t+u)
                assert loss >= 0
                terms += (w-2*ap*(ell == 1)) * loss
            parent = potential(k+1, t+u)
            assert terms >= 0
            assert (potential(k, t) + potential(k, u) - terms)*scale(k+1)[0] == parent*denom
            checks += 1
    assert min(seen.values()) > 0 and len(seen) == 4
    print("Local identities", checks, dict(seen))


def put(out, key, value):
    assert key not in out and value >= 0
    if value:
        out[key] = value


def fold_labels(out, key, row, score, lo, hi, weight):
    z, n, depth = score-lo, hi-lo, 0
    while n > 1:
        offset = (z-n//2) * (1 if row else -1)
        for sign in (-1, 1):
            put(out, (key, depth, sign), max(0, sign*offset) * (4*weight if row else 1))
        z, n, depth = abs(offset), (n+1)//2, depth+1


def factors(x, row):
    """All nonzero entries on just one side of the four-bit certificate for (1)."""
    out = {}
    for k in range(2):
        s = 2**k
        den, _, ap, gamma, weights = scale(k)
        assert 2*s <= 2**cutoff(k)  # no period change visible on the child counts
        for start in range(0, 4, 2*s):
            key = (k, start)
            mask = (1 << s)-1
            a = ((x >> start) & mask).bit_count()
            d = ((x >> (start+s)) & mask).bit_count()
            fold_labels(out, (key, "left"), row, a, 0, s, Fraction(gamma, den))
            fold_labels(out, (key, "right"), row, d, 0, s, Fraction(gamma, den))
            fold_labels(out, (key, "difference"), row, a-d, -s, s, Fraction(ap, den))
            for m, w in ((2, weights[0]-2*ap), (4, weights[1])):
                if row:
                    put(out, (key, m, a % m, d % m), Fraction(w, den))
                else:
                    for i, j in product(range(m), repeat=2):
                        loss = circle(m, i-a) + circle(m, j-d) - circle(m, i+j-a-d)
                        put(out, (key, m, i, j), loss)
            # At m >= 8 the child and parent lags are already in [-m/2,m/2].
            price = Fraction(2*sum(weights[2:]), den) if row else 1
            for sign, mask in enumerate(trace(s, a, d)):
                for bit in range(mask.bit_length()):
                    if mask & (1 << bit):
                        put(out, (key, "comparator", sign ^ int(not row), bit), price)
    if row:
        put(out, ("root", x.bit_count()), 1)
    else:
        for i in range(5):
            t = i-x.bit_count()
            put(out, ("root", i), Fraction(potential(2, t), scale(2)[0]) - int(t != 0))
    return out


def inner(row, col):
    return sum(row[key]*col[key] for key in row.keys() & col.keys())


def tensor(side):
    return {(a, b): {(i, j): u*v for i, u in first.items() for j, v in second.items()}
            for a, first in side.items() for b, second in side.items()}


def check_products():
    words = range(16)
    rows = {x: factors(x, True) for x in words}
    cols = {x: factors(x, False) for x in words}
    for x, y in product(words, repeat=2):
        assert inner(rows[x], cols[y]) == (x ^ y).bit_count() - (x.bit_count() != y.bit_count())
    left = [x for x in words if x.bit_count().bit_count() % 2]
    right = [x for x in words if x not in left]
    count = 0
    for e in (Fraction(1), Fraction(1, 2), Fraction(1, 2**90)):
        row_pairs = tensor({x: {**rows[x], "constant": 1-e} for x in left})
        col_pairs = tensor({y: {**cols[y], "constant": 1} for y in right})
        for (x, a), row in row_pairs.items():
            for (y, c), col in col_pairs.items():
                d1, d2 = (x ^ y).bit_count(), (a ^ c).bit_count()
                target = (d1-e)*(d2-e)
                assert inner(row, col) == target
                if 2*e <= 1:
                    assert (d1*(d2-2*e) + (d1-2*e)*d2)/2 + e*e == target
                count += 1
    print("Whole table", len(words)**2, "grouped square entries", count)


def check_rank_identity():
    # Verify the orthogonal decomposition with both sides multiplied by 2*N^2.
    count = 0
    for n in range(2, 8):
        v = [2*i-n for i in range(n+1)]
        assert sum(v) == 0 and sum(a*a for a in v) == n*(n+1)*(n+2)//3 > 2*n
        assert 2+(n-2)*(n+1) > 0
        z = {x: [n*(2*((x >> i) & 1)-1) - v[x.bit_count()] for i in range(n)]
             for x in range(1 << n)}
        assert all(sum(row) == 0 for row in z.values())
        for i in range(n):
            for j in range(n+1):
                assert sum(row[i] for x, row in z.items() if x.bit_count() == j) == 0
            # Differences on layer one give the coordinate-sum-zero subspace.
            assert [u-w for u, w in zip(z[1 << i], z[1])] == [
                2*n*((i == j)-(j == 0)) for j in range(n)]
        for x, y in product(z, repeat=2):
            a, b = x.bit_count(), y.bit_count()
            low = (2*(a == b)+n-2)*n*n - n*v[a]*v[b]
            high = sum(u*w for u, w in zip(z[x], z[y]))
            assert low-high == 2*n*n*((x ^ y).bit_count() - (a != b))
            count += 1
    print("Orthogonal decomposition entries", count)


if __name__ == "__main__":
    check_charts()
    check_lines()
    check_merges()
    check_products()
    check_rank_identity()
