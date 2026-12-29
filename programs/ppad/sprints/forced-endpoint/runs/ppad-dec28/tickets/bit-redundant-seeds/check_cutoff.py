"""Check the step inequality by integer operations on squared weights."""
from math import comb
from itertools import product
from check_width import cutoff


def check_row(values, t, s):
    level = [abs(u)**2 * comb(s,j)*comb(t+j,j)*4**(s-j)
             for j,u in enumerate(values)]
    j = level.index(max(level))
    return level[j],j


def step(old, new, t, s):
    a,j = old
    b,_ = new
    if j == s:
        return 0
    # sqrt(b/a) >= 1 - sqrt(u/v), compared after clearing radicals.
    u,v = 4*(j+1)**2,(s-j)*(t+j+1)
    if a and u < v and (u+v)*a > v*b:
        assert ((u+v)*a-v*b)**2 <= 4*u*v*a*a
    return 1


def binary():
    count = 0
    for s in range(1,6):
        for word in product((0,1),repeat=9):
            diff = [list(word)+[0]*(s+1)]
            for _ in range(s):
                prev = diff[-1]
                diff.append([b-a for a,b in zip(prev,prev[1:])])
            rows = [check_row([r[t] for r in diff],t,s) for t in range(10)]
            for t in range(9):
                count += step(rows[t],rows[t+1],t,s)
    print(f"binary steps below last order={count}")


def boxes():
    n = crossings = 0
    for s in (4,8,16):
        d = 1024*s
        diff = cutoff(d,s)
        norm = diff[0][0]**2*4**s
        rows = []
        for t in range(d-s+2):
            vals = [r[t+j] if t+j <= d else 0 for j,r in enumerate(diff)]
            assert all(u*u*comb(s,j)*comb(t+j,j) <= diff[0][0]**2
                       for j,u in enumerate(vals))
            rows.append(check_row(vals,t,s))
        assert rows[0][0] == norm and rows[-1][0] == 0
        for t in range(d-s+1):
            n += step(rows[t],rows[t+1],t,s)
        times = []
        for m in range(s):
            k = next(i for i,(v,_) in enumerate(rows) if v * 4**m < norm)
            old,j = rows[k-1]
            assert old * 4**m >= norm and j <= m
            # At the first step the small s values fall outside the
            # asymptotic ratio estimate. Test the actual value throughout.
            if m > 0:
                assert 64*(j+1)**2 <= (s-j)*(k+j)
            assert 16 * rows[k][0] * 4**m >= 9 * norm
            times.append(k)
            crossings += 1
        assert all(x < y for x,y in zip(times,times[1:]))
    print(f"box steps below last order={n} level crossings={crossings}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    binary()
    boxes()
