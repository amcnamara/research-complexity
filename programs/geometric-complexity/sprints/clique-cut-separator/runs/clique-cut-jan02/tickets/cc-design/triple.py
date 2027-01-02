"""Pair corrections, shared deletion rule and boundary controls. Exact arithmetic only."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from controls import field_size, moments  # noqa: E402


def falling(m, j):
    return prod(range(m-j+1, m+1))


def verify_system(mu, W, correction):
    """Kurz (4),(5), including the equations on zero pairs. Same blocks in all slots."""
    count = 0
    for i, j in product(mu, repeat=2):
        assert sum(mu[t]*W[i, t] for t in mu) == 1
        assert correction[i, j] == correction[j, i]
        value = 0
        for t in mu:
            ratio = 1+correction[i, j]+correction[j, t]+correction[i, t]
            signed = W[i, t]*W[j, t]*ratio
            assert W[i, j]*signed >= 0
            value += mu[t]*signed
        assert value == 1
        count += 1
    return count


def group_data(groups, s):
    m = len(groups)
    assert m >= s >= 2
    g = {i: j for j, block in enumerate(groups) for i in block}
    assert all(sum(block.values()) == 1 for block in groups)
    mu = {i: w/m for block in groups for i, w in block.items()}
    assert len(g) == sum(map(len, groups)) and min(mu.values()) > 0
    w = Q(m, m-1)
    W = {(i, j): w if g[i] != g[j] else Q(0) for i, j in product(mu, repeat=2)}
    h = {i: s*p for i, p in mu.items()}
    z = {(i, j): s*(s-1)*mu[i]*mu[j]*W[i, j] for i, j in W}
    assert all(sum(z[i, j] for j in mu) == (s-1)*h[i] for i in mu)
    return g, mu, W, h, z


def group_paths(groups, s):
    """Check every reachable group subset once, and every positive outgoing edge."""
    transitions = 0
    eqns = 0
    for level in range(s-2):
        for active in combinations(groups, len(groups)-level):
            m, size = len(active), s-level
            g, mu, W, h, z = group_data(active, size)
            c = Q((m-1)**2, m*(m-2))
            b = (c-1)/3
            corr = {(i, j): b if W[i, j] else Q(m-1, m)-1-2*b for i, j in W}
            eqns += verify_system(mu, W, corr)
            children = {}
            for i in mu:
                new = active[:g[i]]+active[g[i]+1:]
                _, _, _, ch, cz = group_data(new, size-1)
                for j in mu:
                    assert h[i]*ch.get(j, 0) == z[i, j]
                for j, l in W:
                    pair = mu[j]*mu[l]*W[i, j]*W[i, l]*W[j, l]*c
                    assert (size-1)*(size-2)*pair == cz.get((j, l), 0)
                children[i] = cz
                transitions += 1
            for pair in W:
                assert sum(mu[i]*child.get(pair, 0) for i, child in children.items()) == (
                    Q(size-2, size)*z[pair])
    return transitions, eqns


def parity(s):
    k = 3*s
    core = frozenset(range(6, 6+s-3))
    groups = [{2*i: Q(1, 2), 2*i+1: Q(1, 2)} for i in range(3)]
    groups += [{i: Q(1)} for i in sorted(core)]
    _, _, _, h, z = group_data(groups, s)
    triples = []
    for parity_bit in (0, 1):
        law = {frozenset(2*i+t for i, t in enumerate(word)) | core: Q(1, 4)
               for word in product((0, 1), repeat=3) if sum(word) % 2 == parity_bit}
        sh, sz = moments(law, k)
        assert all(sh[i] == h.get(i, 0) for i in range(k))
        assert all(v == z.get(e, 0) for e, v in sz.items())
        triples.append(sum(v for a, v in law.items() if {0, 2, 4} <= a))
    assert triples == [Q(1, 4), Q(0)]
    assert prod(groups[i][2*i] for i in range(3)) == Q(1, 8)
    return group_paths(groups, s)


def two_hits(r):
    a, b, u = r, 2*r, r-2
    p, q = Q(2, r*a), Q(u, r*b)
    cross = Q(r, r-1)
    aa = cross*Q(a, 2*(a-1))
    bb = cross*Q((u-1)*b, u*(b-1))
    raw = [falling(a, j)*falling(b, 3-j)*p**j*q**(3-j)*aa**comb(j, 2)
           * cross**(j*(3-j))*bb**comb(3-j, 2) for j in range(4)]
    true = [Q(falling(2, j)*falling(u, 3-j), falling(r, 3)) for j in range(4)]
    ratio = [m/v for m, v in zip(true, raw)]
    assert 0 < ratio[0] < ratio[1] == ratio[2] == Q((r-1)**2, r*(r-2))
    assert ratio[0] == ratio[1]*(1-Q(1, (u-1)**2))/(1-Q(1, (b-1)**2))
    x = ratio[0]/sum(comb(3, j)/raw[j] for j in range(4))
    fixed = [m+(-1)**(3-j)*x for j, m in enumerate(true)]
    assert min(fixed) > 0 and x < true[2]/3
    assert all(fixed[j]+fixed[j+1] == true[j]+true[j+1] for j in range(3))
    mult = [m/v for m, v in zip(fixed, raw)]
    assert mult[3]-3*mult[2]+3*mult[1]-mult[0] == 0
    # Loss on A in the child after a B reveal.
    loss = 1-2+comb(r-1, 2)*fixed[2]*r/u
    assert loss == -comb(r-1, 2)*x*r/u < 0
    if r == 5:
        assert x == Q(243, 37310) and loss == Q(-243, 3731)
    if r <= 8:
        mu = {i: p if i < a else q for i in range(a+b)}
        density = [bb, cross, aa]
        baa, bbb = (mult[3]-1)/3, (mult[0]-1)/3
        pair = [bbb, (mult[2]-1-baa)/2, baa]
        W = {(i, j): density[(i < a)+(j < a)] if i != j else Q(0)
             for i, j in product(mu, repeat=2)}
        corr = {(i, j): pair[(i < a)+(j < a)] for i, j in W}
        for i in mu:
            mass = sum(mu[j]*W[i, j]**2 for j in mu)
            adj = sum(mu[j]*W[i, j]**2*corr[i, j] for j in mu)
            corr[i, i] = (1-2*adj)/mass-1
        verify_system(mu, W, corr)
    return x, loss


def proper(r, eps):
    """One exchangeable law at length r-1, with all its restrictions."""
    m = r-1
    a = Q(3, 2)
    aa = Q(1, 2)-eps/8
    b = r-a
    ab = (r-1)*a-2*aa
    bb = comb(r, 2)-ab-aa
    z = [aa/comb(r, 2), ab/(2*r*r), bb/comb(2*r, 2)]
    assert min(z) > 0 and z[0] < a/r and z[2] < b/(2*r)
    assert 2*aa+a-a*a == (1-eps)/4 > 0
    assert 1-a+aa == -eps/8
    p2 = aa*Q(r-2, r)
    p1 = a*Q(r-1, r)-2*p2
    laws = [1-p1-p2, p1, p2, Q(0)]
    assert min(laws[:3]) > 0
    delta = min(laws[0], laws[2]/3)/2
    laws = [p+delta*step for p, step in zip(laws, (-1, 3, -3, 1))]
    assert min(laws) > 0 and sum(laws) == 1
    assert sum(p*j for j, p in enumerate(laws))/m == a/r
    for j in range(3):
        observed = sum(p*falling(i, j)*falling(m-i, 2-j) for i, p in enumerate(laws))
        assert observed/falling(m, 2) == [2*bb, ab, 2*aa][j]/falling(r, 2)
    if eps == 0:
        # This traded law hits three A labels at positive rate even at a genuine tie.
        child_loss = 1-(r-1)*ab/(r*(r-1))/(b/r)
        child_loss += comb(r-1, 2)*sum(
            p*falling(i, 2)*(m-i) for i, p in enumerate(laws))/falling(m, 3)/(b/r)
        assert child_loss < 0
    return z


def main():
    t, e = 0, 0
    for groups, s in [([{i: Q(1)} for i in range(12)], 4),
                      ([{2*i: Q(1, i+2), 2*i+1: Q(i+1, i+2)} for i in range(6)], 5)]:
        count, eqns = group_paths(groups, s)
        t, e = t+count, e+eqns
    for s in range(3, 8):
        count, eqns = parity(s)
        t, e = t+count, e+eqns
    print("Group transitions", t, "equations including zero pairs", e)
    for r in range(3, 129):
        harmonic = sum((Q(1, i) for i in range(3, r)), Q())
        bound = min(Q(9*r, 2)-5, 4*r-5+2*harmonic)
        assert (3*r-1 < bound) == (r >= 4)
    for r in range(5, 129):
        two_hits(r)
    print("Two-hit fits", 124, "r=5 mass and B-child loss", *two_hits(5))
    width = field_size(5)
    for r in range(4, 129):
        for eps in (Q(0), Q(1, r)):
            proper(r, eps)
    for exp in (3, 37, 257, 2048):
        z = proper(5, Q(1, 2**exp))
        scale = lcm(*(v.denominator for v in z))
        for v in z:
            y = int(v*scale)
            assert (y+7).bit_length() <= width and (y+7)-7 == scale*v
    print("Proper-extension cases", 254, "including four negative bit depths")


if __name__ == "__main__":
    main()
