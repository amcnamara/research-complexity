"""Exact finite checks of cyclic rank comparisons and the prediction bounds."""
from itertools import product
from math import comb, prod


def small(b, ranks):
    # Count vectors suffice: all words in a block-count orbit are equivalent.
    def evaluate(c):
        positions = []
        g = []
        for p in range(b):
            for rank in range(1, b+1):
                if rank in ranks:
                    q = (p+ranks.index(rank)) % b
                    left, right = c[p] >= rank, c[b+q] >= rank
                    g.append(left or right)
                    positions.extend([left or right, left and right])
                else:
                    positions.extend([c[p] >= rank, c[b+p] >= rank])
        word = sum(int(v) << i for i,v in enumerate(positions))
        assert len(positions) == 2*b*b
        return word | (word << len(positions)), tuple(g)

    cube = {c:evaluate(c) for c in product(range(b+1), repeat=2*b)}
    edges = total = high = event = 0
    for c,(word,g) in cube.items():
        assert word.bit_count() == 2*sum(c)
        mass = prod(comb(b,v) for v in c)
        total += mass
        pivotal = 0
        for i,x in enumerate(c):
            if x:
                sub,h = cube[c[:i]+(x-1,)+c[i+1:]]
                assert (sub | word) == word and (sub ^ word).bit_count() == 2
                edges += 1
                if all(g):
                    triggers = []
                    for j,r in enumerate(ranks):
                        other = b+(i+j)%b if i < b else (i-b-j)%b
                        if c[other] < r:
                            triggers.append(r)
                    assert (not all(h)) == (x == max(triggers,default=0))
                    pivotal += x*int(not all(h))
        if all(g):
            high += mass
            if 8*pivotal >= 2*b*b:
                event += mass
    assert total == 2**(2*b*b) and 0 < event <= high
    for p in range(b):
        for j,r in enumerate(ranks):
            q = b+(p+j)%b
            c = [b]*(2*b)
            c[p] = c[q] = r-1
            g = cube[tuple(c)][1]
            assert g.count(False) == 1 and not g[p*len(ranks)+j]
            for z in (p,q):
                c[z] += 1
                assert all(cube[tuple(c)][1])
                c[z] -= 1
    return len(cube), edges, high, event


def noisy_count(n, ones, den):
    """Coefficients under independent flips with probability 1/den."""
    if n > 20:
        return coefficients(n,ones,den)
    poly = [1]
    for i in range(n):
        a,c = (1,den-1) if i < ones else (den-1,1)
        poly = [a*u+c*v for u,v in zip(poly+[0],[0]+poly)]
    assert sum(poly) == den**n
    assert poly == coefficients(n,ones,den)
    return poly


def coefficients(n,u,den):
    # Differentiate (1+D*z)^u (D+z)^(n-u), D=den-1, and clear factors.
    D = den-1
    prev,x = 0,D**(n-u)
    row = [x]
    for j in range(n):
        nxt,rem = divmod((u*D**2+n-u-j*(D**2+1))*x+(n-j+1)*D*prev,(j+1)*D)
        assert not rem and nxt >= 0
        prev,x = x,nxt
        row.append(x)
    assert sum(row) == den**n
    return row


def posterior():
    cases = 0
    for n in range(2,20):
        for a in (1,2,n,2*n):
            # Resampling probability 1/D, effective flip probability 1/(2D).
            D = 32*a
            den = 2*D
            # Reciprocal mask moment after scaling by (n+1)*D^n.
            num = sum(comb(n,h)*(D-1)**(n-h)*(n+1)//(h+1) for h in range(n+1))
            assert num == D**(n+1)-(D-1)**(n+1)
            law = [noisy_count(n-1,y,den) for y in range(n)]
            for rank in range(1,n+1):
                mean = 0
                for yi,y in product((0,1),range(n)):
                    # P[X_i=1, |X|=rank | Y], scaled by den**n.
                    p = (den-1 if yi else 1)*law[y][rank-1]
                    assert (n+1)*p**2*D**n <= 4*den**(2*n)*num
                    mean += comb(n-1,y)*p
                    cases += 1
                assert mean == comb(n-1,rank-1)*den**n
    return cases


def strips(s):
    b = 4*s*s
    low = b//2-3*s
    radius = 3*s//2
    row = [1]
    values = []
    restrictions = 0
    for n in range(b+1):
        if n:
            row = [1]+[u+v for u,v in zip(row,row[1:])]+[1]
        c = (n+1)//2
        best = sum(row[max(0,c-radius):c+radius+1])
        if n:
            assert 2*n*values[-1] <= (n+1)*best
        values.append(best)
        if 2*n < b:
            continue
        assert 3*best >= 2**n
        for l in range(n+1):
            assert (n-l+1)*(values[n-l] << l) <= (n+1)*best
        for z in range(b-n+1):
            if abs(2*z+n-b) > s:
                continue
            assert z+c-radius >= b//2-2*s
            assert low-z > 0 and 4*(low-z)+14*s >= b and low+s-1-z < n
            if s >= 18:
                assert 5*(low-z) >= b
            restrictions += 1
    return restrictions


def passing(s):
    b = 4*s*s
    ranks = range(b//2-3*s,b//2-2*s)
    tested = 0
    for a in (1,3,b//8,2*b):
        D = 32*a
        # Representative balanced and extremal imbalances from (3).
        for n,z in ((b,0),(b-s,0),(b-s,s),(b//2,b//4)):
            def passes(y,r):
                # y counts free ones after noise. Include the fixed ones.
                return (2*D*(y+z) - (2*(D-1)*r+2*z+n))**2 <= 4*b*D
            for y in range(n+1):
                size = sum(passes(y,r) for r in ranks)
                if size:
                    assert (size-1)**2*(D-1)**2 <= 4*b*D
            for r in ranks:
                law = noisy_count(n,r-z,2*D)
                hit = sum(p for y,p in enumerate(law) if passes(y,r))
                assert 2*hit >= (2*D)**n
                tested += 1
    return tested


if __name__ == "__main__":
    for b in (2,3):
        print("b, count vectors, edges, high words, pivotal words",b,*small(b,[1,2]))
    print("reverse cases",posterior())
    for s in (8,12,18,20):
        print("s, admissible (n,z), forward checks",s,strips(s),passing(s))
