"""Independent integer counts for partition recovery and free-pair exposure."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


def assess(d, n):
    b = 2**d
    r = b - 1
    c = n // b
    # Expand a uniform block by appending each nonfull pattern or a full one.
    v = [1]
    counts = {}
    for i in range(1, n+1):
        v = [r*x+y for x,y in zip(v+[0], [0]+v)]
        if i >= n-2:
            counts[i] = v
            assert sum(v) == b**i

    def gap(kind):
        def weighted(values):
            if kind == 'uniform':
                return sum(values)
            if kind == 'level':
                return values[c]
            # Horner in the squared distance. Neglect a common power of two.
            far = n-c
            result = 0
            for j in range(far+1):
                if j:
                    result <<= 2*j-1
                if c+j < len(values):
                    result += values[c+j]
                if 0 < j <= c:
                    result += values[c-j]
            return result

        def mass(length):
            return weighted(counts[length])

        total = mass(n)
        assert total.bit_length() <= n*n+n*d+1
        # Force two zeros. The other bits in each touched block are free.
        same = (b//4)*mass(n-1)
        diff = (b//2)**2*mass(n-2)
        # Cross-multiply the conditional prediction before averaging.
        pred = weighted([v[k]*(n-k)*(b*k-n+1) for k in range(n+1)])
        assert (same-diff)*4*r*r*n*(n-1) == pred*b
        if kind == 'soft':
            # Preserve the exact sign and give a certified lower endpoint.
            lower = 10**12*n*(same-diff)//total
            assert (lower>0) == (same>diff) and (lower<0) == (same<diff)
            return Fraction(lower,10**12)
        return Fraction(n*(same-diff),total)

    assert gap('uniform') == 0
    assert gap('level') == Fraction(n,4*r*(n-1))
    return gap('soft')


def free_rows(d, n):
    b = 2**d
    joint = Counter()
    for blocks in product(range(b), repeat=n):
        k = blocks.count(b-1)
        m = sum(z >= b-4 for z in blocks)
        joint[k,m] += 1
    for k in range(n+1):
        for m in range(k,n+1):
            expected = comb(n,k)*comb(n-k,m-k)*3**(m-k)*(b-4)**(n-m)
            assert expected == joint[k,m]
    return sum(joint.values())


if __name__ == "__main__":
    print("free-pair tables",sum(free_rows(d, 16//d) for d in range(2, 9)))
    for d, end in [(2,5), (3,5), (4,7), (5,12), (6,25)]:
        sizes = range(1,end+1) if d!=6 else (1,16,20,21,22,23,25)
        gaps = [assess(d, j*2**d) for j in sizes]
        print(d, "signs", "".join("+" if g>0 else "-" if g<0 else "0" for g in gaps),
              "nearest c",sizes[gaps.index(min(gaps,key=abs))],
              "scaled gap lower endpoint", float(min(gaps, key=abs)))
        if d == 2:
            assert min(gaps)>0
        else:
            assert gaps[0]<0<gaps[-1]
