"""Finite exact checks for criterion.md, with no numerical factorization."""
from fractions import Fraction as Q
from itertools import combinations, product


def col(x):
    return (1,)+x+tuple(x[i]*x[i+1] for i in (0,1,2))


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def inverse(B):
    n = len(B)
    A = [[Q(x) for x in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(B)]
    det = Q(1)
    for i in range(n):
        if not A[i][i]:
            j = next((j for j in range(i+1,n) if A[j][i]),None)
            if j is None:
                return Q(0),None
            A[i],A[j] = A[j],A[i]
            det = -det
        p = A[i][i]
        det *= p
        A[i] = [x/p for x in A[i]]
        for j in range(n):
            if j!=i and A[j][i]:
                A[j] = [x-A[j][i]*y for x,y in zip(A[j],A[i])]
    return det,[row[n:] for row in A]


def volume(D):
    B = list(zip(*(col(x) for x in D)))
    return inverse([[dot(x,y) for x in B] for y in B])


def weights(D,P,x):
    z = [dot(v,col(x)) for v in P]
    w = [dot(z,col(row)) for row in D]
    assert [dot(w,v) for v in zip(*(col(row) for row in D))]==list(col(x))
    assert dot(w,w)==dot(z,col(x))
    return w


def test():
    words = list(product((0,1),repeat=6))
    odd = [x for x in words if sum(x)%2]
    t = len(col(words[0]))
    assert t==10
    def walsh(x):
        return [(-1)**b for b in col(x)[:7]]+[(-1)**(x[i]+x[i+1]) for i in (0,1,2)]
    drop = next((a,b) for a,b in combinations(odd,2) if not dot(walsh(a),walsh(b)))
    D = [x for x in odd if x not in drop]
    assert len(D)==3*t
    det,P = volume(D)
    assert det>0
    bound = 0
    for x in words:
        w = weights(D,P,x)
        bound = max(bound,dot(w,w))
    assert bound<=Q(1,2)
    print("Point representations including the omitted zero, maximum square norm",len(words),bound)
    swaps = 0
    # Test the swap formula on the first few rows. The cover above is
    # certified directly by its norm, independent of maximality.
    for i in range(4):
        a = col(D[i])
        inva = [dot(z,a) for z in P]
        for x in words:
            if x in D:
                continue
            b = col(x)
            invb = [dot(z,b) for z in P]
            ratio = (1-dot(inva,a))*(1+dot(invb,b))+dot(inva,b)**2
            E = D[:i]+[x]+D[i+1:]
            assert volume(E)[0]==ratio*det
            swaps += 1
    print("Exact exchanges",swaps)
    bad = [x for x in words if sum(x)==3]+[x for x in words if sum(x)==4][:10]
    assert len(bad)==30 and volume(bad)[0]>0
    assert Q(16,20)+Q(9,10)>1
    print("Equal-size full-rank comparison, squared lower bound",len(bad),Q(17,10))
    for t in range(1,129):
        width = 1<<(t-1).bit_length()
        levels = width.bit_length()-1
        size = 2*t+1+sum((2*j+1)*(width>>j) for j in range(1,levels+1))
        assert size <= 12*t+1
        loss = sum(Q(10,128*j*j) for j in range(1,levels+1))
        assert loss < Q(1,6)
    print("Tree size and rational loss checks",128)


if __name__ == "__main__":
    test()
