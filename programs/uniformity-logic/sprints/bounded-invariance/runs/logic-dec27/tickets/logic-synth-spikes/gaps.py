"""Greedy distinct lengths, isolated spikes, and the finite parameter estimates."""
from itertools import product
from route import L, w


def assignments():
    tested = 0
    # At artificial length j any source <= capacity[j] fits.
    for caps in product(*(range(j+1) for j in range(1, 8))):
        images = []
        for j, cap in enumerate(caps, 1):
            if cap >= len(images)+1:
                images.append(j)
            for t in range(1, j+1):
                fits = [i for i, c in enumerate(caps[:j], 1) if c >= t]
                if len(fits) >= t:
                    assert len(images) >= t and images[t-1] <= fits[t-1]
                if len(images) >= t:
                    assert caps[images[t-1]-1] >= t
                    assert all(i in images[:t-1] for i in fits if i < images[t-1])
                tested += 1
    print("greedy prefix checks", tested)


def spikes():
    trials = holes = 0
    for j in range(11):
        lo = 1 << (1 << j)
        hi = lo*lo
        for x in {lo, lo+1, hi-1}:
            assert lo <= x < hi and lo*lo >= x
            trials += 1
        # Wider gaps, computed exactly in the exponents to avoid huge words.
        p, q = (1 << (j*j)), (1 << ((j+1)**2))
        for d in range(1, 257):
            if d < 1 << (2*j+1):
                # H(2^q-1)^d = 2^(dp) < 2^q-1, since dp <= q-1.
                assert d*p <= q-1
                holes += 1
    dense = 0
    for x in range(4, 16384):
        dyadic = 1 << (x*x-1).bit_length()
        assert x*x <= dyadic < 2*x*x
        assert dyadic + x - 1 <= x**3
        assert (x-1)**2 <= dyadic
        dense += 1
    print("endpoint probes", trials, "gap exponents", holes, "dense windows", dense)


def sizes():
    totals = largest = cuts = 0
    for d, c, b in product([1, 3, 9, 33], [1, 3, 5, 11, 50], [2, 8, 32, 128, 512]):
        # c is a toy bound on the number of high descriptions.
        q = 4*(c+1)
        x = 2**(b-1)+1
        a, r = q*b, d*q*b
        assert (x-1).bit_length() == b
        assert 2**(a//2) >= x and q*d*b <= 2*q*d*(x.bit_length()-1)
        assert c*b < a and c*b <= a//4
        cuts += 1
        # Addresses always use a bits for the slot, independent of j.
        for j in (0, 1, 1 << (a-1), (1 << a)-1):
            t = (1 << (64*a)) + j
            W = w(t)
            assert L(t) == 64*a+1 and W >= a*a
            assert ((1 << a)-1)*W <= t
            assert (a+1)*(3*(a*a//64)) <= W
            totals += 1
        s, m, Jlog = a*a//64, 2**(a-1), 1+2*r
        R = r+r**3+2**(a//2)
        if s >= 2*(r+2)+5 and a*s > (R+3*s)//m + 7*r*r+3*s:
            assert m*s*a > R+3*s+m*(7*r*r+3*s)
            assert 3*s > 2+Jlog+r and 3*s > L(r*r)**2
            assert 2**(a-1) > c*b+1
            largest += 1
    assert largest
    print("allocation bounds", cuts, "slot layouts", totals, "large budgets", largest)


if __name__ == "__main__":
    assignments()
    spikes()
    sizes()
