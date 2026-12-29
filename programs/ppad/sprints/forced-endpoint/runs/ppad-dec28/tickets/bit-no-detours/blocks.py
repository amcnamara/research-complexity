"""Check the incidence diagram in construction.md on synthetic instances.

The graph here is the legal diagram after the trace and occupancy lemmas.
The independent pulse test enumerates all cursor, colour and row words.
"""
from collections import Counter
from itertools import product
from random import Random


def pulses(bits):
    """Walk the forward and backward local rules on a valid block."""
    B = len(bits)
    states = []
    cursor = (0,)*B
    row = tuple(bits)
    for i in range(B):
        states.append(("A",cursor,row,0))
        states.append(("E",cursor,row,row[0]))
        row = row[1:]+row[:1]
        cursor = (1,)+cursor[:-1]
    states.append(("A",cursor,row,0))
    assert cursor == (1,)*B and row == tuple(bits)
    for current, previous in zip(states[1:],states):
        phase,cursor,row,_ = current
        if phase == "A":
            assert previous == ("E",cursor[1:]+(0,),row[-1:]+row[:-1],row[-1])
        else:
            assert previous == ("A",cursor,row,0)
    return states


def try_bad_rows():
    total = 0
    for B in (1,2,4):
        words = list(product((0,1),repeat=B))
        for bits in words:
            expected = set(pulses(bits))
            actual = set()
            for a,u,r,c in product("AE",words,words,(0,1)):
                total += 1
                t = (1,)+u+(0,)
                if any(l < h for l,h in zip(t,t[1:])):
                    continue
                if a == "E" and u[-1]:
                    continue
                if c != (r[0] if a == "E" else 0):
                    continue
                if any(t[i] and not t[i+1] and r[j] != bits[(i+j)%B]
                       for i in range(B+1) for j in range(B)):
                    continue
                actual.add((a,u,r,c))
            assert expected == actual
    return total


