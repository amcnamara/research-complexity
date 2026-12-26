"""Integer checks for the central band obstruction."""
from math import comb, log


def check(k, s):
    assert k % 2 == 0 and 0 <= s < k//2
    # top[n] is 2^n times the maximum probability of 2s+1 adjacent ranks.
    top = []
    row = [1]
    windows = 0
    for n in range(k+1):
        pref = [0]
        for c in row:
            pref.append(pref[-1]+c)
        def count(center):
            return pref[min(n+1,center+s+1)]-pref[max(0,center-s)]
        top.append(count((n+1)//2))
        for center in range(n+1):
            assert count(center) <= top[n]
            windows += 1
        if n:
            assert 2*n*top[n-1] <= (n+1)*top[n]
        assert (n+1)*max(row)**2 <= 4*(4**n)
        row = [1]+[u+v for u,v in zip(row,row[1:])]+[1]
    for r in range(k+1):
        assert (top[k-r] << r)*(k-r+1) <= (k+1)*top[k]
        assert (top[k-r] << r) <= 1 << k
    t = k//2-s
    pivot = sum(j*comb(k,j) for j in range(t,k//2+s+1) if j == t)
    total = sum(j*comb(k,j) for j in range(k+1) if j == t)
    total += sum((k-j)*comb(k,j) for j in range(k+1) if j == t-1)
    assert total == 2*pivot
    # Necessary condition with a one-bit projection allowance on each whole block.
    max_free = max(n for n,mass in enumerate(top) if mass*2 >= 2**n)
    assert max_free <= 16*(2*s+1)**2
    return windows, round(k*log(2)-log(top[k]),4), max_free


if __name__ == "__main__":
    tests = [(16,0),(32,1),(128,1),(256,2),(512,0),(1024,3),(2048,2)]
    for k,s in tests:
        print("k, radius, windows, block deficit, largest residual with half mass",
              k,s,*check(k,s))
