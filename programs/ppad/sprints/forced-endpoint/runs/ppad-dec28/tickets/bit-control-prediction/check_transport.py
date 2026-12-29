"""Small exact component checks of the filtered comparison on two parity laws."""

from collections import Counter
from fractions import Fraction as F
from math import comb

N = 9
M = 1 << N


def project(hist):
    # Retain degree zero and one, and half of degree two. Integer units 1/(2M).
    columns = Counter()
    labels = set(hist)
    spectra = [(s, 2 if s.bit_count() < 2 else 1, [1-2*((s&x).bit_count()%2) for x in range(M)])
               for s in range(M) if s.bit_count() <= 2]
    for s, _, signs in spectra:
        for x,h in enumerate(hist):
            columns[s,h] += signs[x]
    return [{h: sum(a*signs[x]*columns[s,h] for s,a,signs in spectra) for h in labels}
            for x in range(M)]


def norm(series):
    even, odd = (sum(v for x,v in enumerate(series) if x.bit_count() % 2 == b)
                 for b in (0,1))
    return even,odd


def layers():
    h = [0]*M
    phi = project(h)
    stats = Counter()
    for i in range(N):
        # Fresh answer is an OR of two sites, appended to the *whole* history.
        def nxt(x,a):
            return 2*a + int(bool(x & ((1 << i) | 1 << ((i+1)%N))))
        h = [nxt(x,a) for x,a in enumerate(h)]
        after = project(h)
        lifted = [{nxt(x,a):v for a,v in p.items()} for x,p in enumerate(phi)]
        # This squared norm compares a degree-four transfer with degree two.
        dif = norm([sum((u.get(a,0)-v)**2 for a,v in p.items())
                    + sum(v*v for a,v in u.items() if a not in p)
                    for u,p in zip(lifted, after)])
        assert dif[0] == dif[1]
        stats["nonzero_commutators"] += int(dif[0] > 0)
        e = norm([sum((v - 2*M*int(a == w))**2 for a,v in p.items()) for w,p in zip(h,after)])
        stats["unequal_uncapped_errors"] += int(e[0] != e[1])
        dif_norm = norm([sum(v*v for v in p.values()) for p in after])
        assert dif_norm[0] == dif_norm[1]
        for off in range(N):
            def test(x,a):
                j = (a+off)%N
                return (x>>j & 1) ^ (x>>((j+3)%N) & 1)
            obs = norm([sum(v*v*test(x,a) for a,v in p.items()) for x,p in enumerate(after)])
            assert obs[0] == obs[1]
            exact = norm([test(x,a) for x,a in enumerate(h)])
            stats["terminal_equalities"] += 1
            stats["unequal_exact_events"] += int(exact[0] != exact[1])
        phi = after
    return stats


def f(t):
    return (1 - max(0,1-2*t)**6)/t if t else F(12)


def bern(n, x):
    return sum(f(F(j,n))*comb(n,j)*x**j*(1-x)**(n-j) for j in range(n+1))


def approximation():
    # Evaluate the actual corrected Bernstein polynomials on a fixed rational grid.
    result = []
    for n in (1,2,4,8,16,32):
        scaled = []
        for i in range(33):
            x = F(i,32)
            y = 2*bern(2*n,x)-bern(n,x)
            assert 0 <= x*f(x) <= 1 and (x < F(1,2) or x*f(x) == 1)
            scaled.append(n*n*abs(y-f(x)))
        result.append(round(float(max(scaled)), 6))
    return result


if __name__ == "__main__":
    print(layers())
    print("sampled scaled errors", approximation())
