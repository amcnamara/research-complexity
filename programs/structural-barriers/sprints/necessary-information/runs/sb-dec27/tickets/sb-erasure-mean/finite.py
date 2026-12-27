"""Exhaust all sufficient one-row tests through a specified transmission count."""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import comb
from itertools import combinations_with_replacement
from sys import argv
from counts import rank_law
from response import spectrum


def extras(k, length):
    """All lists of additional rows, up to basis-coordinate and row permutations."""
    def generate(xs, blocks):
        if len(xs) == length:
            # The chosen basis may minimize the total weight over basis choices.
            for v in xs:
                for i in range(k):
                    if v >> i & 1:
                        e = 1<<i
                        delta = sum((u^v^e).bit_count()-u.bit_count() for u in xs
                                    if u & e) + v.bit_count()-1
                        if delta < 0:
                            return
            yield xs
            return
        choices = [0]
        for block in blocks:
            partial = [0]
            while block:
                bit = block & -block
                partial.append(partial[-1]+bit)
                block ^= bit
            choices = [v|u for v in choices for u in partial]
        for v in choices:
            if xs and v<xs[-1]:
                continue
            new = tuple(b for block in blocks for b in (block&v,block&~v) if b)
            yield from generate(xs+(v,),new)
    yield from generate((), ((1<<k)-1,))


def each_bit(bits):
    while bits:
        bit = bits & -bits
        yield bit.bit_length()-1
        bits ^= bit


@cache
def orthogonal(k, v):
    """Bit mask of the normals vanishing on row v, including zero."""
    return sum(1<<u for u in range(1<<k) if not (u&v).bit_count()%2)


def histogram(k, xs):
    """For each subset of fixed rows, count size and annihilator jointly."""
    size = [0]
    normals = [(1 << (1<<k))-1]
    for v in xs:
        bits = orthogonal(k, v)
        normals += [s & bits for s in normals]
        size += [s+1 for s in size]
    return Counter(zip(size,normals,strict=True))


@cache
def weights(k, tail, d):
    """Integral weights scaled by 2 to the power k*(tail+1)."""
    out = []
    for r in range(tail+1):
        if r+1 < d:
            continue
        scale = comb(tail,r) << (k*(tail+1))
        omit = scale*rank_law(r,d)[d]
        use = scale*rank_law(r+1,d)[d]
        mag = (use-omit)/(2**d-1) if d else Fraction(0)
        assert all(x.denominator==1 for x in (omit,use,mag))
        out.append((r,int(omit),int(use),int(mag)))
    return out


def fast(k, n, tail, hist):
    total = [0]*(n+1)
    neg = [[0]*(1<<k) for _ in range(n+1)]
    for (b, ort), mult in hist.items():
        d = ort.bit_count().bit_length()-1
        for r, omit, use, mag in weights(k,tail,d):
            total[b+r] += mult*omit
            total[b+r+1] += mult*use
            if mag:
                row = neg[b+r+1]
                for u in each_bit(ort-1):
                    row[u] += mult*mag
    assert all(sum(neg[m]) < total[m] for m in range(k,n+1))
    return total, neg


def compare(limit, prune=True):
    checked = Counter()
    for k in range(4,limit-3):
        basis = tuple(1<<i for i in range(k))
        cases = 0
        for length in range(limit-k):
            rows = extras(k,length) if prune else combinations_with_replacement(range(1<<k),length)
            for extra in rows:
                xs=basis+extra
                hist=histogram(k,xs)
                cases+=1
                for n in range(max(k+4,len(xs)+1),limit+1):
                    tail=n-len(xs)-1
                    total, neg=fast(k,n,tail,hist)
                    if cases<=2:
                        slow=spectrum(xs,k,tail)
                        for m in range(k,n+1):
                            assert tuple(Fraction(x,total[m]) for x in neg[m])==slow[m-k]
                    for m in range(k,n):
                        if any(a*total[m+1]<b*total[m]
                               for a,b in zip(neg[m],neg[m+1],strict=True)):
                            raise AssertionError((k,n,xs,m))
                    checked[n,k]+=1
        print("K",k,"prefixes",cases,flush=True)
    print("comparisons by N,K", sorted(checked.items()))
    print("total profiles",sum(checked.values()))


if __name__=="__main__":
    compare(int(argv[1]) if len(argv)>1 else 12, "--unpruned" not in argv)
