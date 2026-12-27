"""Exact protocol replay for accuracy.md. Python standard library, zero-based addresses."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, comb, floor, prod


def selector(v, h, ell):
    """Little-endian label from consecutive parity groups, longer groups first."""
    c = offset = 0
    for d in range(ell):
        size = h // ell + (d < h % ell)
        block = (v >> offset) & ((1 << size) - 1)
        c |= (block.bit_count() % 2) << d
        offset += size
    assert offset == h
    return c


def layout(n, s):
    """Compute the largest allowed integer prefix directly, with no rounded roots."""
    h = 1 << n
    j = ceil(s) - 1
    assert j >= 1
    e = (s - j) ** 2
    a = max(a for a in range(n // j + 1) if e * 2 ** ((j + 1) * a) <= h)
    A, B = h >> a, 1 << (a * j)
    L = max(1, floor(1 / (3 * e)))
    size = max(A, (B + L - 1) // L)
    assert j * a <= n and A**j >= h**(j-1) and A**(j+1) >= e * h**j
    assert (A**j < 2**j * h**(j-1) or A**(j+1) < 2**(j+1) * e * h**j)
    # Check size <= 1 + 6 M by separate integer powers.
    assert ((size - 1)**j <= 6**j * h**(j-1) or
            (size - 1)**(j+1) <= 6**(j+1) * e * h**j)
    return j, a, A, B, L, size


def check(n, ell, s):
    """Try every input and every public order. Count all masks and guesses exactly."""
    k, h = 1 << ell, 1 << n
    assert h >= ell and 0 < s <= k
    if s > 1:
        j, a, A, B, L, size = layout(n, s)
        q, masks = ell + size, 1 << B
    else:
        q, masks = 1, 1

    def hint(y):
        # y is the tuple in the public order.
        if s <= 1:
            return y[0]
        m = y[j] // B
        for i in range(j):
            m |= (y[i] // A) << (n - (i + 1) * a)
        assert 0 <= m < h
        return m

    def reply(v, c, rank, m, mask, coin):
        # rank is the position of selector c in the public order.
        if s <= 1:
            return (v >> m) & 1 if rank == 0 else coin
        w = c << size
        if rank < j:
            block = (m >> (n - (rank + 1) * a)) & ((1 << a) - 1)
            w |= (v >> (block * A)) & ((1 << A) - 1)
        elif rank == j:
            block = m & ((1 << (n - j * a)) - 1)
            masked = (v >> (block * B)) ^ mask
            for g, offset in enumerate(range(0, B, L)):
                r = min(L, B - offset)
                part = (masked >> offset) & ((1 << r) - 1)
                w |= (2 * part.bit_count() >= r) << g
        assert 0 <= w < 1 << q
        return w

    def read(w, order, z, mask, coin):
        if s <= 1:
            return w
        c = w >> size
        rank = order.index(c)
        if rank < j:
            return (w >> (z[c] % A)) & 1
        if rank == j:
            off = z[c] % B
            return ((w >> (off // L)) ^ (mask >> off)) & 1
        return coin

    orders = tuple(permutations(range(k)))
    denom = len(orders) * masks * 2
    lo, hi, count = denom, 0, 0
    for z in product(range(h), repeat=k):
        messages = [(o, hint(tuple(z[i] for i in o))) for o in orders]
        for v in range(1 << h):
            c = selector(v, h, ell)
            truth = (v >> z[c]) & 1
            wins = 0
            for order, m in messages:
                rank = order.index(c)
                for mask in range(masks):
                    for coin in (0, 1):
                        w = reply(v, c, rank, m, mask, coin)
                        wins += read(w, order, z, mask, coin) == truth
            lo, hi = min(lo, wins), max(hi, wins)
            count += 1
    assert (2 * lo - denom) * k >= s * denom
    print(f"h={h} k={k} k*rho={s} q={q} success={F(lo,denom)}..{F(hi,denom)} cases={count}")
    return q, F(lo, denom), F(hi, denom)


def request():
    """Four positions, one early bit, one reply bit. Guess the early bit in (10)."""
    count = 0
    for z in product(range(4), repeat=4):
        for v in range(16):
            c = selector(v, 4, 2)
            first = c >> 1
            target = (v >> z[c]) & 1
            direct = simulated = 0
            for pick, coin in product(range(2), repeat=2):
                def reply(m):
                    return (v >> m) & 1 if pick == (c & 1) else coin

                direct += reply(z[2*first + pick]) == target
                for guess, fallback in product(range(2), repeat=2):
                    m = z[2*guess + pick]
                    w = (int(first == guess) << 1) | reply(m)
                    assert 0 <= w < 4
                    simulated += ((w & 1) if w >> 1 else fallback) == target
            assert direct == 3 and simulated == 10
            count += 1
    print("h=4 k=4 q=2 request success=3/4 simulated=5/8 cases", count)


def joint_hint():
    """Give the decoder the label, then choose the best hint for each entire tuple."""
    h, ell, k = 8, 2, 4
    scale, count = 1 << (h - ell), h**k
    scores = {}
    for c in range(k):
        fiber = [v for v in range(1 << h) if selector(v, h, ell) == c]
        assert len(fiber) == scale
        for m in range(h):
            indices = [(m + 3 * c + t) % h for t in (0, 1, 4)]
            balance = [[0] * h for _ in range(2)]
            for v in fiber:
                w = int(sum((v >> i) & 1 for i in indices) >= 2)
                for i in range(h):
                    balance[w][i] += 2 * ((v >> i) & 1) - 1
            # Optimize the prediction separately for each reply. Scores are scaled.
            scores[m, c] = [abs(x) + abs(y) for x, y in zip(*balance)]
    energy = max(sum(u*u for u in row) for row in scores.values())
    assert all(0 <= u <= scale for row in scores.values() for u in row)
    moments = {T: 0 for d in range(1, k+1) for T in combinations(range(k), d)}
    total = 0
    cells = [[] for _ in range(h)]
    for z in product(range(h), repeat=k):
        rows = [[scores[m, c][z[c]] for c in range(k)] for m in range(h)]
        best = max(range(h), key=lambda m: sum(rows[m]))
        cells[best].append(z)
        u = rows[best]
        total += sum(u)
        for T in moments:
            moments[T] += prod(u[c] for c in T)**2
    nonproduct = sum(prod(len(set(col)) for col in zip(*cell)) > len(cell)
                     for cell in cells if cell)
    assert nonproduct > 0
    for d in range(1, k+1):
        bound = h * energy**d * h**(k-d)
        assert all(v <= bound for T, v in moments.items() if len(T) == d)
        excess = max(0, total - (d-1) * count * scale)
        assert excess**2 * scale**(2*d-2) <= count * comb(k, d)**2 * bound
    print("joint hint", "tuples", count, "nonproduct cells", nonproduct,
          "max energy", F(energy, scale**2), "mean score sum", F(total, count*scale))


def rounding():
    tests = 0
    for ell in range(1, 6):
        for n in (0, 1, 2, 3, 4, 7, 16, 31, 64, 127, 256):
            if 1 << n < ell:
                continue
            for j in range(1, 1 << ell):
                near = n // (2 * j)
                for power in {0, n, max(near - 1, 0), near, near + 1}:
                    layout(n, j + F(1, 2**power))
                    tests += 1
    print("integer rounding cases", tests)


if __name__ == "__main__":
    assert check(2, 1, F(1)) == (1, F(3, 4), F(3, 4))
    assert check(2, 2, F(1)) == (1, F(5, 8), F(5, 8))
    assert check(2, 2, F(2)) == (4, F(3, 4), F(3, 4))
    check(2, 2, F(4, 3))
    check(2, 2, F(9, 4))
    check(2, 2, F(4))
    check(2, 1, F(2))
    check(1, 2, F(3, 2))
    check(0, 1, F(2))
    request()
    joint_hint()
    rounding()
