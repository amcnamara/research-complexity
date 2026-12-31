"""Integer checks of the moment bound and the passive comparison fixture."""
from itertools import combinations, product
from math import comb


def all_items(k, base, q):
    # Inclusion probability 1/base. The denominator of the moment is base^(q*k).
    n = 1 << k
    words = range(n)
    wt = (base-1) * base**(q-1) - (base-1)**q
    allowed = [sum(1 << x for x in words if (x & a).bit_count() == 1) for a in words]
    numer = [[0]*(1 << n) for _ in words]
    for a in words:
        values = numer[a]
        d = k-a.bit_count()
        weight = [(base-1)**(d-x.bit_count()) if not x & a else 0 for x in words]
        for s in range(1, 1 << n):
            values[s] = values[s & (s-1)] + weight[(s & -s).bit_length()-1]
    bound = base**(k*q)
    tight = 0
    for s in range(1 << n):
        total = sum(wt**a.bit_count() * numer[a][s]**q
                    for a in words if not (s & allowed[a]))
        assert total <= bound
        tight += total == bound
    assert tight
    print("full item sweep", k, base, q, 1 << n, "tight", tight)


def lists():
    # For each row, let the two labels select arbitrary subsets of U with union U.
    k = 2
    cases = 1
    for a in range(1 << k):
        target = [x for x in range(1 << k) if (a & x).bit_count() != 1]
        rows = 0
        for assigned in product((1, 2, 3), repeat=len(target)):
            masses = [sum(1 for bit, x in zip(assigned, target)
                          if bit & i and not x & a) for i in (1, 2)]
            assert 2*sum(m*m for m in masses) >= 4**(k-a.bit_count())
            rows += 1
        cases *= rows
    print("simultaneous two-label choices by independent rows", cases)


def fixtures(k):
    # Every ordered collection of nonempty disjoint groups, unused bits allowed.
    idx = range(k)
    pairs = list(combinations(idx, 2))
    histories = markers = contacts = gains = 0
    for l in range(1, k+1):
        for group in product(range(l+1), repeat=k):
            if not all(j in group for j in range(1, l+1)):
                continue
            histories += 1
            for step in range(1, l+1):
                z = [0]+[1024**(step+1-j) for j in range(1, step+1)]+[0]*(l-step)
                row = [z[j] for j in group]
                prices = {(i,j): -2*row[i] if group[i] == group[j] else 0 for i,j in pairs}
                block = sum(1 << i for i in idx if group[i] == step)
                markers += 1
                h = group.index(step)
                earlier = sum(1 << group.index(j) for j in range(1, step))
                free = sum(1 << i for i in idx if not 0 < group[i] < step)
                for change in (0, 1):
                    y = [v + change*((i % 3)-1) for i,v in enumerate(row)]

                    def p(i,j):
                        return prices[min(i,j),max(i,j)] + change*((i+j) % 5 - 2)

                    s = y[h]
                    local = [min(abs(p(i,h)), abs(p(i,h)+2*s)+abs(y[i]-s))
                             for i in idx if i != h]
                    triple = [min(abs(p(i,h)), abs(p(j,h)), abs(p(i,j)+2*s))
                              for i,j in pairs if i != h and j != h]
                    err = max([0]+local+triple+[p(i,j) for i,j in pairs])
                    assert 2*s - 8*(k+1)*err > s > 0
                    assert sum(1 << i for i in idx if i == h or p(i,h) < -s) == block
                    for a in range(1 << k):
                        x = (a & free) | earlier
                        members = [i for i in idx if x >> i & 1]
                        hits = (x & block).bit_count()
                        if not change:
                            residual = sum(z)-sum(y[i] for i in members)
                            residual -= sum(p(i,j) for i,j in combinations(members,2))
                            assert residual == s*(1-hits)**2
                            contacts += 1
                        if hits == 0:
                            assert s+sum(p(i,h) for i in members) > 0
                            gains += 1
                        if hits >= 2:
                            for i in members:
                                if block >> i & 1:
                                    assert y[i]+sum(p(i,j) for j in members if i != j) < 0
                                    gains += 1
    print("histories", histories, "prefixes with multiplicity", markers,
          "contact checks", contacts, "strict inequalities", gains)


def large():
    k, g, q = 65536, 65536**2, 64
    # Round the admissible weight downward to a multiple of 1/1024.
    w = 960 - (1024*15**q + 16**q - 1)//16**q
    assert (w-960)*16**q + 1024*15**q <= 0
    bits = ((1024+w)**k).bit_length()-1-10*k-32*q
    assert (1024+w)**k >= 2**bits*g**q*1024**k
    print("weight numerator", w, "width at least 2 to", bits)
    r = 16
    charge = sum(max(0, comb(n,r).bit_length()-1-2*r-3*32-32)
                 for n in range(k, 0, -r))
    print("one supplier per level, at least", charge, "physical choices")


if __name__ == "__main__":
    for b, q in ((2, 2), (2, 3), (4, 8)):
        all_items(4,b,q)
    lists()
    fixtures(5)
    large()
