"""Synthetic controls for stretch.md. No general endpoint search."""
from itertools import product


def small(m):
    h = 1 << (m-1)
    # A common padded layout can name two high coordinates or a suffix bit.
    for answer in (0,1):
        s0 = h if answer else h//2
        s = [s0]*(2*h)
        p = [0]*(2*h)
        assert [(x,y) for x,y in enumerate(s) if p[y] == x] == [(0,s0)]
    k = h//2
    s = [(2,1,1,0)[v//k]*k + v%k for v in range(2*h)]
    p = [(0,2,0,0)[v//k]*k + v%k for v in range(2*h)]
    assert {(x,y) for x,y in enumerate(s) if p[y] == x} == (
        {(z,2*k+z) for z in range(k)} | {(2*k+z,k+z) for z in range(k)})

    for locality in range(1,6):
        bits = min(locality,m-1)
        room = h >> bits
        for zero_only in (False,True):
            # Constant zero instead of OR gives the extreme positive difference.
            def g(x):
                return 0 if zero_only else int(bool(x & ((1<<bits)-1)))
            s = [(1-g(x))*h + x%h for x in range(2*h)]
            p = [g(x)*h + x%h for x in range(2*h)]
            assert p[0] == p[s[0]] == 0 != s[0]
            edges = [(x,y) for x,y in enumerate(s) if p[y] == x]
            a = sum(x < h <= y for x,y in edges)
            d = sum(y < h <= x for x,y in edges)
            assert len(edges) == a+d == h
            assert (a,d) == ((h,0) if zero_only else (room,h-room))


def counter(r):
    # Judge both proposals on every passing data word, including endpoints.
    # The local tests on a malformed word are protected by the triple lemma.
    top = r-1
    def label(x,j,carry):
        return ((top-j+carry)%2, tuple(x>>i & 1 for i in range(r)),
                tuple(int(carry and i == j) for i in range(r)),
                tuple(int(not carry and i == j) for i in range(r)),
                tuple(int(i <= j) for i in range(1,r)))

    def rules(word, backward):
        b,x,c,t,u = word
        stop = (t[top] and not x[top]) if backward else c[top] and x[top]
        X,C,T,U = [],[],[],[]
        for i in range(r):
            mid = c[i] and x[i]
            turn = t[i] and not x[i]
            if not backward:
                X.append((x[i] ^ c[i]) if i < top else (x[i] or c[i]))
                C.append((t[0] if not i else c[i-1] and x[i-1]) or (i == top and mid))
                T.append((c[i] and not x[i]) or (i < top and t[i+1]))
                if i:
                    U.append((u[i-1] and not t[i]) or (c[i-1] and x[i-1]))
            else:
                X.append((i < top and c[i+1]) or (x[i] and not t[i]))
                C.append((t[i] and x[i]) or (i < top and c[i+1]))
                T.append((c[0] if not i else t[i-1] and not x[i-1]) or (i == top and turn))
                if i:
                    U.append((u[i-1] and not c[i]) or (t[i-1] and not x[i-1]))
        return (b ^ (not stop), tuple(X),tuple(C),tuple(T),tuple(U))

    # Independent intended order. Each round clears the low ones, sets
    # the next zero if present and returns through the changed positions.
    order = [label(0,i,False) for i in reversed(range(r))]
    for value in range(1<<r):
        for j in range(r):
            order.append(label(value >> j << j,j,True))
            if not (value >> j & 1):
                order.extend(label(value+1,i,False) for i in reversed(range(j+1)))
                break
    assert len(order) == (1 << (r+2))-4
    legal = {label(x,j,c) for j in range(r) for x in range(0,1<<r,1<<j)
             for c in (True,False)}
    assert legal == set(order) and len(order) == len(legal)
    for i,w in enumerate(order):
        assert w[0] == i%2
        assert rules(w, False) == order[min(i+1,len(order)-1)]
        assert rules(w, True) == order[max(0,i-1)]
    return len(order)-1


def malformed():
    # All control fields, including bad tokens and thermometer words.
    total = 0
    for r in range(1,5):
        for t in product((0,1), repeat=4*r):
            b,x,c,a,u = t[0],t[1:r+1],t[r+1:2*r+1],t[2*r+1:3*r+1],(1,*t[3*r+1:],0)
            ok = all(u[i] >= u[i+1] and c[i]+a[i] <= 1
                     and (u[i] > u[i+1]) == bool(c[i] or a[i])
                     and not (u[i+1] and x[i])
                     and (not c[i] or b == (r-i)%2)
                     and (not a[i] or b == (r-1-i)%2)
                     for i in range(r))
            j = sum(u)-1
            assert ok == (u == (1,)*(j+1)+(0,)*(r-j) and sum(c)+sum(a) == 1
                          and c[j]+a[j] == 1 and not any(x[:j]) and b == (r-1-j+c[j])%2)
            total += 1
    return total


if __name__ == "__main__":
    for width in range(2,13):
        small(width)
    print("short, parallel and affine controls OK at widths 2 through 12")
    print("raw control words checked", malformed())
    print("alternating counter edge counts", [counter(r) for r in range(1,11)])
