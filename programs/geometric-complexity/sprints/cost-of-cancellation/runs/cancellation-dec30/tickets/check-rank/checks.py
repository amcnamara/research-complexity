"""Adverse finite checks for the single rank inequality. Python 3.10+, exact integers."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb


def swap(x, a, b):
    return b if x == a else a if x == b else x


def parity(p):
    return sum(a > b for i, a in enumerate(p) for b in p[i+1:]) % 2


def distance(m, a, b):
    return min((a-b) % m, (b-a) % m)


def locate(n, m, d):
    """Test ordered parity copies as well as singles and empty supports."""
    labels = m*d

    def kind(f):
        if len(f) == 2 and max(f) < labels:
            return ('edge', distance(m, f[0]//d, f[1]//d))
        # Only translations fixing each unused label are applied.
        return ('other', tuple(x if x >= labels else -1 for x in f))

    classes = defaultdict(list)
    for size in range(3):
        for f in permutations(range(n), size):
            classes[kind(f)].append(f)

    transports = 0
    for entries in classes.values():
        for source, target in product(entries, repeat=2):
            requirements = [(x//d, y//d) for x,y in zip(source, target) if x < labels]
            origin, end = next(iter(requirements), (0, 0))
            sign = next(t for t in (1,-1)
                        if all((t*(x-origin)+end) % m == y for x,y in requirements))
            block = [(sign*(x-origin)+end) % m for x in range(m)]
            perm = [block[i//d]*d+i%d for i in range(labels)]+list(range(labels,n))
            for u,v in zip(source, target):
                pos = perm.index(v)
                perm[u], perm[pos] = perm[pos], perm[u]
            assert tuple(perm[i] for i in source) == target
            assert all(perm[x]//d == block[x//d] for x in range(labels))
            assert perm[labels:] == list(range(labels,n))
            auxiliary = d*next(k for k in range(m) if all(x//d != k for x in source))
            old = parity(perm)
            perm[auxiliary], perm[auxiliary+1] = perm[auxiliary+1], perm[auxiliary]
            assert parity(perm) != old
            assert tuple(perm[i] for i in source) == target
            transports += 2

    # Compare symbolic coefficient types. No sampling of coefficient values.
    tests = 0
    tags = set()
    for i,j in combinations(range(m), 2):
        h = distance(m,i,j)
        start = i if (j-i) % m == h else j
        assert (h,start) not in tags
        tags.add((h,start))
        a0, b0 = i*d, j*d
        for a,b in product(range(a0+1,a0+d), range(b0+1,b0+d)):
            changes = ((a,b,1), (a0,b,-1), (a,b0,-1), (a0,b0,1))
            for entries in classes.values():
                for f in entries:
                    diff = Counter()
                    for u,v,coeff in changes:
                        diff[kind(tuple(swap(x,u,v) for x in f))] += coeff
                    expected = Counter()
                    for u,v,coeff in changes:
                        if u in f and v in f:
                            expected['edge',h] += 2*coeff
                            expected['edge',0] -= 2*coeff
                    assert diff == expected
                    tests += 1
    return transports, tests


def orientation_control():
    # With independent named group prices at m=3,d=2, the sole price
    # symmetries on the six labels need not reverse the two groups.
    # Distinct weights on the three pairs distinguish every group.
    w = {(0,1): 1, (0,2): 2, (1,2): 3}
    automorphisms = [g for g in permutations(range(3))
                     if all(w[tuple(sorted((g[i],g[j])))] == v for (i,j),v in w.items())]
    assert automorphisms == [(0,1,2)]
    # A coefficient on ordered supports can be one on (1,0), zero
    # elsewhere. The cross term at the original (0,2) slot is zero.
    def after(a,b):
        return int((swap(0,a,b)//2,swap(2,a,b)//2) == (1,0))
    assert after(0,2)-after(0,3)-after(1,2)+after(1,3) == 1
    print("independent named prices fail the orientation test as expected")


def cell_basis(m, d):
    """Alternating four actual word columns, with unused labels zero."""
    rows = []
    for i, j in combinations(range(m), 2):
        for a, b in product(range(1, d), repeat=2):
            words = []
            for u, v, c in ((a,b,1), (a,0,-1), (0,b,-1), (0,0,1)):
                word = tuple(k*d + (u if k == i else v if k == j else 0) for k in range(m))
                words.append((word,c))
            rows.append(((i,j,a,b),words))
    return rows


def asymmetry(n, m, d):
    # H has vertices 0, e_{0,d}, e_{0,d}+e_{1,d+1}-e_{0,d+1}.
    # Work at the midpoint of the last two, which is a nonvertex.
    # All slacks are doubled. Every objective has the same scale.
    pairs = list(combinations(range(m), 2))
    scale = 16*comb(n+1, 2)*(len(pairs)+2)
    base = {h: h+2 for h in range(1,m//2+1)}
    basis = cell_basis(m,d)
    assert len(basis) == len(pairs)*(d-1)**2
    assert base[1] > 0
    # The opposite base makes zero the only H optimizer.
    def edge(t, x, y):
        assert x != y
        i, j = sorted((x//d, y//d))
        return -2*scale if i == j else t[distance(m,i,j)]

    def added(w):
        return 0, w(0,d), w(0,d)+w(1,d+1)-w(0,d+1)

    assert max(added(lambda x,y: edge({k:-v for k,v in base.items()},x,y))[1:]) < 0
    counts = lost = matrices = 0
    # Every choice of group sizes occurs. The unused bits have weight zero.
    for step in [None] + list(base):
        t = {ij: v+(ij == step) for ij, v in base.items()}
        best = scale*m + sum(t[distance(m,i,j)] for i,j in pairs)
        w = lambda x,y: edge(t, x, y)
        z = added(w)
        assert z[1] == z[2] == max(z)
        for ns in product(range(d+1), repeat=m):
            value = sum(scale*(h-2*comb(h,2)) for h in ns)
            value += sum(t[distance(m,i,j)]*ns[i]*ns[j] for i,j in pairs)
            assert value <= best and (value == best) == all(h == 1 for h in ns)
            counts += 1
        # Evaluate actual slack rows once per switched price and word.
        words = {word for _,sub in basis for word,_ in sub}
        for i,j in pairs:
            slacks = {}
            for u,v in product(range(d), repeat=2):
                s = lambda x: swap(x, i*d+u, j*d+v)
                p = lambda x,y: edge(t, s(x), s(y))
                z0,z1,z2 = added(p)
                defect = 2*max(z0,z1,z2)-z1-z2
                lost += defect > 0
                for word in words:
                    val = scale*m+sum(p(x,y) for x,y in combinations(word, 2))
                    assert best >= val
                    slacks[u,v,word] = 2*(best-val)+defect
            for a,b in product(range(1,d), repeat=2):
                for (h,k,c,e),sub in basis:
                    mixed = sum(sgn*(slacks[a,b,word]+slacks[0,0,word]
                                    -slacks[a,0,word]-slacks[0,b,word])
                                for word,sgn in sub)
                    gram = ((h,k) == (i,j))*(1+(a == c))*(1+(b == e))
                    assert mixed == -4*(t[distance(m,i,j)]+2*scale)*gram
                    matrices += 1
    assert lost > 0
    return counts, lost, matrices


if __name__ == "__main__":
    n = 16
    # A pair orbit with both order and parity copies can occur below
    # the index threshold, with trivial slots filling up to its boundary.
    assert 2*n*(n-1) < comb(n,3)-1
    orientation_control()
    for m,d in [(3,2), (4,3), (5,3), (3,5), (4,4), (8,2)]:
        transports, cases = locate(n,m,d)
        words, lost, entries = asymmetry(n,m,d)
        print((m,d), transports, "transports,", cases, "slot checks,", words,
              "count vectors,", lost, "changed maximizers,", entries, "mixed entries")
