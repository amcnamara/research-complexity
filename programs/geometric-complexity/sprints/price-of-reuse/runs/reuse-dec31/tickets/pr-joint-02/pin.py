"""Exact checks of the private rows. Small banks here test the algebra separately."""
from fractions import Fraction as F
from itertools import product

d, m, t = 4, 3, 4
lam = 17**9
one, zero = (1, 0, 0, 0), (0,) * d
masks = list(product((0, 1), repeat=d))
leaves = [(a, masks[(i*3+2) % 16], masks[i ^ 3], (s, 0, 0, 1))
          for i, a in enumerate(masks) for s in (0, 1)]
labels = [(x, y) for x in masks for y in range(-1, m)
          if sum(x) <= 1 + (y == -1)]
def dot(a, x):
    return sum(i*j for i, j in zip(a, x))

def gap(a, g, j, x, y, u):
    v = dot(a, x) - u[g]
    return v*v if j == m else (v*(v+1)//2 - v*(y == j))

def row(path, w):
    # Elementary steps, omitting the last close. Each step has its inherited weight.
    return [(path[g], g, j, w[g, j])
            for g in range(t) for j in range(m+1-(g == t-1))]

def cost(r, v, x, y, u):
    # At anchors the same endpoint is used for the old negative and R copies.
    # The R face point uses the zero word. Include an old segment [0,3 E_x0],
    # allowing a losing endpoint in outside columns.
    history, old = v
    amount = F(0)
    for a, g, j, w in r:
        box = sum(max(0, (2-2*b if j == m else F(1,2)-b)*(2*h-1))
                  for b, h in zip(a, history[g]))
        amount += w*((2+2*lam)*(box+3*old*a[0]) + lam*gap(a,g,j,x,y,u))
    return amount

def anchors():
    for v in leaves:
        for x, y in labels:
            yield (v, 0), x, y, tuple(dot(a,x) for a in v)

def offlist():
    for i, a in enumerate(masks):
        for j in range(-1,m):
            v = (a, masks[15-i], a, masks[7 ^ i])
            yield (v, 1), masks[12 ^ i], j, (0, 2, 1, 3)

def mixed(test, v, i, j):
    def at(x, y):
        return test(((v,0), x, y, tuple(dot(a,x) for a in v)))
    e = tuple(int(a == i) for a in range(d))
    return at(e, j)-at(e, -1)-at(zero, j)+at(zero, -1)

def block(ell, s, anchors_list, others, tags):
    # The first two bits form the tag rectangle. The last two identify the block.
    code = (masks[5+ell], masks[9+s])
    rows = []
    for r, pair in enumerate(product((0,1), repeat=2)):
        first = pair + (ell,s)
        assert first not in tags
        tags.add(first)
        path = (first,) + (code if r < 2 else
                tuple(tuple(1-b for b in a) for a in code)) + ((1-s,1,0,0),)
        w = {(g,j): 8**((t-1-g)*(m+1)+m-1-j) +
             int(1 <= g <= 2 and j == g-1 and r in (0,2))
             for g in range(t) for j in range(m+1-(g == t-1))}
        row_list = row(path, w)
        assert all(a[-1] > 3*b[-1] for a,b in zip(row_list,row_list[1:]))
        # Predecessors normalized to most recent coefficient one.
        theta = row_list[-2][-1]
        rows.append(([(a,g,j,F(h,theta)) for a,g,j,h in row_list[:-1]],
                     theta, row_list))
    def eligible(q):
        v, _ = q[0]
        return v[0][ell] == 0 and v[-1][0] == s
    def seven(q):
        pre = tuple(cost(a,*q) for a,_,_ in rows)
        last = tuple(cost(rows[i][2],*q) for i in (0,3,1))
        return pre+last
    theta = tuple(r[1] for r in rows)
    def terms(col):
        w = tuple(x*z for x,z in zip(col,theta))
        return w, tuple(col[4+i]-w[j] for i,j in enumerate((0,3,1)))
    tab = {q:seven(q) for q in anchors_list+others}
    active = [q for q in anchors_list if eligible(q)]
    assert active
    wc = [terms(tab[q]) for q in active]
    assert min(min(c) for w,c in wc) > 0
    eps = min(c[i]/(2*(w[j]+1)) for w,c in wc for i,j in enumerate((0,3)))
    def tmp(w,c):
        u, v = c[0]-eps*w[0], c[1]-eps*w[3]
        return (u,v,u+v+eps*(w[1]+w[2]))
    delta = min(c[2]/(2*(tmp(w,c)[2]+1)) for w,c in wc)
    gamma = min(F(1,2)/(c[2]+1) for w,c in wc)
    def pack(q):
        w,c = terms(tab[q])
        u,v,r = tmp(w,c)
        z = gamma*(c[2]-delta*r)
        return w+(u,v,z)
    inside = {q:pack(q) for q in active}
    old = (1+2*lam)
    for q,col in tab.items():
        a,b,c,e,u,v,z = inside.get(q, (F(0),)*7)
        residuals = (0,)*7 if q in inside else col
        out = (a/theta[0],b/theta[1],c/theta[2],e/theta[3],
               (1+eps)*a+u,(1+eps)*e+v,b+delta*(u+v+eps*(b+c))+z/gamma)
        assert min((a,b,c,e,u,v,z)+residuals) >= 0
        assert tuple(x+y for x,y in zip(out,residuals)) == col
        assert 0 <= z <= old*(1-q[0][0][0][ell])
    checked = 0
    for v in leaves:
        if v[0][ell] or v[-1][0] != s:
            continue
        for i,j in product(range(d),range(2)):
            want = 1-2*code[j][i]
            assert mixed(lambda q:inside[q][6], v,i,j) == gamma*delta*eps*lam*want
            checked += 1
    return len(tab)*7, checked, {q:vals[-1] for q,vals in inside.items()}

def main():
    tags, nrows, nforce = set(), 0, 0
    aa, oo = list(anchors()), list(offlist())
    slots = {}
    for ell, s in product(range(2), repeat=2):
        nr,nf,slots[ell,s] = block(ell,s,aa,oo,tags)
        nrows += nr
        nforce += nf
    kept = 0
    for q in aa+oo:
        for ell, mask in product(range(2), masks):
            x,y = (slots[ell,s].get(q,0) for s in range(2))
            old = (1+2*lam)*(1-q[0][0][0][ell])
            assert x*y == 0 and old >= x+y
            beta = F(mask[ell],2)
            assert beta*(old-x-y)+beta*x+beta*y == beta*old
            kept += 1
    pairs = 0
    for k in range(1,13):
        e, u = F(1,2**(k+10)), 1-F(1,2**k)
        h = F(1,1-u*u)
        for b,c in [(1,u),(u,1),(e,0),(0,e)]:
            g = min(b,c)
            for x,y in [(h, -u*h),(-u*h,h),(h+2,h-1),(0,1)]:
                assert b*x+c*y == g*(x+y)+(b-g)*x+(c-g)*y
                pairs += 1
        assert h-u*h == F(1,1+u)
        assert (1+u)*(h-u*h) == 1
    print("private entries",nrows,"coded coordinates",nforce,"old terms",kept,
          "overlap identities",pairs)

if __name__ == "__main__":
    main()
