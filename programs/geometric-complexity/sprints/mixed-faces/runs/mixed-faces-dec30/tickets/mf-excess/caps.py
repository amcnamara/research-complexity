"""A finite cap repair with signed correction directions and a guard row."""
from fractions import Fraction as F
from itertools import product

def tuples(n):
    return list(product((0, 1), repeat=n))

# p=m=2. The samples have all 32 atoms, one inconsistent cycle per
# label on the active one-bit relaxation, and one guard-only column.
atoms = list(product(range(2), tuples(2), tuples(2)))
points = atoms + [(0, None, None), (1, None, None), (None, None, None)]
literals = tuples(4)  # label, side, bit, prescription
slots = tuples(5)     # label, x-index, y-index, x-value, y-value
tests = list(product(product(range(2), tuples(2)), repeat=2))
eps = F(1, 1024)
share = F(1, len(literals)+1)
delta = F(1, 64)

def evaluate(pt):
    label, x, y = pt
    guard, off = label is None, x is None
    def lit(j, bank, a, q):
        if j != label:
            return F(0)
        return F(1, 2) if off else F((x, y)[bank][a] != q)
    M = {l:lit(*l) for l in literals}
    amb = {(j,b,a):min(M[j,b,a,0], M[j,b,a,1]) for j,b,a in tuples(3)}
    alpha = {(j,b):sum(amb[j,b,a] for a in range(2)) for j,b in tuples(2)}
    eta = [min(alpha[j,0],alpha[j,1]) for j in range(2)]
    # Guard has all selectors and selector products zero and Z all one.
    H = F(guard)
    lam = H+sum(eta)
    assert (lam > 0) == off
    R = {l: M[l]-amb[l[:3]]+lam/8 for l in literals}
    E = {(j,b): alpha[j,b]-eta[j] for j,b in tuples(2)}
    def cell(j,a,b,u,v):
        if j != label:
            return F(0)
        if off:
            return F((u ^ v) == (a*b), 2)
        return F((u,v) == (x[a], y[b]))
    C = {i:cell(*i) for i in slots}
    # Corrupt every cell on the non-atom samples, even at inactive labels.
    U = {i:C[i]+F(off)*(i[0]+1)*(i[1]+1)*(1+int(label == 0)*i[1]) for i in slots}
    incident = {(j,s,b,q): [i for i in slots if
                i[0] == j and i[1+s] == b and i[3+s] != q]
                for j,s,b,q in literals}
    Q = {l:R[l]-eps*sum(U[i] for i in incident[l]) for l in literals}
    assert min(*Q.values(), *R.values(), *E.values()) >= 0
    # Guard row is in the old list and costs zero norm on atoms.
    # Use two signed residual directions modulo this guard row.
    e = [F(off and label == 0) - F(off and label == 1),
         F(off and label == 0) + F(off and label == 1)]
    P = lam-delta*H
    B = [P-delta*sum(e), P+delta*e[0], P+delta*e[1]]
    assert min(B) >= 0
    avg = sum(B)/3
    assert avg == P and [(v-avg)/delta for v in B[1:]] == e
    checks = 0
    for test in tests:
        chosen = [(j,s,a,q[a]) for j,(s,q) in enumerate(test) for a in (0,1)]
        center = sum(E[j,s] for j,(s,_) in enumerate(test))+(avg+delta*H)/2
        supported = set()
        for l in chosen:
            center += (1-share)*R[l]+share*(Q[l]+eps*sum(U[i] for i in incident[l]))
            supported.update(incident[l])
        assert center == H+sum(M[l] for l in chosen)
        for a,b in tuples(2):
            exact = F(guard)
            raw = F(0)
            err = 0
            for j,(s,word) in enumerate(test):
                q = word[(a,b)[s]]
                i = (j,a,b,1-q,1) if s == 0 else (j,a,b,1,1-q)
                assert i in supported
                exact += (1-2*q)*C[i]
                raw += (1-2*q)*U[i]
                err -= (1-2*q)*(j+1)*(a+1)
            # The same signed identity after the center correction.
            corrected = raw + err*((2+a)*(B[2]-avg)+a*(B[1]-avg))/(2*delta) + (1+err)*H
            assert corrected == exact
            checks += 1
    return checks

if __name__ == "__main__":
    print("tested entries", sum(evaluate(pt) for pt in points))
