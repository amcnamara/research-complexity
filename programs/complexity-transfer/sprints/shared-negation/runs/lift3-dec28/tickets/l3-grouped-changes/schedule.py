"""Check rounding, moving bands and counts on physical slot schedules."""


def cover(a, b, h, n):
    # Coordinates 1 through n, interval (a,b], returned as group indices.
    a, b = max(a, 0), min(b, n)
    return range(a // h, -(-b // h)) if a < b else range(0)


def schedule(s):
    S, n = s*s, s**3
    N = ((n + 35*S - 1) // (4*S)) * (4*S)
    assert N >= n+32*S
    transfers = renewals = selections = 0
    for rank in range(n+1):
        renewal = cover(rank-20*S, rank+20*S, S, N)
        assert len(renewal) <= 41
        lo, hi = renewal.start*S, renewal.stop*S
        old = cover(rank-16*S, rank+16*S, s, N)
        assert old.start*s <= max(0, rank-16*S) and old.stop*s >= rank+16*S
        fresh = cover(rank-16*S, rank+17*S, s, N)
        assert old.start == fresh.start and old.stop <= fresh.stop
        assert lo <= fresh.start*s and fresh.stop*s <= hi
        center = cover(rank+32*s, rank+32*s+S, s, N)
        assert lo <= max(0, center.start*s-8*S) and center.stop*s+8*S <= hi
        renewals += 1
        for m in range(S, 0, -1):
            j = (m-1) % s + 1
            if j == s:
                part = cover(rank+32*s, rank+32*s+s, s, N)
                zone = cover(rank+32*s, rank+32*s+m, s, N)
                assert len(part) <= 2 and set(part) <= set(zone)
                selections += 1
            for delta in (0, 1):
                if rank+delta > n:
                    continue
                for low, high, left, group in ((-32*s, 32*s, j, 1),
                                               (-16*S, 16*S, m, s),
                                               (32*s, 32*s, m, s)):
                    a = cover(rank+low, rank+high+left, group, N)
                    b = cover(rank+low+delta, rank+high+left-1+delta, group, N)
                    if b:
                        assert b.stop <= a.stop and 0 <= b.start - a.start <= 1
                    transfers += 1
    print("scale", s, "renewals", renewals, "literal selections", selections,
          "one-step containments", transfers)


def counts():
    merges = equalities = 0
    for g in range(1, 17):
        for d in (1, 3, 5, 16):
            for rho in range(19):
                for change in (0, 1):
                    x = rho + 9
                    # rho <= old rank + missing, with rho the old actual rank.
                    # delta on this step may be 0 or 1 even if change is zero.
                    # Include unguarded candidates at the join.
                    buckets = {}
                    for missing in range(min(g, x+1)):
                        for old in range(max(0, rho-missing), rho+d+1):
                            if old > x-missing:
                                continue
                            for take, delta in [(0, 0), (1, 0), (1, 1)]:
                                w, r = x-missing+take, old+delta
                                cell = (w % (g+1), r % (g+d+2))
                                assert buckets.setdefault(cell, (w, r)) == (w, r)
                                merges += 1
                                if take and change and not delta:
                                    continue  # actual new column was independent
                                assert rho+change <= r+x+1-w
                                equalities += w == x+1 and r == rho+change
    print("residue joins", merges, "actual index hits", equalities)


def scales():
    for u in (384, 768, 1536, 3072, 6144):
        s = 1 << ((u+2)//3)
        p = s << 64
        H = p.bit_length()-1
        a = s // (100000 * (H+1))
        b = a*s // (1000 * p * (H+1))
        assert b > 0
        K = ((8*p+b-1)//b) | 1
        assert 8*p <= K*b < 8*p+2*b and p*(K+2*H) < 2**(2*u)
        assert 4*(1+14*H)*a < s
        assert 8*(12*a+b) <= s
        assert 1000*b*(H+1)*p <= a*s
        assert 3*b+24*b*(H+1)*p//s <= a
        S = s*s
        F = ((16*2**u*u**5+S-1)//S) | 1
        assert F*2*u**5 - S*F <= -4*2**u*u**5
    print("integer budgets", 5)


if __name__ == "__main__":
    for size in (4, 8, 16):
        schedule(size)
    counts()
    scales()