def diagram(s,p,K,names,w,T):
    """Names are suffix positions from low to high, colour numbered m-1."""
    h = len(s)//2
    m = h.bit_length()
    assert len(s) == 1 << m and p[0] == p[s[0]] == 0 and s[0]
    k = min(K,m-1)
    selected = list(dict.fromkeys([i for i in names if i < m-1] + list(range(k))))[:k]
    mask = sum(1 << i for i in selected)
    assert len(selected) == k
    assert all(p[v] < h for v in range(h) if not v & mask)
    D = h-(h >> k)
    B = 1 << (m.bit_length()-1).bit_length()
    assert h % B == 0
    M = h//B
    source = ("U",)
    colour = {source:0, ("O",):0}
    edges = []
    old = {(x,y) for x,y in enumerate(s) if p[y] == x}
    old_delta = sum((y>=h)-(x>=h) for x,y in old)
    H = lambda x: ("H",x)
    J = lambda z: ("J",z)
    # The primary diagram contains no edge except the prefix and macro steps.
    # Check all labels, including old vertices without either port.
    for x in range(2*h):
        colour[H(x)] = int(x >= h)
    for z in range(M):
        colour[J(z)] = 0
    fwd,back = {},{}
    for x in range(2*h):
        if p[s[x]] == x:
            fwd[H(x)] = H(s[x])
        if s[p[x]] == x:
            back[H(x)] = H(p[x])
    back[H(0)] = J(M-1)
    for z in range(M):
        fwd[J(z)] = J(z+1) if z+1 < M else H(0)
        if z:
            back[J(z)] = J(z-1)
    assert {v:u for u,v in fwd.items()} == back and len(fwd) == len(back)

    def add(word, bit):
        assert word not in colour
        colour[word] = bit
        return word

    def path(labels):
        edges.extend(zip(labels,labels[1:]))

    path([("O",),*(add(("Z",j),0) for j in range(w+1)),J(0)])
    for u,v in fwd.items():
        segment = [u]
        if u[0] == "J":
            start = B*u[1]
            bits = [int(bool(x & mask) and (p[x] < h or s[p[x]] != x))
                    for x in range(start,start+B)]
            for phase,clock,row,bit in pulses(bits):
                segment.append(add((u,phase,clock),bit))
        segment.extend(add(("F",u,j),colour[u]) for j in range(w+1))
        segment.extend(add(("G",v,j),colour[v]) for j in reversed(range(w+1)))
        segment.append(v)
        path(segment)
    # Expand each move by the two lists of length (T-1)/2.  U is new.
    pre = edges
    edges = [(source,("O",))]
    for u,v in pre:
        path([u,*(add(("slot",u,j), colour[u if j <= T//2 else v])
                  for j in range(1,T)),v])
    out = dict(edges)
    inc = {y:x for x,y in edges}
    assert len(out) == len(inc) == len(edges)
    assert set(colour) - set(out) - set(inc) == {H(x) for x in range(2*h)
                                               if p[s[x]] != x and s[p[x]] != x}

    # Check the complete subdivision against the independent original list.
    # Every interior word has a unique incidence on each side.  Any leftover
    # cycle, including an empty loop, would fail the final equality.
    base = {x: H(x) if x else source for x in range(2*h)}
    images = set(base.values())
    consumed = set()
    for x,y in old:
        u = base[x]
        n = 0
        while True:
            assert u not in consumed
            consumed.add(u)
            n += 1
            u = out[u]
            if u in images:
                break
        assert u == base[y]
        extra = 1 + T*(w+2+M*(2*w+4+2*B)) if not x else 0
        assert n == extra+T*(2*w+3)
    assert consumed == set(out)
    for x,v in base.items():
        assert (v in inc, v in out, colour[v]) == (s[p[x]]==x,p[s[x]]==x,x>=h)
    crossed = [(u,v) for u,v in edges if colour[u] != colour[v]]
    assert len({u for e in crossed for u in e}) == 2*len(crossed)
    a = sum(colour[v] for _,v in crossed)
    d = len(crossed)-a
    assert (a,d) == (D+old_delta,D)
    answers = {colour[v] for v in (set(inc)^set(out))-{source}}
    assert answers and (len(answers)>1 or answers == {old_delta})
    return "mixed" if len(answers)>1 else str(old_delta)


def run():
    print("raw pulse words", try_bad_rows())
    small = Counter()
    for m in (1,2):
        n = 1 << m
        maps = list(product(range(n),repeat=n))
        for s,p in product(maps,repeat=2):
            if s[0] and p[s[0]] == p[0] == 0:
                small[m,diagram(s,p,m,list(range(m)),4,9)] += 1
    print("all small",sorted(small.items()))
    # In these fixtures S and P are full tables. Include disconnected
    # paths, an isolated vertex, reciprocal crossings and both mixed cases.
    for arcs in ([(0,1)], [(0,4),(5,6)], [(0,1),(2,4),(4,2)],
                 [(0,4),(1,2)], [(0,1),(2,4)]):
        s,p = list(range(8)),list(range(8))
        for x,y in arcs:
            s[x],p[y] = y,x
        s[7] = p[7] = 0
        print("control",arcs,diagram(s,p,3,(0,1,2),3,11))

    # Unary inputs with the parallel paths and the single edge in Section 5.
    for m in range(2,10):
        k = 1 << (m-2)
        s = [(2-x//(2*k))*k+x%k for x in range(4*k)]
        p = [2*k*((x//k)%2)+x%k for x in range(4*k)]
        assert {(x,y) for x,y in enumerate(s) if p[y] == x} == (
            {(x,2*k+x) for x in range(k)} | {(2*k+x,k+x) for x in range(k)})
        assert diagram(s,p,1,(m-2,),4,9) == "0"
        assert diagram([k]*(4*k),[0]*(4*k),1,(m-2,),4,9) == "0"
    print("unary input stretch pairs at widths 2 through 9 OK")

    # Generate bounded-locality tables with arbitrary ordered names, and fix
    # just the rows at the two source checks.  Width 9 uses multiple blocks.
    rng = Random(61)
    hist = Counter()
    for m in range(3,10):
        for K in range(1,4):
            for rep in range(2):
                def random_map(points):
                    vals = [0]*(1<<m)
                    for j in range(m):
                        names = rng.sample(range(m),rng.randrange(K+1))
                        if len(points) == 1 and j == 0 and not rep:
                            names = [0]
                        def key(x):
                            return sum(((x>>k)&1)<<z for z,k in enumerate(names))
                        row = [rng.randrange(2) for _ in range(1<<len(names))]
                        for x,b in points:
                            row[key(x)] = b>>j & 1
                        for x in range(1<<m):
                            vals[x] += row[key(x)]<<j
                    return vals,names
                target = rng.randrange(1,1<<m)
                s,_ = random_map([(0,target)])
                p,names = random_map([(0,0),(target,0)])
                hist[diagram(s,p,K,names,m.bit_length()+2,9)] += 1
            # Extreme OR/NOR example at the same locality.
            h = 1<<(m-1)
            k = min(K,m-1)
            names = rng.sample(range(m-1),k)
            mask = sum(1<<i for i in names)
            s = [x%h + h*int(not x & mask) for x in range(2*h)]
            p = [x%h + h*int(bool(x & mask)) for x in range(2*h)]
            hist[diagram(s,p,K,names,4,9)] += 1
    print("larger controls", sorted(hist.items()))


if __name__ == "__main__":
    run()
