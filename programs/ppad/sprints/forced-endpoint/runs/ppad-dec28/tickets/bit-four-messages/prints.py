"""Finite checks of the printed mutual edges and the common-successor test."""
from itertools import product, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bit-two-message-cut"))
from printed import Layout, ZERO, unary, binary, verified, inspect, value, bit, evaluate


def permute(x, pi):
    return sum(bit(x, j) << i for i, j in enumerate(pi))


def apply(pairs, d):
    return sum((bit(d,a)^bit(d,b)) << i for i,(a,b) in enumerate(pairs))


class Layout6:
    def __init__(self, p, n):
        self.p, self.n = p, n
        clock = self.clock = Layout(p,0)
        L = clock.L = 2*p+2
        clock.count = 1 << L
        base = clock.base = clock.m = clock.count+L
        clock.clock = list(range(clock.count,base))
        clock.colour_mask = sum(1 << (j-1) for j in range(3,L+1,2))
        self.S0, self.P0 = (clock.make((0,)*p,side) for side in (True, False))
        clock.controls(self.S0,self.P0)
        self.clocks = [clock.canonical(t) for t in range(L+1)]
        self.bank = [range(base+j*n,base+(j+1)*n) for j in range(6)]
        self.data = range(base,base+6*n)
        self.checks = [(base+6*n+3*i,3) for i in range(6*n)]
        self.filters = [(base+24*n+2*i,2) for i in range(n+1)]
        self.m = base+26*n+3

    def succ(self, D, X, Y, R):
        assert all(len(W) == self.p for W in (D,X,Y,R))
        S = self.S0+[ZERO]*(self.m-len(self.S0))
        for j,(W,t) in enumerate(((D,4),(D,3),(R,2),(R,3),(X,3),(Y,3))):
            for i,u in enumerate(self.bank[j]):
                mask = sum(bit(x,i) << (t-1+2*l) for l,x in enumerate(W))
                S[u] = unary(self.clock.name(mask >> 1))
                a,_ = self.checks[j*self.n+i]
                S[a] = binary(u,self.clock.name(mask),"0110")
                S[a+2] = binary(a+1,a+2,"0010")
        for b,_ in self.filters:
            S[b+1] = binary(b,b+1,"0010")
        return verified(S)

    def pred(self, F, G, H, K, pi, J):
        assert tuple(sorted(pi)) == tuple(range(self.n)) and 0 <= J <= self.p
        P = self.P0+[ZERO]*(self.m-len(self.P0))
        E,O,B,U,X,Y = self.bank
        for u in self.data:
            j,i = divmod(u-self.data.start,self.n)
            if j == 1:
                P[u] = unary(E[i])
            else:
                ref = O if j in (0,2) else E
                r,s = (F,None,G,G,H,K)[j][i]
                P[u] = binary(ref[r],ref[s],"0110")
            a,_ = self.checks[j*self.n+i]
            P[a+1],P[a+2] = unary(a),unary(a+2)
        for i,(b,_) in enumerate(self.filters):
            if i == self.n:
                P[b] = unary((self.clock.clock+[self.m-1])[2*J+2])
            else:
                P[b] = binary(Y[i],X[pi[i]],"0110")
            P[b+1] = unary(b+1)
        return verified(P)

    def factor(self, S, P):
        # All clock positions and subset values forced by Layout.controls.
        assert all(set(S[u][0]) <= set(range(self.clock.count))
                   and set(P[u][0]) <= set(self.data) for u in self.data)
        assert S[-1] == P[-1] == ZERO
        for a,w in self.checks+self.filters:
            allowed = set(range(self.data.stop)) | set(range(a,a+w)) | {self.m-1}
            assert all(set(M[u][0]) <= allowed for M in (S,P) for u in range(a,a+w))
        edges = set()
        for x,y in zip(self.clocks,self.clocks[1:]):
            y |= sum(value(S[u],x) << u for u in self.data)
            x |= sum(value(P[u],y) << u for u in self.data)
            for a,w in self.checks+self.filters:
                answers = []
                for bits in range(1 << w):
                    u = x | bits << a
                    v = y | sum(value(S[i],u) << i for i in range(a,a+w))
                    if all(value(P[i],v) == bit(u,i) for i in range(a,a+w)):
                        answers.append((u,v))
                if not answers:
                    break
                assert answers == [(x,y)]
            else:
                edges.add((x,y))
        return edges

    def test(self, s, p, exhaust=False):
        S,P = self.succ(*s),self.pred(*p)
        D,X,Y,R = s
        F,G,H,K,pi,J = p
        words = self.clocks.copy()
        flags = [True,True]
        for j,(d,x,y,g) in enumerate(zip(*s),1):
            for b,t,v in zip(self.bank,(4,3,2,3,3,3),(d,d,g,g,x,y),strict=True):
                words[2*j+t-2] |= v << b.start
            guard = j <= J and apply(G,d) == g
            flags.extend((guard and apply(F,d) == (D[j-2] if j > 1 else 0)
                          and permute(x,pi) == y,
                          guard and apply(H,d) == x and apply(K,d) == y))
        wanted = set()
        for x,y,f in zip(words[:-1],words[1:],flags,strict=True):
            assert evaluate(S,x) == y and (evaluate(P,y) == x) == f
            if f:
                wanted.add((x,y))
        if exhaust:
            assert self.factor(S,P) == wanted
        ends = inspect(S,P,wanted)
        switches = [t for t in range(1,len(words))
                    if flags[t-1] != (flags+[False])[t]]
        assert ends == {words[t] for t in switches}
        assert all(bit(words[t],0) == t%2 for t in switches)
        return tuple(switches)


