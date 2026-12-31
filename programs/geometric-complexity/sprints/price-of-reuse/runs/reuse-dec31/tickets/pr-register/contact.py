"""Exact finite checks for contact.md. No optimization software is used."""
from itertools import combinations, combinations_with_replacement, permutations, product

from alignment import column, dist, dot, words


def layout(d, t, m):
    r = d.bit_length()
    n = d + m + t*r
    def bit(g, s):
        return d + m + g*r + s
    def pair(i, j):
        return (min(i, j), max(i, j))
    def reading(g, A, j):
        def on(X):
            z = sum(A[i] for i in range(d) if i in X)
            z -= sum(2**s for s in range(r) if bit(g, s) in X)
            return z*z if j == m else z*(z+1)//2 - z*(d+j in X)
        f = {i:on({i}) for i in range(n)}
        f.update({(i,k):on({i,k})-f[i]-f[k] for i,k in combinations(range(n), 2)})
        return f
    def signs(w):
        return tuple(tuple(w[bit(g,1)] - 2*w[bit(g,0)] + w[pair(bit(g,1), i)]
                           for i in range(d)) for g in range(t))
    return bit, reading, signs


def verify_prices(d, t, m, paths):
    bit, read, signs = layout(d,t,m)
    masks = words(d)
    generators = list(product(range(t),masks))
    scans = mixtures = nodes = 0
    basis = {(g,A,j):read(g,A,j) for g,A,j in product(range(t),masks,range(m+1))}
    for P in paths:
        for h, A, order in product(range(t),masks,permutations(range(m))):
            branch = P[:h]+(A,)
            w = dict.fromkeys(basis[h,A,m], 0)
            previous = set(generators)
            previous_strict = set()
            for k, j in product(range(h+1),order+(m,)):
                w = {e:2*w[e] + basis[k,branch[k],j][e] for e in w}
                alpha = [[w[d+j,bit(g,0)] for j in range(m)] for g in range(t)]
                mu = [w[bit(g,0)] for g in range(t)]
                weights = [alpha[g]+[mu[g]] for g in range(t)]
                H = [sum(alpha[g])+2*mu[g] for g in range(t)]
                assert all(a >= 0 for row in weights for a in row)
                assert all(H[g] >= H[g+1] for g in range(t-1))
                strict = {(g,v) for g in range(t) for v in range(m+1) if weights[g][v]}
                strict |= {(g,-1) for g in range(t-1) if H[g] > H[g+1]}
                assert previous_strict <= strict
                previous_strict = strict
                nodes += 1
                mask = branch[k]
                diff = [mask[i]-P[k][i] for i in range(d)]
                T = [[H[g]*diff[i]*(g == k) for i in range(d)] for g in range(t)]
                I = [[(H[g]-mu[g])*diff[i]*(g == k) for i in range(d)] for g in range(t)]
                D = [[diff[i]*alpha[k][j] for j in range(m)] for i in range(d)]
                R = {(i,l):H[k]*(mask[i]*mask[l]-P[k][i]*P[k][l])
                     for i,l in combinations(range(d),2)}
                # Reference expansion is compared against Boolean differences.
                ref = {e:sum(weights[g][v]*basis[g,P[g],v][e]
                       for g,v in product(range(t),range(m+1))) for e in w}
                for i in range(d):
                    ref[i] += sum(row[i] for row in I)
                    for v in range(m):
                        ref[i,d+v] -= D[i][v]
                    for g,s in product(range(t),range(d.bit_length())):
                        ref[i,bit(g,s)] -= (2**s)*T[g][i]
                for e,b in R.items():
                    ref[e] += b
                assert w == ref
                price = signs(w)
                costs = {}
                for g,V in generators:
                    B = P[:g]+(V,)
                    costs[g,V] = sum(price[q][i]*(2*B[q][i] if q <= g else 1)
                                     for q,i in product(range(t),range(d)))
                    scans += 1
                best = min(costs.values())
                winners = {z for z,c in costs.items() if c == best}
                expect = {(k,mask)}
                if P[k] == mask:
                    expect |= {(g,V) for g,V in generators if g > k}
                assert winners == expect and winners <= previous
                previous = winners
                # Check all possible supports created by two optimal generators.
                # The cap values below are in doubled units.
                for mix in combinations_with_replacement(sorted(winners),2):
                    mixtures += 1
                    dev = [[sum(g == q and V[i] != P[q][i] for g,V in mix)
                            for i in range(d)] for q in range(t)]
                    a = [sum(V[i] for g,V in mix) for i in range(d)]
                    b = [sum(P[g][i] for g,V in mix) for i in range(d)]
                    for g in range(t):
                        if any(q < g for q,V in mix):
                            assert H[g] == 0
                        for i in range(d):
                            if dev[g][i] < 2:
                                assert T[g][i] == I[g][i] == 0
                            if dev[g][i]:
                                sign = 1-2*P[g][i]
                                assert T[g][i] == sign*H[g]
                                assert I[g][i] == sign*(H[g]-mu[g])
                    total = [sum(row[i] for row in T) for i in range(d)]
                    for (i,l), val in R.items():
                        for e,f in product(range(2),repeat=2):
                            if (a[l] if e else 2-a[l]) and (b[i] if f else 2-b[i]):
                                assert val == e*total[i]+f*total[l]
                    for v in range(m+1):
                        possible = set()
                        for i in range(d):
                            xval = D[i][v] if v < m else sum(row[i] for row in I)
                            if sum(row[i] for row in dev) < 2:
                                assert xval == 0
                            for g in range(t):
                                if dev[g][i]:
                                    gamma = alpha[g][v] if v < m else H[g]-mu[g]
                                    possible.update(((1-2*P[g][i])*xval,gamma))
                        assert len(possible) <= 1
    print(nodes, "prefixes,", scans, "base costs,", mixtures, "optimal pair mixtures")


