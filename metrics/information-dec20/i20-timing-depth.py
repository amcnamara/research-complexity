"""Small full-record enumeration for the sparse answer converse."""
from collections import defaultdict
from itertools import combinations, product
from math import log2, sqrt



def posterior(atoms,weights,key,i):
    rows=defaultdict(lambda: [0.,0.])
    for v,w in zip(atoms,weights):
        rows[key(v)][v[0][i]]+=w
    return {u:[a/sum(t) for a in t] for u,t in rows.items() if sum(t)>0}


def rel(p,q):
    return sum(a*log2(a/b) for a,b in zip(p,q) if a)


def trial(n,l,scheme):
    words=list(product([0,1],repeat=n))
    sets=list(combinations(range(n),l))
    mass=defaultdict(float)
    target={}
    atoms=[]
    base=[]
    keys=[]
    e=1/4
    for x,y,c,m,s in product(words,words,range(2),range(2),sets):
        pred=x[c] if scheme==0 else sum(x[c:])%2
        prob=(.875 if m==pred else .125)/(2**(n+1)*len(sets))
        for a,b in zip(x,y):
            prob*=1-e if a==b else e
        sub=tuple(x[i] for i in s)
        if scheme==0:
            z=tuple(m if i==c else y[i] for i in s)
        else:
            flip=(sum(y)+m+sum(s))%2
            z=tuple(y[i]^flip for i in s)
        key=(s,sub,z)
        atoms.append((x,y,c,m,s,z))
        base.append(prob)
        keys.append(key)
        mass[key]+=prob
        target[key]=(1/2)**l/len(sets)
        for a,b in zip(sub,z):
            target[key]*=.94 if a==b else .06
    alpha=sum(min(a,target[h]) for h,a in mass.items())
    budget=-log2(alpha)
    Q=[w*min(1,target[h]/mass[h])/alpha for w,h in zip(base,keys)]
    tol=1e-10
    assert abs(sum(Q)-1)<tol
    assert rel(Q,base)<=budget+tol
    costs=[0.]*len(atoms)
    sparse=[0.]*len(atoms)
    changed=defects=0.
    for i in range(n):
        full=lambda v: (v[0][:i],v[1],v[2],v[3])
        mixed=lambda v: (v[0][:i],v[1][i:],v[2],v[3])
        tilt=lambda v: full(v)+(v[4],)
        p=posterior(atoms,base,full,i)
        pm=posterior(atoms,base,mixed,i)
        q=posterior(atoms,Q,tilt,i)
        for j,(v,jmass) in enumerate(zip(atoms,Q)):
            ref=[1-e,e] if v[1][i]==0 else [e,1-e]
            orig=p[full(v)]
            assert max(abs(a-b) for a,b in zip(orig,pm[mixed(v)]))<tol
            alt=q[tilt(v)]
            changed+=jmass*rel(alt,ref)
            defects+=jmass*rel(alt,orig)
            price=rel(orig,ref)
            costs[j]+=price/n
            if i in v[4]:
                sparse[j]+=price/l
    assert changed<=budget+1+tol
    assert defects<=budget+tol
    E=lambda a,w: sum(x*y for x,y in zip(a,w))
    shift=E(sparse,Q)-E(costs,Q)
    assert shift<=log2(1/e)*sqrt(budget/l)+tol
    assert abs(E(sparse,base)-E(costs,base))<tol
    assert alpha*E(sparse,Q)<=E(costs,base)+tol
    return alpha,shift


if __name__=='__main__':
    cases=[trial(n,l,j) for n in [2,3,4,5] for l in range(1,n+1) for j in [0,1]]
    print(len(cases),'overlap and shift ranges')
    for a in zip(*cases):
        print(min(a),max(a))
