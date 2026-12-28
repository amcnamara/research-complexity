"""Exact exchangeable masks, matching projections and tilted crossings."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod

alpha = Q(1, 4)


def layers(M, d):
    nodes = [0, 1]+[16*i*i for i in range(1, d+1)]
    assert nodes[-1] <= M
    weights = [Q(prod(-y for y in nodes[1:]),
                 prod(x-y for y in nodes if y != x)) for x in nodes]
    assert weights[0] == 1 and sum(weights) == 0
    assert 1 <= sum(w for w in weights if w > 0) <= Q(19, 15)
    for i in range(d+1):
        assert sum(w*x**i for x,w in zip(nodes, weights)) == 0
    D = prod(w.denominator*comb(M, x) for x,w in zip(nodes, weights))
    counts = [int(D*w) for w in weights]
    assert all(D*w == h for h,w in zip(counts, weights))
    norm = sum(max(0,c) for c in counts)
    unit = 1 << (norm-1).bit_length()
    signs = {}
    for s in (-1, 1):
        masses = [max(0, -s*c) for c in counts]
        masses[0] += unit-norm
        assert all(c % comb(M,x) == 0 for x,c in zip(nodes,masses))
        assert sum(masses) == unit
        signs[s] = {x: Q(c,unit) for x,c in zip(nodes,masses) if c}
    return signs, unit.bit_length()-1


def trace(P, M, t, j):
    # Probability for a particular string of t bits with j ones.
    return sum(p*Q(comb(M-t,h-j),comb(M,h)) for h,p in P.items()
               if j <= h <= M-t+j)


def statistics(P):
    minus, plus = P[-1], P[1]
    beta = (minus[0]-plus.get(0, 0))/2
    eta = (minus[0]+plus.get(0, 0))/2
    assert Q(15,76) < beta <= eta <= 1
    avg = {h:(minus.get(h,0)+plus.get(h,0))/2 for h in minus.keys() | plus.keys()}
    return beta, eta, avg, sum(v*h for h,v in avg.items())


def target(k, b, beta, eta):
    return ((1-alpha)*beta*comb(k-1,b-1)
            *(alpha*(1-alpha))**(k-1)*eta**(k-b))


def densities(k, b, beta, eta):
    # Sum over flags with the first row nonfull. Check the probabilities
    # used to choose its hidden sign and the idealized crossing gap.
    moment = diff = 0
    for flags in product((0, 1), repeat=k-1):
        j = sum(flags)
        mass = alpha**j*(1-alpha)**(k-1-j)
        tilt = (-1)**(k-b)*prod(x-alpha for x in flags)
        unit = 2*4**(k-1)
        assert (unit*(1+tilt)/2).denominator == 1 and abs(tilt) < 1
        moment += mass*tilt
        if j == b-1:
            diff += (1-alpha)*mass*tilt*beta*eta**(k-b)
    assert moment == 0 and diff == target(k, b, beta, eta) > 0


def exact(M, P, k, b):
    # For k=2,3, condition on the other masks and count exactly how many
    # coordinates need the first row to reach b. Keep all overlaps.
    beta, eta, avg, mean = statistics(P)
    def gap(t):
        return (trace(P[-1], M, t, 0)-trace(P[1], M, t, 0))/2
    changes = {0: Q(0), M: beta}
    ans = 0
    options = [(M, 1, alpha)]+[(h, 0, (1-alpha)*m) for h,m in avg.items()]
    for rows in product(options, repeat=k-1):
        tilt = (-1)**(k-b)*prod(f-alpha for _,f,_ in rows)
        weight = (1-alpha)*prod(m for _,_,m in rows)
        s, t = rows[0][0], (rows[1][0] if k == 3 else 0)
        # Vote histogram of the other rows.
        for j in range(max(0, s+t-M), min(s,t)+1):
            hist = [M-s-t+j, s+t-2*j, j]
            if any(hist[b:]):
                continue
            need = hist[b-1]
            if need not in changes:
                changes[need] = gap(need)
            mass = Q(comb(s,j)*comb(M-s,t-j),comb(M,t))
            ans += weight*mass*tilt*changes[need]
    assert abs(ans-target(k, b, beta, eta)) <= comb(k,2)*mean**2/M
    return ans


def check():
    projected = tilt_count = true_count = 0
    for d in range(1, 9):
        for M in (16*d*d+3, 64*d*d, 80*d*d):
            laws, bits = layers(M, d)
            beta, eta, avg, mean = statistics(laws)
            assert mean < 4*d and bits < (M+100)*(d+3)**3
            for t in range(d+1):
                for j in range(t+1):
                    a, b = (trace(laws[s],M,t,j) for s in (-1, 1))
                    assert a == b
                    projected += comb(t,j)
            assert trace(laws[-1],M,d+1,d+1) != trace(laws[1],M,d+1,d+1)
            for k in range(2, 9):
                for b in range(k//2+1,k+1):
                    densities(k,b,beta,eta)
                    tilt_count += 1
                    if k <= 3 and d <= 4:
                        assert exact(M,laws,k,b) > 0
                        true_count += 1
    return projected, tilt_count, true_count


if __name__ == "__main__":
    print("labeled projections, centered flags, exact joint gaps", *check())