def tiny():
    b = Layout6(1,2)
    pairs = ((0,1),)*2
    total = unique = red = 0
    counts = {}
    for s in product(product(range(4),repeat=1),repeat=4):
        for pi,J in product(permutations(range(2)),range(2)):
            t = b.test(s,(pairs,pairs,pairs,pairs,pi,J),True)
            total += 1
            counts[t] = counts.get(t,0)+1
            unique += len(t) == 1
            red += t == (3,)
    return total,unique,red,counts


def shared():
    # Prefix length two, two samples each of length two. Every six-bit
    # column occurs twice. One predecessor encodes both target blocks.
    n = 128
    b = Layout6(4,n)
    rows = tuple(sum(bit(i,j) << i for i in range(n)) for j in range(6))
    def names(W):
        return tuple((0, sum(bit(x,i) << j for j,x in enumerate(W)) or 64)
                     for i in range(n))
    markers = (rows[:4],rows[:2]+rows[4:])
    F = names((0,rows[0],rows[1],rows[2],rows[1],rows[4]))
    X0 = rows[:2]
    R0 = (1,2)
    same = tuple(range(n))
    swap = list(same)
    swap[0], swap[4] = swap[4],swap[0]
    swap = tuple(swap)
    assert all(permute(x,swap) == x for x in X0)
    def predecessor(target,guards,pi):
        y = tuple(permute(x,pi) for x in target)
        return F,names(R0+guards),names(X0+target),names(X0+y),pi,4
    def successor(u,x,guards):
        return markers[u],X0+x,X0+x,R0+guards
    unique = total = 0
    for g,h in product(range(2),repeat=2):
        target = (0,1,2,3)
        guards = (1,g,1,h)
        P = predecessor(target,guards,same)
        for u in range(2):
            for x in product(range(4),repeat=2):
                t = b.test(successor(u,x,(1,1)),P)
                assert (len(t) == 1) == (x[0] == target[2*u] or not guards[2*u+1])
                unique += len(t) == 1
                total += 1
    # Two different P prints against exactly the same S print.
    for u in range(2):
        S = successor(u,(1,3),(1,1))
        assert b.test(S,predecessor((0,0,0,0),(1,0,1,0),same)) == (7,)
        assert b.test(S,predecessor((0,0,0,0),(1,0,1,0),swap)) == (6,)
        # Restoring the later guard invalidates the opposite-colour test.
        assert b.test(S,predecessor((0,3,0,3),(1,1,1,1),same)) == (7,8,10)
    return total,unique


if __name__ == "__main__":
    print("slot enumeration",tiny())
    print("independent targets",shared())
