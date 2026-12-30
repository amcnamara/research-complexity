"""Check the additive-weight crossing construction on small rational examples.

The route here uses a fixed adjacent comparison schedule in place of AKS.
Save each switch choice and evaluate its actual linear word at every order.
"""
from itertools import product


def choices(x, bits, unit):
    word = []
    for h in reversed(range(bits)):
        gap = 2*(x-unit*2**h)+3*unit//2
        assert gap != 0 and gap != unit
        a = min(unit, max(0, gap))
        assert a in (unit, 0)
        x -= a*2**h
        word.append((a//unit, 2**h))
    return word


def rotate(z, d, M):
    assert abs(d) >= 1 and abs(z) < M
    return max(z+M*d, 0)-max(M*d, 0)


def swap(a, b, delta, M):
    left = b+rotate(a-b, delta, M)
    return left, a+b-left


def route(p, q, u, w, unit):
    s = [row[0] for row in w]
    v = [x-s[0] for x in w[0]]
    B = [sum(row[:k]) for row, k in zip(w, u, strict=True)]
    dec = [sum(bit*d for bit,d in choices(x, q.bit_length(), unit)) for x in B]
    assert dec == list(u)
    keys = [(p+1)*k+l+1 for l,k in enumerate(dec)] + [(p+1)*(j+1) for j in range(q)]
    sums = s + [0]*q
    qty = [unit]*p+[0]*q
    n = p+q
    tape = []
    M = 16*(n+1)*unit
    for j in range(n):
        for i in range(n-1-j):
            delta = keys[i+1]-keys[i]
            tape.append((i,delta))
            sums[i], sums[i+1] = swap(sums[i], sums[i+1], delta, M)
            qty[i], qty[i+1] = swap(qty[i], qty[i+1], delta, M)
            keys[i:i+2] = [min(keys[i:i+2]), max(keys[i:i+2])]
    assert all(x < y for x,y in zip(keys, keys[1:]))
    for i in range(1,n):
        qty[i] += qty[i-1]
        sums[i] += sums[i-1]
    for i, delta in reversed(tape):
        sums[i], sums[i+1] = swap(sums[i], sums[i+1], delta, M)
        qty[i], qty[i+1] = swap(qty[i], qty[i+1], delta, M)
    out = []
    for j in range(q):
        cw = choices(qty[p+j], p.bit_length(), unit)
        out.append(sums[p+j]+sum(d*rotate(v[j], 2*bit-1, M) for bit,d in cw))
    return out


def crossed(p, q):
    orders = list(product(range(q+1), repeat=p))
    unit = 256
    tests = 0
    for sign in (0, -1, 1):
        w = [[unit + sign*(l-1) + sign*j for j in range(q)] for l in range(p)]
        replay = {u: route(p, q, u, w, unit) for u in orders}
        for u in orders:
            for v in orders:
                for j in range(q):
                    C = sum(w[l][j] for l in range(p) if u[l] <= j)
                    expected = sum(w[l][j]*((u[l]<=j)-(v[l]<=j)) for l in range(p))
                    assert C-replay[v][j] == expected
                    tests += 1
    print("p,q, orders and ordered pair-column tests", p,q,len(orders),tests)


def cube():
    # Signed four-gate recurrence, including tied internal gates.
    N = [[0,0,0,0], [2,0,0,0], [-1,3,0,0], [1,1,-1,0]]
    b, c = [1000,200,30,5], [-3,4,-2,-3]
    bp = [a+d for a,d in zip(b,c,strict=True)]
    def vertex(w, bits):
        z = [0]*4
        for i in reversed(range(4)):
            width = w[i]+sum(N[j][i]*z[j] for j in range(i+1,4))
            if w != c:
                assert width > 0
            z[i] = width*bits[i]
        return z
    def dot(x,y):
        return sum(a*d for a,d in zip(x,y,strict=True))
    words = list(product((0,1), repeat=4))
    tests = 0
    for s in product((-1,0,1), repeat=4):
        h = [max(0,x) for x in s]
        price = [x-dot(row,h) for x,row in zip(s,N,strict=True)]
        opt = [w for w in words if all(not x or (x>0) == bit
               for x,bit in zip(s,w,strict=True))]
        for width in (b,bp):
            assert [w for w in words if dot(price,vertex(width,w)) == dot(width,h)] == opt
        for left,right in product(opt,repeat=2):
            for i in range(4):
                assert (vertex(bp,left)[i]+vertex(b,right)[i]
                        -vertex(bp,right)[i]-vertex(b,left)[i]
                        == vertex(c,left)[i]-vertex(c,right)[i])
            tests += 1
    print("compatible ordered pairs at 81 gap vectors", tests)


if __name__ == "__main__":
    crossed(3,3)
    crossed(4,3)
    cube()
    # Moving X_22 by one leaves the prediction unchanged when evaluating
    # the word of (2,1) at the charges of (2,2). The true difference moves.
    data = [[256]*2 for _ in range(2)]
    prediction = route(2,2,(2,1),data,256)
    data[1][1] += 1
    new = route(2,2,(2,1),data,256)
    assert prediction == new and new[1]-data[1][1] == -1
    print("mixed entry discrepancy", new[1]-data[1][1])
