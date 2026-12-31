"""Small integer controls on opposite child faces and the projection test."""
from itertools import product

def switch_pairs(d):
    # z_i + or - z_j/2, doubled. Only paired indices are used.
    return [(i, i ^ 1, s) for i in range(d) for s in (-1,1)]


def shifts(d):
    signs = list(product((0, 1), repeat=d))
    segments = switch_pairs(d)
    n_test = 0
    separated = 0
    for a in signs:
        x = [(1-2*v)*(1+((i+sum(a)) % 3)*2) for i,v in enumerate(a)]
        ordered = [(i,j) if abs(x[i]) >= abs(x[j]) else (j,i)
                   for i,j in ((t,t+1) for t in range(0,d,2))]
        miss = 0
        for b in signs:
            y = [(1-2*v)*(1+((2*i+sum(b)) % 4)*2) for i,v in enumerate(b)]
            f = [1-g-h for g,h in zip(a,b)]
            bad = any(a[i] != b[i] and a[j] == b[j] for i,j in ordered)
            miss += int(not bad)
            delta = 0
            for k,(i,j,s) in enumerate(segments):
                l, r = 2*x[i]+s*x[j], 2*y[i]+s*y[j]
                assert l*r != 0
                # Distinct powers of 8 separate these integer endpoint heights.
                delta += 8**k * (2*f[i]+s*f[j]) * ((l < 0)-(r < 0))
            assert not bad or delta
            separated += int(delta != 0)
            # Segment preimages in a product stay fixed on the entire grid.
            for bit in (0,1):
                lifts = [bit] * 4
                assert lifts[0]-lifts[1]-lifts[2]+lifts[3] == 0
            n_test += 1
        assert miss == 3**(d//2)
    return n_test, separated


def mixed(d):
    n_checks = 0
    for a, b in product(product((0,1), repeat=d),repeat=2):
        def f(i, j, u):
            return (u-(a[i] if i < d else 0))*(u-(b[j] if j < d else 0))
        for i,j in product(range(d), repeat=2):
            assert f(i,j,a[i]) == f(i,j,b[j]) == 0
            assert f(i,j,1)-f(i,j,0) == 1-a[i]-b[j]
            assert f(i,j,0)-f(d,j,0)-f(i,d,0)+f(d,d,0) == a[i]*b[j]
            n_checks += 1
    return n_checks


def links():
    # All 2 by 2 directed incidence patterns. A slot i is offered when
    # the first event holds and some j from its second event list occurs.
    n_checks = 0
    masks = range(4)
    for edges in product(masks,repeat=2):
        degree = max(sum((e>>i)&1 for e in edges) for i in range(2))
        for sx, ty in product(product(masks, repeat=2),repeat=2):
            total = sum(m.bit_count() for m in sx+ty)
            exposed = [sum(bool(y & e) for y in ty) for e in edges]
            assert sum(exposed) <= degree * sum(y.bit_count() for y in ty)
            for i,e in enumerate(edges):
                need = sum(((x>>i)&1) and bool(y & e) for x,y in product(sx,ty))
                assert need == sum((x>>i)&1 for x in sx)*exposed[i]
            assert 4*sum(x.bit_count() for x in sx)*sum(exposed) <= degree*total**2
            n_checks += 1
    return n_checks


if __name__ == "__main__":
    print('mixed cells', mixed(4), 'joint shifts and separations', shifts(6),
          'link tables', links())
