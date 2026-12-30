"""Path and slot tests on the support of all matchings of a three-edge star."""
from itertools import permutations, product


def evaluate(w, capped=True, fix=None):
    values = [0, *w[:3]]
    edges, strict = {}, set()

    def cmp(x, y, name, low=False):
        if x != y:
            strict.add(name)
        val = (min if low else max)(x,y)
        return val, [b for b,v in enumerate((x,y)) if v == val]

    r, _ = cmp(w[3], -w[3], 'radius')
    for k,(i,j) in enumerate(((1,2),(0,3),(4,5))):
        x,y = values[i],values[j]
        a,b = (k,'m'),(k,'branch')
        m, take = cmp(x,y,a)
        edges[a] = [(i,j)[s] for s in take]
        if fix is not None and fix[0] == k:
            m = (x,y)[fix[1]]
        if not capped:
            values.append(m)
            edges[k+4] = [a]
            continue
        u, left = cmp(x,m-r,(k,0))
        v, right = cmp(y,m-r,(k,1))
        edges[(k,0)] = ([i] if 0 in left else [])+([a,'radius'] if 1 in left else [])
        edges[(k,1)] = ([j] if 0 in right else [])+([a,'radius'] if 1 in right else [])
        z, branches = cmp(u,v,b)
        edges[b] = [(k,s) for s in branches]
        t, cap = cmp(z,m+r,(k,'cap'),True)
        edges[(k,'cap')] = ([b] if 0 in cap else [])+([a,'radius'] if 1 in cap else [])
        values.append(t)
        edges[k+4] = [(k,'cap')]
    todo, reached = [6], set()
    while todo:
        u = todo.pop()
        if u not in reached:
            reached.add(u)
            todo.extend(edges.get(u,[]))
    return values[-1], strict, reached


def main():
    tested = old_active = 0
    fixes = set()
    for price in product(range(-2,3),repeat=3):
        center = tuple(v*64 for v in price)+(0,)
        base, strict, _ = evaluate(center)
        old, old_strict, _ = evaluate(center,False)
        assert base == old
        for fix in product(range(3),range(2)):
            fixed = evaluate(center,False,fix)[0]
            assert fixed == evaluate(center,True,fix)[0]
            if fixed != base:
                fixes.add(fix)
        for d in permutations((-3,-2,-1,1,2,3),3):
            for z in (-1,1):
                w = tuple(v+x for v,x in zip(center,d))+(z,)
                val, _, used = evaluate(w)
                old_val, _, old_used = evaluate(w,False)
                assert val == old_val
                assert not used & strict
                assert used & set(range(4)) == old_used & set(range(4))
                tested += 1
                old_active += bool(old_used & old_strict)
    assert len(fixes) == 6
    print("paths tested, original using a strict gate, new using one, slot failures:",
          tested, old_active, 0, len(fixes))


if __name__ == '__main__':
    main()
