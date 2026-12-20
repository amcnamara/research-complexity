"""Exact binary joins, retention and empirical-label checks."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import log2


def call(law,z):
    return sum(w*max(x-z,0) for x,w in law.items())


def join(laws):
    pts = sorted(set([Q(0),Q(1)] + [z for law in laws for z in law]))
    mesh = set(pts)
    for a,b in zip(pts,pts[1:]):
        pairs = [(call(law,a),call(law,b)) for law in laws]
        for (u,v),(r,s) in combinations(pairs,2):
            if (u-r)*(v-s)<0:
                mesh.add(a+(b-a)*(u-r)/(u-r-v+s))
    mesh=sorted(mesh)
    heights=[max(call(law,z) for law in laws) for z in mesh]
    slope=[-1]+[(v-u)/(b-a) for u,v,a,b in
                zip(heights,heights[1:],mesh,mesh[1:])]+[0]
    result={x:v-u for x,u,v in zip(mesh,slope,slope[1:]) if v!=u}
    assert min(result.values())>0 and sum(result.values())==1
    assert all(call(result,z)==y for z,y in zip(mesh,heights))
    return result


def experiment(a,b):
    # P(label=1|S=0,1)=(a,b) at fair S
    law={}
    for u,v in ((a,b),(1-a,1-b)):
        if u+v>0:
            q=v/(u+v)
            law[q]=law.get(q,0)+(u+v)/2
    return law


def h(x):
    return -sum(z*log2(z) for z in (x,1-x) if z)


def joins():
    signals=[experiment(Q(a,5),Q(b,5)) for a in range(6) for b in range(a,6)]
    strict = checks = 0
    for a,b in combinations(signals,2):
        c=join([a,b])
        strict+=int(c!=a and c!=b)
        for z in set(a)|set(b)|set(c)|{Q(i,16) for i in range(17)}:
            assert call(c,z)==max(call(a,z),call(b,z))
            checks+=1
    print(checks,"call checks, strict joins",strict)
    join1=join([experiment(Q(1,2),0),experiment(0,Q(1,2))])
    assert join1=={0:Q(1,4),Q(1,2):Q(1,2),1:Q(1,4)}
    print("two labels, then full observation",.5+.5*h(.25))


def retention():
    # Randomized retention from a four-symbol posterior, then deterministic
    # binary action. Test simultaneous bounds even when successes differ.
    source={Q(j,3):Q(1,4) for j in range(4)}
    events=0
    for probs in product((Q(0),Q(1,2),Q(1)),repeat=4):
        beta=sum(probs)/4
        if not beta or sum(x*p for x,p in zip(source,probs))!=2*beta:
            continue
        labels=[]
        for action in product((0,1),repeat=4):
            s=[sum(w*p for (x,w),p,y in zip(source.items(),probs,action)
                   if y==b) for b in range(2)]
            t=[sum(w*p*x for (x,w),p,y in zip(source.items(),probs,action)
                   if y==b) for b in range(2)]
            law={}
            for v,r in zip(t,s):
                if r>0:
                    law[v/r]=law.get(v/r,0)+r/beta
            labels.append(law)
            events+=1
        best=join(labels)
        for z in set(best)|set(source)|{Q(1,2)}:
            baseline=max(Q(1,2)-z,0)
            assert beta*(call(best,z)-baseline)<=call(source,z)-baseline
    print(events,"posterior subexperiments")


def pin():
    # Hidden fair bit S determines every coordinate. Two complementary
    # words each have exact half weight. Observations are uninformative.
    # Guess orientation from an independent fair bit and select exact
    # agreement. Before a pin, n local bit leaks cost one block bit.
    for n in range(2,130,2):
        for s,g in product((0,1),repeat=2):
            word=tuple((i+s)%2 for i in range(n))
            guess=tuple((i+g)%2 for i in range(n))
            event=word==guess
            assert all((b if event else 1-b)==a for a,b in zip(word,guess))
            assert word==tuple((i+word[0])%2 for i in range(n))
    print("64 hidden orientations, pin control")


if __name__=="__main__":
    joins()
    retention()
    pin()
