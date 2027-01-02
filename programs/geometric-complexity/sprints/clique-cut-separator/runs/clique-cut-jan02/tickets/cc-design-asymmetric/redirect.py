"""Exact replay of the directed update in redirect.md. Uniform fillers are pooled."""

from collections import Counter
from itertools import combinations, product
from math import comb, prod


def edge(i, j):
    return (i, j) if i < j else (j, i)


def example(r, choice):
    k = 3*r
    edges = list(combinations(range(k), 2))
    if choice in ("zero", "pure", "mixture"):
        return {e: int(choice != "zero" and max(e) < r)
                + 2*int(choice == "mixture" and r <= min(e) and max(e) < 2*r)
                for e in edges}
    # Half one-hit and half two-hit, perturbed toward the formal 3/2 count.
    d = 1 << 40
    cells = [comb(r, 2), r*(k-r), comb(k-r, 2)]
    mass = 8*d*prod(cells)
    aa = mass//2 - int(choice == "strict")*mass//(8*d)
    ab = (r-1)*3*mass//2-2*aa
    bb = comb(r, 2)*mass-aa-ab
    return {(i, j): aa//cells[0] if j < r else bb//cells[2] if i >= r
            else ab//cells[1] for i, j in edges}


def moments(law, R):
    """One entry per nonfiller, and pooled totals for filler incidences."""
    h, z, cross = Counter(), Counter(), Counter()
    ff = 0
    for atom, p in law.items():
        left = R-len(atom)
        ff += comb(left, 2)*p
        for i in atom:
            h[i] += p
            cross[i] += left*p
        for e in combinations(sorted(atom), 2):
            z[e] += p
    return h, z, cross, ff


def check(choice, r=3):
    m, q = 3*r+2, r+2
    R, f = 2*m, 3*m-1
    T = list(range(m+1))
    a, c = T[:2]
    U = list(range(m+1, 3*m+1))
    J = U[::2]
    labels = T+U
    edges = list(combinations(labels, 2))
    E = f*(f-1)*(f-2)*r*(r-1)*(q-1)
    D = 4*(m+1)*m*2*m*(2*m-2)*f*(f-1)
    A = D << 180
    types = [[(i,) for i in T], list(combinations(T, 2)), list(product(T, U)),
             [(i, i+1, j) for i in J for j in U if j not in (i, i+1)]]
    base = Counter()
    for group in types:
        for atom in group:
            base[frozenset(atom)] += A//(4*len(group))
    law = base.copy()
    Y = example(r, choice)
    M = E*sum(Y.values())//comb(r, 2)
    b = {j: E*sum(x for e, x in Y.items() if l in e)//(r-1)
         for l, j in enumerate(J[:-2])}
    b.update(dict.fromkeys(J[-2:], M))
    y = {(J[i], J[j]): E*x for (i, j), x in Y.items()}
    y.update({(i, j): b[i] for i, j in combinations(J, 2) if j in J[-2:]})
    for j in J:
        law[frozenset([a, j])] -= b[j]
    law[frozenset([a])] += (q-1)*M
    law[frozenset([a, c])] += M
    law[frozenset([c])] -= M
    assert sum(law.values()) == A-M and min(law.values()) > 0
    h, z, cross, ff = moments(law, R)
    h.update(b)
    z.update(y)
    for i in J:
        cross[i] += (R-q)*b[i]
    ff += comb(R-q, 2)*M
    h0, z0, cross0, ff0 = moments(base, R)
    assert h == h0 and sum(cross.values())+2*ff == sum(cross0.values())+2*ff0
    assert sum(z.values())+sum(cross.values())+ff == comb(R, 2)*A
    branch, outer = Counter(), Counter()
    outside = 0
    for i in labels:
        child = Counter({atom: p for atom, p in law.items() if i in atom})
        if i in J:
            for j in J:
                if j == i:
                    continue
                v = y[edge(i, j)]//(q-1)
                child[frozenset([i, i+1, j])] += v
                child[frozenset([i, i+1, j+1])] -= (q-2)*v
                child[frozenset([i, j, j+1])] += (q-2)*v
            child[frozenset([i, i+1, a])] += (q-3)*b[i]
            child[frozenset([i, a])] -= (q-3)*b[i]
        assert min(child.values()) >= 0 and sum(child.values()) == h[i]
        for atom in child:
            # Each supported pattern hits every transversal once or twice.
            lo = len(atom.intersection(T))+sum({j, j+1} <= atom for j in J)
            hi = lo+sum(len({j, j+1} & atom) == 1 for j in J)
            assert 1 <= lo <= hi <= 2
        hh, zz, zf, f2 = moments(child, R)
        assert all(hh[j] == z[edge(i, j)] for j in labels if i != j)
        assert zf[i] == cross[i]
        branch.update(zz)
        outer.update(zf)
        outside += f2
    # Combined filler branches, each with a specified compulsory filler.
    residual = {e: R*z[e]-branch[e] for e in edges}
    assert min(residual.values()) > 0
    # Singleton totals in the sum over all filler children after deletion.
    total = A*(R-2)
    assert sum(cross.values())+2*ff == (R-1)*total
    other = {i: (R-2)*cross[i]-sum(x for e, x in residual.items() if i in e)
             for i in labels}
    remainder = ((R-2)*2*ff-sum(other.values()))//2
    assert min(other.values()) > 0 and remainder > 0
    assert all(outer[i]+other[i]+cross[i] == R*cross[i] for i in labels)
    assert outside+remainder+2*ff == R*ff
    # L1 change in the conditional loss is beneath the center atom margin.
    center = Counter({atom: p*(R-len(atom)) for atom, p in base.items()})
    hc, zc, oc, fc = moments(center, R-1)
    bound = sum(abs(v-zc[e]) for e, v in residual.items())
    bound += sum(abs(v-hc[i]) for i, v in cross.items())+2*abs(ff-ff0)
    bound += sum(abs(v-oc[i]) for i, v in other.items())+abs(remainder-fc)
    assert bound*f**3 < min(center.values())
    low = total
    for word in product(range(2), repeat=m):
        S = T+[j+1-x for j, x in zip(J, word)]
        loss = total-sum(cross[i] for i in S)+sum(residual[e] for e in combinations(S, 2))
        I = [i for i, x in zip(J, word) if x]
        expected = M-sum(b[i] for i in I)+sum(y[e] for e in combinations(I, 2))
        assert loss == R*expected
        low = min(low, loss)
    assert (low < 0) == (choice == "strict")
    assert low <= 0
    if choice == "pure":
        nonmates = sum(residual[e] for e in combinations(U, 2))
        mates = sum(residual[j, j+1] for j in J)
        assert nonmates-3*mates-comb(q, 2)*R*M == 2*(q-3)*q*M > 0
    return 2**m


if __name__ == "__main__":
    cases = ("zero", "pure", "mixture", "tie", "strict")
    print(sum(check(case) for case in cases), "transversal identities, five directed updates")
