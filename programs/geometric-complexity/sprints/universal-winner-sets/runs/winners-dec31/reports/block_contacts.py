"""Small exact checks of the restricted cone counterexample, in half units."""
from itertools import combinations, product

tests = probes = contacts = 0
for d in range(2, 7):
    n = 1 << d
    q = d.bit_length()-1
    blocks = [((1 << min(q,d-j))-1) << j for j in range(0,d,q)]
    for a in range(1, n):
        r = a.bit_count()
        for z in range(n):
            missed = (a & ~z).bit_count()
            extra = (z & ~a).bit_count()
            loss = (d+1-r)*missed + r*extra
            assert (loss == 0) == (a == z)
            for x in range(n):
                t = (a & x).bit_count()
                common = x & z
                pivot = common & -common
                none = int(not pivot)
                first = sum(bool(pivot & block & ~a) for block in blocks)
                pair = sum(2-int(bool(pivot & ((1 << i) | (1 << j))))
                           for i,j in combinations(range(d),2)
                           if a & x & (1 << i) and a & x & (1 << j))
                terms = (none, first, missed-none*t, pair,
                         r*extra-t*first, (d-r)*missed, loss)
                assert min(terms) >= 0 and sum(terms) == (1-t)**2 + 2*loss
                tests += 1
                if t == 0 and common.bit_count() == 1:
                    assert terms == (0,1,missed,0,r*extra,(d-r)*missed,loss)
                    contacts += 1
        for x in range(1,n):
            if a & x:
                continue
            seen = {tuple(int(bool(c & x & block & ~a)) for block in blocks)
                    for c in range(n) if (c & x).bit_count() == 1}
            assert all(sum(row)==1 for row in seen)
            assert len(seen)==sum(bool(x & b) for b in blocks)
            probes += 1

# Pivot fixed at label zero, three free labels, arbitrary pair marginals
# on a half grid. Check each affine identity, including fractional inputs.
fractional = 0
gap = False
for bits in product(range(3), repeat=3):
    x = (2,)+bits
    ij = list(combinations(range(4), 2))
    ranges = [range(max(0,x[i]+x[j]-2),min(x[i],x[j])+1) for i,j in ij]
    for values in product(*ranges):
        y = dict(zip(ij, values))
        for mask in range(1,16):
            a = [i for i in range(4) if mask & (1 << i)]
            t = sum(x[i] for i in a)
            pair = sum(y[i,j] for i,j in combinations(a,2))
            direct = 2-t+2*pair
            split = 2*int(0 not in a) + 2*pair-sum(
                y[i,j] for i,j in combinations(a,2) if i==0) - t*int(0 not in a)
            assert direct == split
            fractional += 1
        if x == (2,1,1,1) and (y[1,2],y[1,3],y[2,3]) == (1,1,0):
            assert y[1,2]+y[1,3]-y[2,3]-x[1]==1
            gap = True
assert gap and max(i*j+i*k-j*k-i for i,j,k in product(range(2),repeat=3))==0
print("word rows, probes, contacts, half-grid rows",tests,probes,contacts,fractional)
