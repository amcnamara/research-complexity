"""All surviving supports on small punctured triangles and the tail constants."""
from fractions import Fraction
from scan import children


def terminals(n, s):
    row = s & 1
    for t in range(1, n):
        row = (row | row << 1) & (s >> (t*(t+1)//2))
    return row << (n*(n-1)//2)


def check(n):
    b = n*(n+1)//2
    live = [terminals(n, s) for s in range(1 << b)]
    adj = children(n)
    missing = [b]*(1 << b)
    top = [-1]*(1 << b)
    tested = 0
    for s, t in enumerate(live):
        assert not t or s & 1
        if not t:
            continue
        tested += 1
        if not t & (t-1):
            missing[s] = 0
        # Reuse all smaller subcubes, accounting for the extra deleted bit.
        for v in range(b):
            if not (s >> v & 1):
                continue
            r = s ^ (1 << v)
            missing[s] = min(missing[s], 1+missing[r])
            top[s] = max(top[s], top[r])
            if any((s >> u) & 1 for u in adj.get(v, ())):
                continue
            if v in adj:
                assert live[r]
            else:
                assert (not live[r]) == (t == 1 << v)
                if not live[r]:
                    top[s] = max(top[s], r.bit_count())
        assert s.bit_count()-missing[s]-1 == top[s]
    print("side", n, "survivors checked", tested)


def constants():
    q = Fraction(1, 2**32)
    beta = Fraction(3, 8)
    assert beta**8 == 6**8*q
    # Root absent or a circuit of failed sites, then robustness at n = 16.
    assert q + beta**4/(1-beta) + beta**34/((1-beta)*q) < Fraction(1, 2)
    for ell in range(34, 201):
        d = (ell//2-1)//4
        assert (ell-4+3)//4-d >= Fraction(ell, 8)-1


if __name__ == "__main__":
    constants()
    for n in range(1, 6):
        check(n)