def extended_products():
    """Test prices allowed by the cone, including sparse or tied stage weights."""
    d = m = t = 2
    U = 3
    M = d+U+2
    T = d*(2*M+2*U)
    kappa = 2*d+2*U+1
    masks = words(d)
    tested = 0
    for P in [((1,0),(0,1)),((0,0),(1,1))]:
        for B, flags, x, y, u in product(product(masks,repeat=t), masks, masks, masks,
                                         product(range(U+1),repeat=t)):
            col = column(P,B,flags,x,y,u)
            first = next((g for g in range(t) if not flags[g]), t)
            V = B[first] if first < t else (0,)*d
            for A in masks:
                if A == P[1]:
                    continue
                # Costs in doubled price units, at a deviation in stage two.
                for alpha, mu in [((0,0),1),((1,2),3),((0,5),0)]:
                    scale = sum(alpha)+2*mu
                    twice0 = scale
                    def target(a,g,beta,nu):
                        z = dot(a,x)-u[g]
                        return sum(f*(z*(z+1)-2*z*y[j]) for j,f in enumerate(beta))+2*nu*z*z
                    z = twice0*col['known',0,1]*2
                    z += sum(2*M*twice0*col['box',0,i] for i in range(d))
                    z += T*twice0*col['other',0]  # First flag coefficient zero by tie.
                    gap = 2*dist(A,P[1])-1
                    z += T*scale*(gap*col['early',1]+(gap-1)*col['late',1])
                    z += 2*sum(a*col['base',1,j] for j,a in enumerate(alpha))
                    z += 2*mu*(dot(V,x)-u[1])**2
                    for i,p in enumerate(A):
                        z += scale*col['refund',1,i,p]
                        if p == V[i]:
                            continue
                        z += scale*(2*M-kappa)*col['reserve',i,p]
                        z += scale*sum(col['data',i,p,j,q] for j,q in enumerate(A))
                        z += scale*(col['mask',i,p]+2*col['register',i,p])
                        z += sum(alpha)*col['empty',i,p]+2*mu*col['reserve',i,p]
                        z += sum(a*col['payload',i,p,j] for j,a in enumerate(alpha))
                    value = target(P[0],0,(0,twice0),0)+target(A,1,alpha,mu)
                    value += 2*M*(twice0*dist(B[0],P[0])+scale*dist(B[1],A))
                    value += T*(twice0*(1-flags[0])+scale*gap*flags[1])
                    assert z == value
                    tested += 1
    print(tested, "full gap entries at sparse, tied or closing prices")


if __name__ == "__main__":
    verify_prices(2,2,2,product(words(2), repeat=2))
    verify_prices(3,3,2,[((1,0,0),(1,1,0),(0,0,1)), ((1,1,1),(1,0,1),(0,0,0))])
    extended_products()
