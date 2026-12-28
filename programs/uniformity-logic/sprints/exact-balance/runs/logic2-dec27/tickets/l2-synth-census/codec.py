"""Binary evaluation rows, per-table noise, and polynomial outer decoding."""
from itertools import combinations, product
from math import isqrt


def layout(n, cap):
    a = 4*cap*n
    q = next(i for i in range(a+1, 2*a+1)
             if all(i % j for j in range(2, isqrt(i)+1)))
    return q, 1 << (q-1).bit_length()


def bits(n, labels):
    return [(i >> j) & 1 for i in labels for j in range(n)]


def value(coeff, x, q):
    v = 0
    for c in reversed(coeff):
        v = (v*x+c) % q
    return v


def row(coeff, x, mask, q):
    return (value(coeff,x,q) & mask).bit_count() % 2


def solve(matrix, q, width):
    # Augmented matrix, allow free variables and reject inconsistency.
    pivots = []
    for j in range(width):
        h = len(pivots)
        i = next((i for i in range(h,len(matrix)) if matrix[i][j]), None)
        if i is None:
            continue
        pivots.append(j)
        matrix[h], matrix[i] = matrix[i], matrix[h]
        inv = pow(matrix[h][j], -1, q)
        v = [(u*inv) % q for u in matrix[h]]
        matrix[h] = v
        for k, old in enumerate(matrix):
            if k != h and old[j]:
                matrix[k] = [(a-old[j]*b) % q for a,b in zip(old,v)]
    if any(r[-1] for r in matrix[len(pivots):]):
        return None
    sol = [0]*width
    for j,r in zip(pivots,matrix):
        sol[j] = r[-1]
    return sol


def recover_symbols(received, length):
    # A(x) = received(x)*E(x), with E monic of degree e.
    q = len(received)
    e = q//4
    system = []
    for x,r in enumerate(received):
        p = [pow(x,i,q) for i in range(length+e)]
        system.append(p+[(-r*v) % q for v in p[:e]]+[r*p[e] % q])
    sol = solve(system,q,length+2*e)
    if sol is None:
        return None
    a, locator = sol[:length+e], sol[length+e:]+[1]
    quo = [0]*length
    for i in reversed(range(length)):
        quo[i] = a[i+e]
        for j,y in enumerate(locator):
            a[i+j] = (a[i+j]-quo[i]*y) % q
    if any(a) or any(v > 1 for v in quo):
        return None
    return quo


def recover(data, n, cap, t):
    q, Q = layout(n,cap)
    R = len(data)//(q*Q)
    assert R >= 1
    y = []
    for x in range(q):
        col = [sum(data[h*q*Q+x*Q+b] for h in range(R)) for b in range(Q)]
        def dist(z):
            return sum(R-c if (z & b).bit_count() % 2 else c
                       for b,c in enumerate(col))
        y.append(min(range(q),key=dist))
    p = recover_symbols(y,t*n)
    if p is None:
        return ()
    group = tuple(sum(p[i*n+j] << j for j in range(n)) for i in range(t))
    return group if tuple(sorted(set(group))) == group else ()


def test():
    profiles = messages = distances = corrupted = stress = 0
    for n,cap in [(1,2),(2,2),(3,3)]:
        q,Q = layout(n,cap)
        for a,b in combinations(range(q),2):
            assert sum(((a^b) & z).bit_count() % 2 for z in range(Q)) == Q//2
            profiles += 1
        for t in range(1,cap+1):
            table = []
            for labels in combinations(range(1 << n),t):
                p = bits(n,labels)
                symbols = [value(p,x,q) for x in range(q)]
                binary = [row(p,x,b,q) for x,b in product(range(q),range(Q))]
                assert not any(binary[i*Q] for i in range(q))
                table.append(binary)
                messages += 1
                # Push the polynomial stage to its own radius.
                for start in (0,q//3):
                    y = symbols.copy()
                    for j in range(q//4):
                        x = (start+j) % q
                        y[x] = (y[x]+x+1) % q if x < q-1 else (y[x]+1) % q
                    assert recover_symbols(y,len(p)) == p
                    stress += 1
                for R in (1,3):
                    half = R*q*Q + q*Q-1
                    padding = half-R*q*Q
                    W = 2*half
                    assert 4*R*q*Q >= W
                    E = W//128
                    # First edits dispersed across masks, then concentrate
                    # on changing a point to a competing symbol.
                    exposed = [h*q*Q+x*Q+b for x in range(q)
                               for h in range(R) for b in range(Q) if b % 2]
                    for bad in (range(E),exposed[:E]):
                        data = binary*R + [0]*padding
                        for idx in bad:
                            data[idx] ^= 1
                        assert recover(data,n,cap,t) == labels
                        corrupted += 1
            for f,g in combinations(table,2):
                assert 8*sum(a != b for a,b in zip(f,g)) > 3*q*Q
                distances += 1
    print("symbol pairs, messages, distances", profiles, messages, distances)
    print("edited data halves, polynomial radius tests", corrupted, stress)


if __name__ == "__main__":
    test()
