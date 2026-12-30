"""Exact checks of the exchange and its control on finite test networks."""
from itertools import combinations
from collections import Counter


def threshold(z, j, s=1):
    # Equation (8) in doubled units.
    v = 4*(z-j*s)+3*s
    assert s > 0 and v != 0 and max(0,v) != 2*s
    return min(2*s, max(0,v))//2


def select(x, b, s):
    assert b in (0,s) and abs(x) <= 3*s
    u = 4*(2*b-s)
    assert u != 0 and x+u != 0
    return max(0,x+u)-max(0,u)


def first_graph(n):
    # Small substitute for (10)'s companion. For n >= 8 leave
    # complete bipartite holes of side floor(n/8) on disjoint groups.
    h = n//8
    for i,j in combinations(range(n),2):
        if not h or (i//h)^1 != j//h:
            yield i,j


def neighbors(i, n):
    # Each possible residual lies in one hole. Its vertices have
    # distinct nested nonempty sets of slots.
    return range(1+i%(2*(n//8)))


def control(src, dst, stats):
    n = len(src)
    assert sum(src) == sum(dst)
    red = [a > b for a,b in zip(src,dst)]
    blue = [a < b for a,b in zip(src,dst)]
    pairs = []
    for i,j in first_graph(n):
        use = (red[i] and blue[j]) or (blue[i] and red[j])
        pairs.append((i,j,int(use)))
        if use:
            red[i] = red[j] = blue[i] = blue[j] = False
    residual = [int(r or b) for r,b in zip(red,blue)]
    stats[sum(residual)] += 1
    assert sum(red) == sum(blue) <= n//8
    if n < 8:
        return pairs, residual, [], None
    slots = n//4
    edges = [(i,j) for i in range(n) for j in neighbors(i,n)]
    unmatched = residual.copy()
    selected = Counter()
    for _ in range(n):
        sizes = [0]*slots
        for i,j in edges:
            sizes[j] += unmatched[i]
        unique = [threshold(v,1)-threshold(v,2) for v in sizes]
        first = [flag*(1-threshold(sum(unique[:j]),1)) for j,flag in enumerate(unique)]
        assert sum(first) == int(any(unmatched))
        for i,j in edges:
            if first[j] and unmatched[i]:
                selected[i,j] += 1
                unmatched[i] = 0
    assert not any(unmatched)
    marked = [(i,j,selected[i,j]) for i,j in edges]
    a = [0]*slots
    b = [0]*slots
    for i,j,use in marked:
        a[j] += red[i]*use
        b[j] += blue[i]*use
    assert all(x+y<=1 for x,y in zip(a,b))
    return pairs, residual, marked, control(a,b,stats)


def apply(plan, vec, s):
    pairs, residual, marked, sub = plan
    x = list(vec)
    for i,j,use in pairs:
        f = use*s
        x[i],x[j] = (select(x[i],s-f,s)+select(x[j],f,s),
                     select(x[j],s-f,s)+select(x[i],f,s))
    if sub is None:
        return x
    y = [0]*(len(x)//4)
    for i,j,use in marked:
        y[j] += select(x[i],use*s,s)
    y = apply(sub,y,s)
    z = [select(a,(1-b)*s,s) for a,b in zip(x,residual)]
    for i,j,use in marked:
        z[i] += select(y[j],use*s,s)
    return z


def colors(src, dst):
    assert Counter(src) == Counter(dst)
    plans = []
    names = sorted(set(src))
    flags = {c:[int(t == c) for t in src] for c in names}
    for c in names[:-1]:
        target = [int(t == c) for t in dst]
        plan = control(flags[c], target, Counter())
        flags = {name:apply(plan, a, 1) for name,a in flags.items()}
        assert flags[c] == target
        plans.append(plan)
    assert flags == {c:[int(t == c) for t in dst] for c in names}
    return plans


def route(plans, x, s):
    for plan in plans:
        x = apply(plan, x, s)
    return x


def both_indices(plans, table, s):
    rows = [route(plans, x, s) for x in table]
    cols = [route(plans, x, s) for x in zip(*rows)]
    return [list(r) for r in zip(*cols)]


def all_masks(n):
    tests = 0
    stats = Counter()
    raw = [(i*3) % 7 - 3 for i in range(n)]
    for size in range(n+1):
        masks = [[int(i in m) for i in range(n)] for m in combinations(range(n),size)]
        for src in masks:
            for dst in masks:
                plan = control(src, dst, stats)
                indices = apply(plan, range(n), n)
                assert sorted(indices) == list(range(n))
                assert [src[i] for i in indices] == dst
                assert [indices[i] for i in indices] == list(range(n))
                assert all((indices[i] == i) == (src[i] == dst[i]) for i in range(n))
                assert apply(plan,raw,1) == [raw[i] for i in indices]
                tests += 1
    print("paired masks, residual size histogram including empty recursion", tests, dict(stats))


def nested():
    n = 32
    # The first eight vertices form a hole with four positions per side.
    src = [int(i < 4) for i in range(n)]
    dst = [int(4 <= i < 8) for i in range(n)]
    stats = Counter()
    plan = control(src,dst,stats)
    assert stats[8] == 1
    ids = apply(plan,range(n),n)
    assert sorted(ids) == list(range(n)) and [src[i] for i in ids] == dst
    table = [[n*min(i,j)+max(i,j) for j in range(n)] for i in range(n)]
    assert both_indices([plan],table,n*n) == [[table[i][j] for j in ids] for i in ids]
    print("nested simultaneous row and column routing", n, dict(stats))


if __name__ == "__main__":
    for s in range(1,6):
        for j in range(-5,6):
            for z in range(-7,8):
                assert threshold(z*s,j,s) == s*(z >= j)
    all_masks(8)
    nested()
