"""Exhaustive uncrossing and interface tests on bounded small graphs."""
from itertools import combinations, product
from collections import Counter
out = Counter()


def graph_tests(n=5):
    pairs = [2**i + 2**j for i,j in combinations(range(n),2)]
    for mask in range(1<<len(pairs)):
        E = [e for i,e in enumerate(pairs) if mask>>i&1]
        cut = [sum((s&e).bit_count()==1 for e in E) for s in range(1<<n)]
        for a,b in combinations(range(1,1<<n),2):
            if a&b and a&~b and b&~a:
                assert cut[a&~b]+cut[b&~a] <= cut[a]+cut[b]
                out['crossing'] += 1
                if max(cut[a],cut[b])<=2:
                    u,v = (a&~b,b) if cut[a&~b]<=2 else (a,b&~a)
                    assert not u&v and u|v==a|b and max(cut[u],cut[v])<=2
                    out['disjointified'] += 1
        # Components after omissions compared with all smaller shores.
        reachable = []
        for k in range(3):
            for omitted in combinations(E,k):
                parts = [1<<i for i in range(n)]
                for e in E:
                    if e not in omitted:
                        both = 0
                        for p in parts:
                            if p&e:
                                both |= p
                        parts = [both if p&e else p for p in parts]
                reachable.extend(set(parts))
        for region in range(1,1<<n):
            exact = got = 0
            for b in range(1,1<<n):
                if cut[b] <= 2 and b&~region == 0:
                    exact |= b
            for c in reachable:
                if c&~region == 0:
                    got |= c
            assert exact == got
            out['regions'] += 1


def affine_tests():
    # Two ternary parity stars with three connecting paths, compressed
    # to the three boundary bits. A free end permits the repair.
    for x,y,freex,freey in product([0,1],[0,1],range(8),range(8)):
        def local(bit, free):
            return {a for a in range(8) if a.bit_count()%2==bit or free}
        X,Y = local(x,freex),local(y,freey)
        cut = 7 & ~freex & ~freey
        dots = [a for a in range(8) if a.bit_count()<=2]
        def fits(T,v):
            return all(any((z^v)&d==0 for z in T) for d in dots)
        predicted = any(fits(X,v) and fits(Y,v) for v in range(8))
        if cut.bit_count()<=2:
            assert predicted == bool(X & Y)
            out['glued'] += 1
        elif predicted != bool(X&Y):
            out['three boundary misses'] += 1


def moving():
    # A common transmitter with arbitrarily scheduled extra taps.
    for n in range(2,9):
        for taps in range(1<<n):
            for g in range(2):
                # Each tapped site has two internal copies and the
                # request. Its fourth incidence stays independent.
                for i in range(n):
                    def cube(active):
                        return {q for q in range(16) if q&3==3*g
                                and (not active or q>>2&1==g)}
                    if taps>>i&1:
                        assert cube(True) < cube(False)
                        out['tap changes'] += 1
                    for b in range(2):
                        assert any(v>>3==b for v in cube(taps>>i&1))


if __name__=='__main__':
    graph_tests()
    affine_tests()
    moving()
    print(dict(out))
