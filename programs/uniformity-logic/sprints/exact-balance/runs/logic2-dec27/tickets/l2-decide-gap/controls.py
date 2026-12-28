"""Synthetic refutations, arithmetic bounds and a finite window distribution.

No CLOCK table is evaluated. All samples below are prescribed prefix bits.
"""

from itertools import accumulate


def elimination():
    # At the four example lengths, the middle entries allow either bit.
    required = (0, None, 1, None)
    answers = (
        (1, 0, 1, 1),
        (0, 1, 0, 0),
        (0, 1, 1, 0),
        (0, 0, 1, 1),
    )
    def allowed(i):
        return all(x is None or x == y for x, y in zip(required, answers[i]))

    assert [i for i in range(4) if allowed(i)] == [2, 3]
    # Time until the two completed reports can be read. No modulus enters pick.
    for late in (1, 3, 100, 10000):
        reports = ((1, 0), (late, 1))
        def pick(r):
            cleared = {i for t, i in reports if t <= r}
            return next((i for i in range(r+1) if i not in cleared), None)
        assert pick(0) == 0
        if late == 1:
            assert pick(1) is None
        if late >= 3:
            assert pick(late-1) == 1
        assert all(pick(r) == 2 for r in range(max(2, late), max(2, late)+10))
    return 4


def ledger():
    count = 0
    for r in range(1, 4097):
        R = r+1
        N = 1 << r.bit_length()
        assert N//2 < R <= N
        charges = sum(10*((1 << i)+1) for i in range(N.bit_length()))
        assert charges <= 40*N
        for M in (0, 8, 18, 200, 2000000):
            L = 64*R+M
            bill = 3*(L+1)+M+12*R+40*N+16*N
            assert bill <= 6*(L+1) <= 16*(1 << L.bit_length())
            count += 1
        # The number of trailing ones before each binary increment.
        carries = sum(r >> i for i in range(1, r.bit_length()+1))
        assert carries == r-r.bit_count()
        assert 2*carries+2*r <= 4*r
        assert 3*(r+1)+6*r+4 <= 16*N
    return count


def windows(s, M):
    # Exact distribution of order statistics of the jointly coupled prefixes.
    # Y supplies successive overlapping little-endian windows, X a common mask.
    W = 1 << s
    pop = 1 << (2*s+M-1)
    unit = pop//W
    marginals = [[0]*W for _ in range(M)]
    ranked = [[0]*W for _ in range(M)]
    for y in range(1 << (s+M-1)):
        offsets = [(y >> j) & (W-1) for j in range(M)]
        for x in range(W):
            values = [x ^ z for z in offsets]
            for j, value in enumerate(values):
                marginals[j][value] += 1
            for j, value in enumerate(sorted(values)):
                ranked[j][value] += 1
    assert all(row == [unit]*W for row in marginals)
    assert 6*M < W
    bands = []
    for row in ranked:
        # At least j+1 prefixes below m iff the (j+1)-st is below m.
        v = [0] + list(accumulate(row))
        assert v[-1] == pop and max(row) <= M*unit
        odd = [0, *range(1, W, 2), W]
        assert max(v[b]-v[a] for a, b in zip(odd, odd[1:])) <= 2*M*unit
        gap = [m for m in odd if pop < 3*v[m] < 2*pop]
        assert gap
        bands.append((gap[0], gap[-1]))
    return pop, bands


if __name__ == "__main__":
    print("Delayed records", elimination())
    print("Padded bills", ledger())
    for s, M in ((4, 1), (5, 3), (6, 8)):
        pop, bands = windows(s, M)
        print("Width, samples, seeds, odd crossings", s, M, pop, bands)
        if M == 8:
            print("Grid q=2 and i=1, fourth order statistic", bands[3])
