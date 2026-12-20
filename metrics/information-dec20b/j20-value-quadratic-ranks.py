"""Exact checks of conditioning the phase sum and charging rank loss once."""
from itertools import product


def rank(rows):
    piv = {}
    for x in rows:
        while x:
            p = x.bit_length()-1
            if p not in piv:
                piv[p] = x
                break
            x ^= piv[p]
    return len(piv)


def main():
    # Three fixed equations on four bits, with translations by all quadratic forms.
    # 0b0011 denotes x0*x1. Values 1, 2, 4, 8 give the linear monomials.
    X = list(range(16))
    forms = [frozenset({3,12,1}),frozenset({6,1,8}),frozenset({9,2})]
    S = []
    for bits in range(64):
        S.append(frozenset(u for j,u in enumerate((3,5,6,9,10,12)) if bits>>j&1))

    def sign(q,x):
        return (-1)**sum(x&u==u for u in q)

    def polar(q,mask=15):
        return [sum((u^b)&mask for u in q if u.bit_count()==2 and u&b)
                for b in (1,2,4,8) if mask&b]

    V = {frozenset():()}
    for f in forms:
        for v,J in list(V.items()):
            V[v^f] = J+(f,)
    assert len(V)==8
    cells = sums = weights = 0
    for mask in X:
        W = {v for v in V if not any(t&mask for t in v)}
        reps = {min((w^v for w in W),key=lambda z:tuple(sorted(z))) for v in V}
        assert len(reps)*len(W)==len(V)
        for q in S:
            r = {v:rank(polar(v^q,mask)) for v in reps}
            a = min(reps,key=r.get)
            for v in reps:
                assert r[a]+rank(polar(a^v,mask))<=4*r[v]
                weights += 1
        for labels in product((1,-1),repeat=len(forms)):
            d = dict(zip(forms,labels))
            coeff = {v:1 for v in V}
            for v,I in V.items():
                for f in I:
                    coeff[v] *= d[f]
            keep = [x for x in X if all(sign(w,x)==coeff[w] for w in W)]
            full = [x for x in X if all(sign(f,x)==d[f] for f in forms)]
            for q in S:
                assert len(reps)*sum(sign(q,x) for x in full)==sum(
                    coeff[v]*sum(sign(v^q,x) for x in keep) for v in reps)
                sums += 1
            cells += 1
    return cells,sums,weights


if __name__=="__main__":
    print("cells, coset sums, nearest-rank charges", main())
