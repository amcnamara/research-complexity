"""Local exact checks on the fixed-winner masks. No rank estimates from samples."""
from fractions import Fraction
from itertools import combinations, product


def target(s,t,m):
    return t*(1-s)+(s-t)*m+m*(m-1)//2


def pure(r):
    k = 3*r
    sets = [sum(1 << i for i in H) for H in combinations(range(k),r)]
    words = list(product(range(2), range(2), range(1 << k)))
    count = 0
    for A in sets:
        bits = [(A >> i) & 1 for i in range(k)]
        for s,t,V in words:
            h = (A & V).bit_count()
            # The constant point has a separate linear-size payment.
            assert target(s,t,h) + 2*k == (t*(1-s)+k+
                    sum(1+(s-t)*((V >> i)&1)*bits[i] for i in range(k))
                    + h*(h-1)//2)
        for L in sets:
            old = [(L >> i) & 1 for i in range(k)]
            diff = [abs(x-y) for x,y in zip(bits,old)]
            assert sum(diff) == 2*(A & ~L).bit_count()
            for s,t,V in words:
                v = [(V >> i)&1 for i in range(k)]
                single = [diff[i]+(s-t)*(bits[i]-old[i])*v[i] for i in range(k)]
                pair = [diff[i]+diff[j]+(bits[i]*bits[j]-old[i]*old[j])*v[i]*v[j]
                        for i,j in combinations(range(k),2)]
                base = target(s,t,(L & V).bit_count())
                assert min([base]+single+pair) >= 0
                assert base + sum(single+pair) == (target(s,t,(A & V).bit_count())
                                                       + 2*k*(A & ~L).bit_count())
                count += 1
    return count


def splits():
    bank = [sum(1 << i for i in S) for S in combinations(range(4),2)]
    cases = 0
    for mask in range(1, 2**len(bank)-1):
        kept = [L for i,L in enumerate(bank) if mask >> i & 1]
        omitted = [L for L in bank if L not in kept]
        # Arbitrary mixture on two retained prices, with the constant point.
        for A,B in product(kept,repeat=2):
            for j in range(5):
                def cost(L):
                    return Fraction(j*(A & ~L).bit_count()+(4-j)*(B & ~L).bit_count(),4)
                best = min([1]+[cost(L) for L in kept])
                assert all(cost(L) >= 1 >= best for L in omitted)
                assert min([1]+[cost(L) for L in bank]) == best
                cases += 1
        for L in omitted:
            # Diagonal gap persists for every retained point and their mean.
            gaps = [1]+[(L & ~K).bit_count() for K in kept]
            assert min(gaps) >= 1 and Fraction(sum(gaps),len(gaps)) >= 1
    return cases


def strip():
    count = 0
    for a,b in product(product(range(3),repeat=3),repeat=2):
        mass = sum(x*y for x,y in zip(a,b))
        if not mass:
            continue
        for c,f in product(range(1,4),repeat=2):
            delta = Fraction(1,3)
            eps = Fraction(1,2)
            peel = overlap = 0
            for x,y in zip(a,b):
                i,j = int(x>0),int(y>0)
                assert min(x-delta*c*i, y-delta*f*j) >= 0
                peel += (x-delta*c*i)*y + delta*c*i*(y-delta*f*j)
                overlap += i*j
            assert overlap >= eps
            assert (peel+delta**2*c*f*(overlap-eps))/(delta**2*eps)==mass/(delta**2*eps)-c*f
            count += 1
    return count


if __name__ == '__main__':
    print('pure columns',pure(1),pure(2))
    print('two-mask blends',splits())
    print('signed residual identities',strip())
