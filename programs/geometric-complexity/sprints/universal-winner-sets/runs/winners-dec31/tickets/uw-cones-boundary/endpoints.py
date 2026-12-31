"""Integer sign and exposure checks. No vertex or optimizer search."""
from itertools import combinations, product


def signs():
    # Include equality on either input or guard.
    tests = 0
    for a,x,y,s in product(range(1,11), repeat=4):
        assert not (2*x >= a and 2*y >= a and x+y+s <= a)
        tests += 1
    return tests


def faces(m):
    edges = list(combinations(range(m),2))
    checks = good = 0
    for mask in product((0,1),repeat=len(edges)):
        pairs = [e for e,on in zip(edges,mask) if on]
        degree = [sum(i in e for e in pairs) for i in range(m)]
        for I in product((0,1),repeat=m):
            u = [5 if b else 1 for b in I]
            guards = [8-u[i]-u[j]-1 for i,j in pairs]
            assert all(guards)
            assert tuple(int(2*v>8) for v in u)==I
            ok = all(not (I[i] and I[j]) for i,j in pairs)
            assert all(g>0 for g in guards)==ok
            # Extreme point coefficients, in doubleton-loss coordinates
            c = [2*b for b in I]
            for (i,j),g in zip(pairs,guards):
                if g > 0:
                    c[i] -= 1
                    c[j] -= 1
            if ok:
                assert all(c[i]+degree[i]==2*I[i] for i in range(m))
                good += 1
            # Once the facet condition is lost every subset passes.
            assert all(8-u[i]-u[j]+20>0 for i,j in pairs)
            checks += 1
    return checks,good


def doubletons():
    # All prices multiplied by four. Singles -1, pairs 2-4p.
    pairs = list(combinations(range(5),2))
    count = 0
    for I in product((1,5),repeat=8):
        loss = (8,1)+I
        w = [2-4*p for p in loss]
        for word in product((0,1),repeat=5):
            value = -sum(word)+sum(v*word[i]*word[j] for v,(i,j) in zip(w,pairs))
            assert (value==0 if not any(word) else value<0)
            if sum(word)==2:
                idx = pairs.index(tuple(i for i,x in enumerate(word) if x))
                assert -value==4*loss[idx]
            count += 1
    return count


if __name__ == "__main__":
    a,b=zip(*(faces(k) for k in range(1,6)))
    print(signs(), "weak sign tests,", sum(a), "graph-label pairs,", sum(b),
          "on the exposed face,", doubletons(), "word scores")
