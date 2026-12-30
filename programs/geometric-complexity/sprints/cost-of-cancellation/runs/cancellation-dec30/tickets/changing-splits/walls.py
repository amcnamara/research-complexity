"""Finite checks of the wall inequalities, using integers only."""
from itertools import combinations, product


def make_display(n):
    return [x+tuple(a*b for a,b in combinations(x, 2))
            for x in product(range(2), repeat=n)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def walls(s):
    p = make_display(s)
    seen = set()
    for x,y in combinations(p,2):
        delta = tuple(a-b for a,b in zip(x,y))
        assert delta not in seen and tuple(-d for d in delta) not in seen
        seen.add(delta)
        a = [1-2*b for b in x[:s]]
        b = [1-2*b for b in y[:s]]
        u,v = sum(x[:s]),sum(y[:s])
        price = [-a[i]*v-b[i]*u-a[i]*b[i] for i in range(s)]
        price += [-a[i]*b[j]-a[j]*b[i] for i,j in combinations(range(s),2)]
        for z in p:
            predicted = -(u+dot(a,z[:s]))*(v+dot(b,z[:s]))
            assert dot(price,z)-u*v == predicted
            assert (predicted == 0) == (z in (x,y))
        for sign,word in [(1,x),(-1,y)]:
            # Integer scaling for a sufficiently small refinement.
            t = [c*(len(delta)+1)+sign*d for c,d in zip(price,delta)]
            assert all(dot(t,z)<dot(t,word) for z in p if z != word)
    return len(seen)


def cuts(f):
    p = make_display(f)
    edges = list(combinations(range(f),2))
    total = tight = 0
    for w in product(range(-2,3),repeat=len(edges)):
        # Multiply all prices by two.
        z = [-sum(v for e,v in zip(edges,w) if i in e) for i in range(f)]
        z += [2*v for v in w]
        assert sum(z) == 0
        vals = []
        for x in p:
            val = -sum(t for (i,j),t in zip(edges,w) if x[i]!=x[j])
            assert dot(z,x) == val
            vals.append(val)
        gap = sum(max(0,t) for t in z)-max(vals)
        assert 2*gap >= sum(map(abs,w))
        total += 1
        tight += int(any(w) and 2*gap == sum(map(abs,w)))
    return total,tight


def guards(n,s):
    labels = set(range(n))
    pairs = list(combinations(range(n),2))
    outside = [set(b) for b in combinations(labels,s)]
    missing = tests = 0
    for b in outside:
        free = [e for e in pairs if not b.intersection(e)]
        for sign in (-1,0,1):
            unary = {i: (-(s-1)*8+sign if i in b else 0) for i in labels}
            pair = {e:(16+sign if b.issuperset(e) else 0) for e in pairs}
            for j in b:
                assert unary[j]<0 and all(pair[tuple(sorted((j,i)))]>0 for i in b-{j})
            winners = {e for e in pairs if pair[e]==0}
            assert set(free) <= winners
            tests += 1
        for t in outside:
            if b == t:
                continue
            j = min(b-t)
            e = tuple(sorted((j,min(b-{j}))))
            assert not t.issuperset(e)
            for r,k,l in product((1,2,7),(1,3,5),(-8,-1,1,8)):
                assert -r*l != k*l
            missing += 1
    return tests,missing


if __name__ == "__main__":
    print("exposed directions", [walls(i) for i in range(2,6)])
    print("prices, nonzero sharp cases",cuts(4))
    print("signs, missing-label cases",guards(8,4))
