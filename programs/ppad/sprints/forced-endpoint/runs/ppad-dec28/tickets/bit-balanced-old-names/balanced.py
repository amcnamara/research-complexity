"""Small printed instances with three-coordinate zero supplies and balanced exchanges."""
from collections import Counter
from itertools import product, permutations

S,P=0,1
AND,XOR,D,OR,IMP="0001","0110","0010","0111","1101"
Q,T,B,F,R,RED=range(6)
low=6
ord0=32
ordinary=range(ord0,ord0+12)
cmp0=44
motion=48
bank=56
root=66
high=68
copies=92
core=copies+127

def put(m,h,i,a,b,op):
    assert a!=b
    if a>b:
        a,b,op=b,a,op[0]+op[2]+op[1]+op[3]
    m[h][i]=(a,b,op)

def both(m,i,a,b,op):
    for h in (S,P):
        put(m,h,i,a,b,op)

def build(kind="base",args=()):
    m=[[None]*core for _ in range(2)]
    holes=[]
    def zero():
        v=core+3*len(holes)+2
        holes.append(v)
        return v
    # Copied tag at the root, then six binary levels.
    for i in range(127):
        both(m,copies+i,T if not i else copies+(i-1)//2,zero(),XOR)
    supply=iter(range(copies+63,core))
    def tag():
        return next(supply)
    put(m,S,Q,tag(),Q,D)
    put(m,P,Q,tag(),B,AND)
    put(m,S,T,T,zero(),XOR)
    put(m,P,T,T,F,AND)
    put(m,S,B,tag(),Q,IMP)
    put(m,P,B,zero(),zero(),XOR)
    put(m,S,R,tag(),zero(),AND)
    put(m,P,R,R,zero(),XOR)
    put(m,S,F,tag(),high+19,XOR)
    put(m,P,F,F,zero(),XOR)
    both(m,RED,tag(),Q,D)
    # Two layers of pulse copies, restoring the same end of the edge.
    both(m,67,RED,zero(),XOR)
    # The second child of RED occupies the last spare low coordinate.
    both(m,31,RED,zero(),XOR)
    for i in range(low,31):
        both(m,i,tag() if i>=26 else zero(),zero(),XOR)
    for i in range(high,copies):
        both(m,i,tag() if i>=88 else zero(),zero(),XOR)
    for i in range(4):
        both(m,cmp0+i,tag() if i.bit_count()%2 else zero(),zero(),XOR)
    for i in range(8):
        k=i%4
        active=k.bit_count()%2==int(i<4)
        both(m,motion+i,(67 if i<4 else 31) if active else zero(),zero(),XOR)
    for i in range(bank,bank+4):
        put(m,S,i,tag(),i if kind=="batch" else high+17,AND)
        put(m,P,i,i,zero(),XOR)
    # Reserved OR and XOR gates use two different dedicated zero names.
    for i in range(60,67):
        put(m,S,i,low+16+(i-60)//4,high+18+(i-60)//4,XOR if i<64 else OR)
        put(m,P,i,i,zero(),XOR)
    for i in ordinary:
        both(m,i,i-1 if i>ord0 else low,i+1 if i<43 else high,D)

    def clear(indices):
        u=set(indices)
        for i in sorted(u):
            both(m,i,low+1+(i-ord0),high+1+(i-ord0),D)
        for i in ordinary:
            if i not in u and (i+1 in u or i-1 in u):
                both(m,i,low+1+(i-ord0),high+1+(i-ord0),D)

    if kind=="pair":
        picks,setting=args
        clear(range(34,38))
        put(m,S,F,34,36,XOR)
        for j,((h,a,c,g,d),val) in enumerate(zip(picks,setting)):
            i=34+2*j
            v=cmp0+(0 if a==0 else 1<<(1-d))
            x=v+(val<<d)
            y=v+((1-val)<<d)
            put(m,h,i,*( (x,high+15) if not a else (26+j,x) ),D)
            put(m,1-h,i,i,high+15,D)
            put(m,c,i+1,*( (y,88+j) if not g else (low+15,y) ),D)
    if kind=="move":
        # Four rows per adjacent pair. Each map sees two odd and two even.
        clear(range(34,42))
        for j in range(8):
            i=34+j
            start=2*(j//4)
            odd=start+1-start.bit_count()%2
            for h in (S,P):
                def address(c):
                    return motion+4*c+(odd^int(j%4>=2)^int((j//4,j%2,h,c) in args))
                put(m,h,i,address(0),address(1),D)
    if kind=="batch":
        h,c,left,right=args
        clear(range(34,42))
        for j in range(8):
            i=34+j
            address=bank+(right if j%2 else left)[j//2]
            put(m,h,i,*( (address,high+13+j//4) if not c else (26+j//2,address) ),D)
            put(m,1-h,i,i,high+15+j//4,D)
        for j in range(4):
            put(m,S,60+j,34+2*j,35+2*j,XOR)
        for j in range(3):
            put(m,S,64+j,60+2*j,61+2*j,OR)
        put(m,S,F,root,high+19,XOR)
    assert all(x is not None for line in m for x in line)
    used=Counter(x for line in m for a,b,_ in line for x in (a,b))
    return complete(m,used)

def complete(m,used):
    # Relabel each final occurrence of a placeholder by its own zero supply.
    refs=[(h,i,p) for h in (S,P) for i in range(core) for p in (0,1) if m[h][i][p]>=core]
    missing=[i for i in range(core) for _ in range(4-used[i])]
    assert len(refs)==len(missing),[(i,v) for i,v in used.items() if v>4]
    n=core+3*len(refs)
    for line in m:
        line.extend([None]*(n-core))
    for j,((h,i,p),external) in enumerate(zip(refs,missing)):
        u=core+3*j
        v,w=u+1,u+2
        row=list(m[h][i])
        row[p]=w
        m[h][i]=tuple(row)
        put(m,S,u,u,w,AND)
        put(m,S,v,u,w,AND)
        put(m,P,u,u,v,D)
        put(m,P,v,u,v,D)
        put(m,S,w,v,w,AND)
        put(m,P,w,v,external,AND)
    return m

def encode(m):
    k=(len(m[0])-1).bit_length()
    return "".join(f"{a:0{k}b}{b:0{k}b}{op}" for line in m for a,b,op in line)

def read(m,template):
    text=encode(m)
    n=len(template[0])
    w=(n-1).bit_length()
    size=2*w+4
    assert len(text)==2*n*size
    rules=[[],[]]
    loads=Counter()
    for h in (S,P):
        for i in range(n):
            j=(h*n+i)*size
            a=int(text[j:j+w],2)
            b=int(text[j+w:j+2*w],2)
            op=text[j+2*w:j+size]
            assert a<b<n and op==template[h][i][2]
            assert op[:2]!=op[2:] and op[::2]!=op[1::2]
            rules[h].append((a,b,tuple(map(int,op))))
            loads.update((a,b))
    assert sorted(loads.values())==[4]*n
    for u in range(core,n,3):
        v,w=u+1,u+2
        f,g=(S,P) if m[S][u][2]==AND else (P,S)
        assert m[f][u]==m[f][v]==(u,w,AND)
        assert m[g][u]==m[g][v]==(u,v,D)
        assert m[f][w]==(v,w,AND)
        assert m[g][w][0]<core and m[g][w][1:]==(v,AND)
    return rules

def edges(m,template,batch=False,witness=False,low_stop=26,ports=()):
    rules=read(m,template)
    n=len(m[0])
    def apply(h,x):
        return tuple(op[2*x[a]+x[b]] for a,b,op in rules[h])
    z=(0,)*n
    assert apply(P,z)==z and apply(S,z)==tuple(int(i==B) for i in range(n))
    assert apply(P,apply(S,z))==z
    # All plug positions are forced zero on a mutual pair. The remaining
    # recurrence in the unchanged ordinary rows starts with positive zero.
    guessed=[(P,T),(P,Q)]+([(P,j) for j in range(bank,bank+4)] if batch else [])
    if witness:
        guessed.append((P,R))
    guessed.extend(ports)
    known={(h,i) for h in (S,P) for i in range(core,n)}.union(guessed)
    for i in ordinary:
        for h in (S,P):
            a,b,op=m[h][i]
            if low<=a<low_stop or (a==i-1 and (1-h,a) in known):
                known.add((h,i))
    order=[]
    rest=[(h,i) for h in (S,P) for i in range(core) if (h,i) not in known]
    while rest:
        todo=[]
        for h,i in rest:
            a,b,op=rules[h][i]
            if (1-h,a) in known and (1-h,b) in known:
                order.append((h,i,a,b,op))
                known.add((h,i))
            else:
                todo.append((h,i))
        assert len(todo)<len(rest),todo[:12]
        rest=todo
    got=set()
    for values in product((0,1),repeat=len(guessed)):
        bit=[[0]*n for _ in range(2)]
        for (h,i),v in zip(guessed,values):
            bit[h][i]=v
        for h,i,a,b,op in order:
            bit[h][i]=op[2*bit[1-h][a]+bit[1-h][b]]
        x,y=tuple(bit[P]),tuple(bit[S])
        if apply(S,x)==y and apply(P,y)==x:
            got.add((x,y))
    assert (z,apply(S,z)) in got
    got.remove((z,apply(S,z)))
    assert all(x[Q]!=y[Q] for x,y in got)
    assert {x for x,y in got if x[Q]}=={y for x,y in got if y[Q]}
    return got

def difference(x,y):
    return sum(a!=b for a,b in zip(x,y))

def tests():
    t=build()
    n=len(t[0])
    counts=Counter()
    # Exhaust the two settings, both columns and maps of each exchange
    # and both digit levels. Cycle through the second partner types.
    menu=list(product(range(2),repeat=5))
    for j,pick in enumerate(menu):
        for other in (menu[j^31],menu[(j+1)%32],pick):
            prints={}
            for a,b in product((0,1),repeat=2):
                m=build("pair",([pick,other],(a,b)))
                extra=edges(m,t)
                assert len(extra)==2*(a!=b)
                assert all(x[34]==y[34]==a and x[36]==y[36]==b for x,y in extra)
                prints[a,b]=encode(m)
                counts["exchanges"]+=1
            assert difference(prints[0,0],prints[1,1])==4
            assert difference(prints[1,0],prints[1,1])==2
    base=build("move")
    ref=edges(base,t)
    for choice in product(range(2),repeat=4):
        m=build("move",{choice})
        actual=edges(m,t)
        assert len(actual)==2 and len(actual&ref)==1
        (x,y),=(actual-ref)
        (a,b),=(ref-actual)
        assert difference(x+y,a+b)==1
        assert difference(encode(m),encode(base))==2
        counts["single endpoint moves"]+=1
    for u in product((0,1),repeat=8):
        moves={(i//4,(i//2)%2,i%2,0) for i,on in enumerate(u) if on}
        m=build("move",moves)
        actual=edges(m,t)
        assert len(actual)==2
        assert difference(encode(m),encode(base))==2*sum(u)
        for x,y in actual:
            h=S if x[Q] else P
            z=y if h==S else x
            for k in range(8):
                j=k//4
                assert z[34+k]==int(k%4<2 and (j,k%2,h,0) not in moves)
        counts["joint endpoint settings"]+=1
    pool=list(permutations(range(4)))
    for h,col in product(range(2),repeat=2):
        prev=None
        for index,left in enumerate(pool):
            for right in (left,pool[(index+5)%24]):
                m=build("batch",(h,col,left,right))
                if prev is not None:
                    assert all(m[v][i]==prev[v][i] for v in (S,P) for i in range(n)
                               if v!=h or i not in range(34,42))
                prev=m
                passing={bits for bits in product((0,1),repeat=4)
                         if any(bits[a]!=bits[b] for a,b in zip(left,right))}
                actual=edges(m,t,True)
                assert len(actual)==2*len(passing)
                assert {x[bank:bank+4] for x,y in actual}==passing
                counts["permutations"]+=1
    print(n,"coordinates,",4*n,"reads,",len(encode(t)),"bits, all old uses exactly four")
    print(dict(counts))

if __name__=="__main__":
    tests()
