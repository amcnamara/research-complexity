"""Finite identities for sparse.md. Only synthetic words and polynomial tables."""
from functools import reduce
from itertools import combinations, product
from math import comb
from operator import xor
from random import Random


def clip(u, r):
    out = 0
    for _ in range(r):
        one = u & -u
        out |= one
        u ^= one
    return out


def clip_slack(m, r, u, v):
    a, b = clip(u, r), clip(v, r)
    h = (u ^ v).bit_count()
    if r == 0:
        return 2*h
    if max(u.bit_count(), v.bit_count()) < r:
        return h
    if a.bit_count() < r or (b.bit_count() == r and b.bit_length() < a.bit_length()):
        u, v, a, b = v, u, b, a
    tail = ~((1 << a.bit_length())-1)
    assert a.bit_count() == r and a.bit_length() <= m and (v & ~tail) == (b & ~tail)
    terms = [2*(u & ~v & tail).bit_count(), 2*(v & ~u).bit_count(), r-b.bit_count()]
    assert min(terms) >= 0
    return sum(terms)


def all_cuts():
    cases = sharp = 0
    for m in range(1, 8):
        for r in range(m+2):
            for u, v in product(range(1 << m), repeat=2):
                a, b = clip(u, r), clip(v, r)
                raw, kept = (u ^ v).bit_count(), (a ^ b).bit_count()
                assert max(a.bit_count(), b.bit_count()) <= r
                assert clip_slack(m, r, u, v) == 2*raw-kept >= 0
                sharp += int(kept == 2*raw and raw > 0)
                if v.bit_count() <= r:
                    assert (u ^ a).bit_count() <= raw and (a ^ v).bit_count() <= 2*raw
                # v is now any correction, with no relation to the true polynomial.
                assert (a ^ v).bit_count() <= r + v.bit_count()
                cases += 1
    assert sharp
    print(cases, "ordered cap cases,", sharp, "nonzero equality cases")


def offsets(steps):
    points = [0]
    for s in steps:
        points += [z ^ s for z in points]
    return points


def trial(s, draws):
    face = offsets(1 << i for i in s)
    return tuple(z ^ e for z in offsets(draws)[1:] for e in face)


def templates(n):
    return [s for d in range(1, 4) for s in combinations(range(n), d)]


def cancellation():
    n = 4
    supports = [()] + templates(n)
    # Encode all monomial values at each point into one integer, including the constant.
    values = [sum(1 << i for i, s in enumerate(supports) if all(z >> j & 1 for j in s))
              for z in range(1 << n)]
    count = 0
    for i, s in enumerate(supports[1:], 1):
        for draws in product(range(1 << n), repeat=4-len(s)):
            tr = trial(s, draws)
            assert reduce(xor, (values[z] for z in tr)) == 1 << i
            count += 1
    print(count, "templates with draws including dependent and repeated points")


def expand(n, k, mask):
    """Return table disagreement, telescoped XOR loss and number of XORs."""
    if not n or not k:
        return ((1 << (1 << n))-1 if 0 in mask else 0), 0, 0
    top = 1 << (n-1)
    a, sa, ca = expand(n-1, k, [v for v in mask if not v & top])
    b, sb, cb = expand(n-1, k-1, [v ^ top for v in mask if v & top])
    return a | ((a ^ b) << top), 2*sa + sb + 2*(a & b).bit_count(), ca+cb+top


def word(bits):
    return sum(int(b) << i for i, b in enumerate(bits))


def table(n, supports, mask):
    return expand(n, 3, [sum(1 << j for j in s) for i, s in enumerate(supports)
                         if mask >> i & 1])[0]


