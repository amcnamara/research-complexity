"""Replay the short-path programming sections on actual printed records."""
from collections import Counter
from itertools import permutations, product
from random import Random

from pins import const, copy, decode, encode, pair, value


def gate(i, j, table="0001"):
    if i < j:
        return pair(i, j, table)
    return pair(j, i, table[0] + table[2] + table[1] + table[3])


def clocked(t, d, neg):
    return gate(t, d, "0010" if neg else "0001") if t is not None else const(0)


def clock(S, P, length):
    ts = list(range(1, length+1))
    for i, t in enumerate(ts):
        S[t] = const(1) if not i else copy(ts[0]) if i == 1 else gate(ts[i-1],ts[i-2])
        if i+1 < length:
            P[t] = copy(ts[i+1])
    return ts


def all_clocks(S, P, ts):
    x, y = [0]*len(S), [0]*len(S)
    result = []
    for assignment in product((0, 1), repeat=len(ts)):
        for t, bit in zip(ts, assignment):
            x[t] = bit
        for t in ts:
            assert set(S[t][0] + P[t][0]) <= set(ts)
            y[t] = value(S[t], x)
        if all(value(P[t], y) == x[t] for t in ts):
            k = sum(assignment)
            assert all(x[t] == (j < k) and y[t] == (j <= k) for j, t in enumerate(ts))
            result.append((k, tuple(x), tuple(y)))
    assert [k for k, _, _ in result] == list(range(len(ts)))
    return result


