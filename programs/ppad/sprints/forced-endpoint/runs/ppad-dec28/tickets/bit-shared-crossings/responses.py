"""Exhaust the local counting inequality and test attainability of the tree bound."""
from itertools import product
from collections import Counter


def gates():
    unary = list(product(range(2), repeat=2))
    hist = Counter()
    for g in product(range(2), repeat=4):
        def combine(a, b):
            return tuple(g[2*a[x]+b[y]] for x,y in product(range(2),repeat=2))
        for a, b in product(unary,repeat=2):
            root = combine(a,b)
            core = {tuple(u[z] for z in root) for u in unary}
            left = {combine(u,b) for u in unary}
            right = {combine(a,v) for v in unary}
            hist[len((left | right)-core)] += 1
    assert sum(hist.values()) == 256 and max(hist) == 4
    return dict(sorted(hist.items()))


def xor_tree(p):
    # Each perturbation is at a separate, initially zero pin.
    # Encode each Boolean function by the bits of its whole truth table.
    full = (1 << (1 << p)) - 1
    def join(lo,hi):
        if hi-lo==1:
            base = sum(((x >> lo)&1) << x for x in range(1 << p))
            faults = []
        else:
            mid = (lo+hi)//2
            a,A = join(lo,mid)
            b,B = join(mid,hi)
            base = a ^ b
            faults = [v ^ b for v in A] + [a ^ v for v in B]
        return base, faults + [0,full]
    f,D = join(0,p)
    tab = [f,f^full]+D
    assert len(set(tab)) == len(tab) == 4*p


def dag_check(nodes, inputs, owners, side):
    # All fixed pins are zero here. Each row is a pair of indices and
    # one of the sixteen binary truth tables. Repeated wires count twice.
    uses = [0]*len(owners)
    crossing = set()
    first = len(inputs)
    for i,(a,b,g) in enumerate(nodes, first):
        for v in (a,b):
            uses[v]+=1
            if owners[v]!=owners[i]:
                crossing.add(v)
    assert uses[-1]==0 and all(uses[:-1])
    extra = sum(k-1 for k in uses[:-1])
    cuts = crossing | {v for v,k in enumerate(uses) if k>1}
    assert extra == len(nodes)+1-first
    assert len(cuts)+1 <= len(crossing)+extra+1
    assert sum(uses[i] for i in cuts)<=len(crossing)+2*extra
    done = set()
    def tree(v):
        assert v not in done
        done.add(v)
        if v<first:
            return ([v],0)
        a,b,_ = nodes[v-first]
        def sub(i):
            return ([],1) if i in cuts else tree(i)
        x,p = sub(a)
        y,q = sub(b)
        return (x+y,p+q)
    capacity = 0
    for v in cuts|{len(owners)-1}:
        pins,p = tree(v)
        assert all(owners[i]==owners[v] for i in pins)
        capacity += 4*p-1 if p else 1
    assert len(done)==len(owners)
    def response(i):
        answer = []
        for j in [None]+[k for k in inputs if owners[k]!=side]:
            d = [int(k==i or k==j) for k in inputs]
            for a,b,g in nodes:
                d.append(g >> (2*d[a]+d[b]) & 1)
            answer.append(d[-1])
        return tuple(answer)
    choices = [None]+[i for i in inputs if owners[i]==side]
    return len({response(i) for i in choices})-1,capacity


def dags():
    # Exhaust three pins and three gates with a single surplus edge.
    # Enumerate the shapes with distinct ordered operands modulo swapping
    # and keep every pin and gate connected to the output. Vary all owners.
    pins = list(range(3))
    shapes = []
    for e in product(*[[(a,b) for a in range(i) for b in range(a)]
                       for i in range(3,6)]):
        if set(sum(e,()))==set(range(5)):
            shapes.append(e)
    checked=0
    for edges in shapes:
        for g in product((1,2,4,6,7,8,9,11,13,14), repeat=3):
            nodes = [(a,b,t) for (a,b),t in zip(edges,g)]
            for places in product(range(2),repeat=3):
                owners = [0,0,1]+list(places)
                x,t = dag_check(nodes,pins,owners,0)
                y,u = dag_check(nodes,pins,owners,1)
                assert t==u and x+y<=t
                checked+=1
    return len(shapes),checked


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("additional templates", gates())
    for k in range(1,13):
        xor_tree(k)
    print("tight XOR examples through twelve ports")
    print("shapes, circuits", dags())