def disjoint():
    rng = Random(271228)
    n, m = 16, 5
    size, cap, t = 1 << n, n*n//32, n*(n.bit_length()-1)//8
    cells = templates(n)
    start, width = n+comb(n, 2), comb(n, 3)
    used, blocks = set(), []
    for s in cells:
        block = []
        while len(block) < m:
            tr = trial(s, [rng.randrange(size) for _ in range(4-len(s))])
            if len(set(tr)) == len(tr) and not used.intersection(tr):
                used.update(tr)
                block.append(tr)
        blocks.append(block)
    assert len(used) == m*(14*n+12*comb(n, 2)+8*width)

    def estimate(z):
        return word(2*sum(sum(z[i] for i in tr) % 2 for tr in block) >= m
                    for block in blocks)

    def cap_mask(raw):
        return raw % (1 << start) | (clip(raw >> start, cap) << start)

    lower = word((i+1) % 3 != 0 for i in range(start))
    true = lower | (((1 << cap)-1) << (len(cells)-cap))
    # A depth-three tree computes the first cubic, displacing the last true term.
    poly = table(n, cells, true)
    x = [((poly >> z) & 1) ^ int(z & 7 == 7) for z in range(size)]
    for i in range(t):
        x[blocks[start+i//2][i % 2][0]] ^= 1
    raw = estimate(x)
    assert raw == true ^ (1 << start)
    gx = cap_mask(raw)
    correction = true ^ gx
    assert correction == (1 << start) | (1 << (len(cells)-1))
    # The extra cubic by itself ties each of its three second derivatives.
    for i, j in combinations(range(3), 2):
        assert sum(sum((z ^ e) & 7 == 7 for e in offsets([1 << i, 1 << j])) % 2
                   for z in range(size)) == size//2

    forced = [0]*size
    for block in blocks[start:]:
        for tr in block:
            forced[tr[0]] = 1
    assert estimate(forced) == ((1 << width)-1) << start
    for y in (forced, [rng.getrandbits(1) for _ in range(size)]):
        ry = estimate(y)
        gy = cap_mask(ry)
        assert ((gy ^ correction) >> start).bit_count() <= cap + 2
        H = sum(i != j for i, j in zip(x, y))
        delta = raw ^ ry
        D = delta.bit_count()
        d2 = ((delta % (1 << start)) >> n).bit_count()
        d3 = (delta >> start).bit_count()
        # Trial slack, using both orientations of the majority cut.
        S = sum(x[i] != y[i] for i in range(size) if i not in used)
        for block in blocks:
            vx, vy = [], []
            for tr in block:
                parity = 0
                for i in tr:
                    e = x[i] ^ y[i]
                    S += 2*(parity & e)
                    parity ^= e
                vx.append(sum(x[i] for i in tr) % 2)
                vy.append(sum(y[i] for i in tr) % 2)
            high, low = sorted([vx, vy], key=sum, reverse=True)
            if sum(high) > m//2 >= sum(low):
                S += sum(high)-m//2-1 + m//2-sum(low)
                S += 2*sum((1-i)*j for i, j in zip(high, low))
            else:
                S += sum(i != j for i, j in zip(vx, vy))
        assert S == H-D >= 0
        # Compute the other two slacks on the same pair of tables.
        p, w, gates = expand(n, 3, [sum(1 << j for j in s) for i, s in enumerate(cells)
                                    if (gx ^ gy) >> i & 1])
        assert p == table(n, cells, gx) ^ table(n, cells, gy) and gates <= 3*size
        diff = word(i ^ j for i, j in zip(x, y))
        Hp = (diff ^ p).bit_count()
        Q = w + size//4*(d2+d3) + size//8*clip_slack(width, cap, raw >> start, ry >> start)
        Q += 2*(diff & p).bit_count()
        assert Q == H + size//2*D - Hp >= 0
        U = 1 + size//2
        for numerator, denominator in ((1, size**2), (t+1, U)):
            rest = denominator*(t+1)-U*numerator
            assert rest >= 0 and Hp >= t+1
            assert U*(H*denominator-numerator) == denominator*(size//2*S+Q+Hp-t-1)+rest
    print(len(used), "distinct addresses,", width, "forced cubic ones,", cap,
          "retained,", t, "edits, 1 raw error, 2 corrections")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    all_cuts()
    cancellation()
    disjoint()