class Sections:
    # Internally labels are zero based. D and the block bases use printed names.
    def __init__(self, m, r):
        self.m, self.r, self.D = m, r, 1 << r
        self.B = ((30+self.D)//self.D)*self.D
        self.blocks = [self.B+j*self.D for j in range(11)]
        assert self.B >= 31 and self.blocks[-1]+self.D-1 <= m
        self.rows = [d for d in range(30, m)
                     if not self.B <= d+1 < self.B+11*self.D]
        self.pins = list(product(self.rows, range(2), range(r)))
        self.n = len(self.pins)
        w = m.bit_length()
        self.offsets = [(side*m+d)*(6+2*w)+2+(f+1)*w-1-j
                        for side in (0,1) for d,f,j in self.pins]
        assert len(set(self.offsets)) == 2*self.n

    def controls(self):
        for i in self.pins:
            yield "P", (i,)
            yield "S", (i,)
        for i, j in permutations(self.pins, 2):
            yield "AND", (i, j)
            yield "XOR", (i, j)
            for e in self.pins:
                if e[0] not in (i[0],j[0]):
                    yield "triple", (i, j, e)

    def template(self, mode, selected):
        m, B = self.m, self.blocks
        S, P = [const(0)]*m, [const(0)]*m
        for d in self.rows:
            S[d] = P[d] = gate(B[0]-1, B[10]-1, "0111")
        if mode == "P":
            (d,f,j), = selected
            clock(S, P, 2)
            S[0], P[0] = copy(1,"10"), copy(2)
            S[3], P[3] = gate(d,3,"0010"), copy(3)
            for z in range(self.D):
                if (z >> j) & 1:
                    S[B[1]+z-1] = copy(1)
            names = [B[0]-1, B[10]-1]
            names[f] = B[1]-1
            P[d] = gate(*names,"0111")
            return S, P, []

        clock(S, P, 5)
        early = selected[2] if mode == "triple" else None
        # Each late test is labelled by its position in the ordered pair.
        groups = {}
        for k, (d,f,j) in enumerate(selected[:2]):
            groups.setdefault(d, {}).setdefault(f, []).append((k,j))
        combine = "0110" if mode == "XOR" else "0001"
        late = list(groups)
        S[0] = copy(late[0]) if len(late)==1 else gate(*late,combine)
        sensors = []
        if early:
            d, f, j = early
            groups[d] = {f: [(2,j)]}
        for slot, (d, fields) in enumerate(groups.items()):
            b = 2 if early and d == early[0] else 4
            names = [B[0]-1, B[10]-1]
            for f, tests in fields.items():
                names[f] = B[1+2*slot+f]-1
                for z in range(self.D):
                    w = names[f]+z
                    def observed(e):
                        bits = [((z >> j) & 1) ^ (e if early and k==0 else 0)
                                for k,j in tests]
                        return bits[0] if len(bits)==1 else int(combine[2*bits[0]+bits[1]])
                    u0, u1 = observed(0), observed(1)
                    if u0 != u1:
                        assert b == 4 and early
                        S[w], P[w] = clocked(2,early[0],u0), clocked(4,early[0],u0)
                    elif u0:
                        S[w] = const(1) if b==2 else copy(2)
                        P[w] = copy(b)
            S[d] = gate(*names, combine if len(fields)==2 else "0111")
            P[d] = gate(B[7+slot]-1,B[10]-1,"0111")
            back = b+2 if b==2 else None
            for w in range(B[7+slot]-1, B[7+slot]-1+self.D):
                S[w], P[w] = clocked(b,d,0), clocked(back,d,0)
            guards = []
            for neg in (0,1):
                a,v,g,u = range(6+8*slot+4*neg, 10+8*slot+4*neg)
                S[a], P[v] = gate(b,u,"0010"), copy(a)
                S[g], P[u] = clocked(v,d,neg), clocked(g,d,1-neg)
                S[v], P[a] = copy(b-1), copy(back) if back else const(0)
                S[u], P[g] = const(0), clocked(back,d,neg)
                guards.append((a,v,g,u))
            sensors.append((d,guards))
        return S, P, sensors

    def check(self, mode, selected, vectors):
        S,P,sensors = self.template(mode,selected)
        raw = list(encode(S)+encode(P))
        assert all(raw[i]=="0" for i in self.offsets)
        assert all(list(names)==sorted(names) for names,_ in S+P)
        clocks = all_clocks(S,P,range(1,3 if mode=="P" else 6))
        n, m = self.n, self.m
        picks = [self.pins.index(pin)+(n if mode=="P" else 0) for pin in selected]
        result = Counter()
        for data in vectors(picks):
            for offset,b in zip(self.offsets,data,strict=True):
                raw[offset] = str(b)
            half = len(raw)//2
            A = decode("".join(raw[:half]),m)
            B = decode("".join(raw[half:]),m)
            bits = [data[j] for j in picks]
            want = (bits[0] if len(bits)==1 else bits[0]^bits[1] if mode=="XOR"
                    else bits[0]&bits[1] if mode=="AND" else (bits[0]^bits[2])&bits[1])
            path = [(0,)*m]
            assert not any(value(row,path[0]) for row in B)
            for k,x0,y0 in clocks:
                # All non-clock coordinates are forced except independent feedback loops.
                x,y = list(x0),list(y0)
                if mode == "P":
                    y = [value(row,x) for row in A]
                    x = [value(row,y) for row in B]
                    good = []
                    for t in (0,1):
                        x[3] = t
                        y[3] = value(A[3],x)
                        if value(B[3],y)==t:
                            good.append(t)
                    if not good:
                        assert k == 1
                        continue
                    assert good == [0]
                    x[3] = y[3] = 0
                else:
                    # Predecessor address blocks depend at most on the early head.
                    # Two substitutions also cover a late pulse using the early bit.
                    for _ in range(2):
                        x = [value(row,y) for row in B]
                        for d,_guards in sensors:
                            y[d] = value(A[d],x)
                    x = [value(row,y) for row in B]
                    for d, guards in sensors:
                        possible = []
                        for z in (0,1):
                            x[d] = z
                            w = B[d][0][0]
                            y[w] = value(A[w],x)
                            if value(B[d],y) != z:
                                continue
                            solutions = []
                            for a,v,g,u in guards:
                                loop = []
                                for t in (0,1):
                                    x[u] = t
                                    y[a] = value(A[a],x)
                                    x[v] = value(B[v],y)
                                    y[g] = value(A[g],x)
                                    if value(B[u],y)==t:
                                        loop.append((t,x[v]))
                                solutions.append(loop)
                                if not loop:
                                    break
                            else:
                                assert all(len(loop)==1 for loop in solutions)
                                possible.append((z,[loop[0] for loop in solutions]))
                        assert len(possible)==1
                        x[d], choices = possible[0]
                        for (_,v,_,u), (t,e) in zip(guards,choices,strict=True):
                            x[u], x[v] = t,e
                    y = [value(row,x) for row in A]
                assert tuple(x)==path[-1] and x!=y
                assert all(value(s,x)==v for s,v in zip(A,y))
                assert all(value(p,y)==v for p,v in zip(B,x))
                path.append(tuple(y))
            assert path[-1][0]==want and len(path)==(3-want if mode=="P" else 6)
            result[want] += 1
        return result

    def replay(self, complete):
        rand = Random(12041)
        def vectors(picks):
            if complete:
                yield from product((0,1),repeat=2*self.n)
            else:
                for bits in product((0,1),repeat=len(picks)):
                    trial = [rand.randrange(2) for _ in self.offsets]
                    for j,b in zip(picks,bits):
                        trial[j] = b
                    yield trial
        result = Counter()
        controls = 0
        for mode,selected in self.controls():
            result.update(self.check(mode,selected,vectors))
            controls += 1
        print(self.m, self.r, self.n, complete, controls, result, flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    Sections(54,1).replay(True)
    Sections(55,1).replay(False)
    Sections(77,2).replay(False)
