"""Fixed incidence, volume and selector fixtures for interior-volume.md."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial, gcd, lcm, prod
from random import Random


def det(rows):
    # Fraction-free elimination on short integer matrices.
    a = [list(row) for row in rows]
    sign, denom = 1, 1
    for i in range(len(a)-1):
        j = next((k for k in range(i, len(a)) if a[k][i]), None)
        if j is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            sign = -sign
        pivot = a[i][i]
        for k in range(i+1, len(a)):
            for h in range(i+1, len(a)):
                v = a[k][h]*pivot-a[k][i]*a[i][h]
                assert v % denom == 0
                a[k][h] = v//denom
        denom = pivot
    return sign*a[-1][-1]


def flags(r):
    # Stellar subdivisions of the entire simplex and two boundary faces.
    rng = Random(123+r)
    vertices = {i: {i} for i in range(r)}
    cells = [tuple(range(r))]
    for sub in [set(range(r)), set(range(r-1)), {0, r-1}]:
        if len(sub) < 2:
            continue
        n = len(vertices)
        vertices[n] = set.union(*(vertices[i] for i in sub))
        cells = [s for c in cells for s in
                 ([tuple(i for i in c if i != j)+(n,) for j in sorted(sub)]
                  if sub.issubset(c) else [c])]
    coords = set(range(r))
    vectors, touched = {}, set()
    total = winner = count = 0
    for cell in cells:
        for perm in permutations(cell):
            rows = []
            for h in range(1, r+1):
                face = frozenset(perm[:h])
                if face not in vectors:
                    zero = coords-set.union(*(vertices[i] for i in face))
                    if zero:
                        k = min(zero)
                        row = [int(i == k) for i in range(r)]
                    else:
                        row = [rng.randrange(2) for _ in range(r-1)]
                        row.append((sum(row)+1) % 2)
                    vectors[face] = row
                rows.append(vectors[face])
            count += 1
            total += det(rows) % 2
            if len(set.union(*(vertices[i] for i in perm[:-1]))) < r:
                end = [0]*(r-1)+[1]
                winner += det(rows[:-1]+[end]) % 2
                touched.add(frozenset(perm[:-1]))
    assert winner == 1 and total % 2 == 1 and touched
    return count


def ray(edges, r):
    adj = [[] for _ in range(r)]
    for i,j,u,v in edges:
        adj[i].append((j, Q(u,v)))
        adj[j].append((i, Q(v,u)))
    z = {0: Q(1)}
    todo = [0]
    while todo:
        i = todo.pop()
        for j,ratio in adj[i]:
            if j not in z:
                z[j] = z[i]*ratio
                todo.append(j)
    if len(z) < r:
        return None
    scale = lcm(*(v.denominator for v in z.values()))
    z = tuple(int(scale*z[i]) for i in range(r))
    assert gcd(*z) == 1
    return z


def volume(r, copies, weights):
    # Each summand is conv(-w_i e_i). The prescribed fixtures have
    # independent exposed simplex factors after repetitions are grouped.
    q = r-1
    edges = [(i,j,w[i],w[j]) for w in weights for i,j in combinations(range(r),2)]
    found, seen = {}, set()
    for basis in combinations(edges, q):
        z = ray(basis, r)
        if z is None or z in seen:
            continue
        seen.add(z)
        directions, dims = [], []
        for w,k in zip(weights,copies,strict=True):
            scores = [a*b for a,b in zip(w,z,strict=True)]
            small = min(scores)
            i,*rest = [j for j,v in enumerate(scores) if v == small]
            dims.append(len(rest))
            for j in rest:
                u = [0]*r
                u[i], u[j] = k*w[i], -k*w[j]
                directions.append(u)
        if len(directions) < q:
            continue
        assert len(directions) == q
        norm = factorial(q)//prod(factorial(i) for i in dims)
        vols = [norm*abs(det([u[:i]+u[i+1:] for u in directions])) for i in range(r)]
        if not vols[0]:
            continue
        assert all(v*z[0] == vols[0]*w for v,w in zip(vols,z,strict=True))
        if any(v % 2 for v in vols):
            assert all(t % 2 for t in z) and all(v % 2 for v in vols)
            if q & (q-1) == 0:
                assert max(dims) == q
        found[z] = vols
    assert all(sum(a[i] for a in found.values()) % 2 == sum(copies) % 2 for i in range(r))
    return len(found), sum(v[0] % 2 for v in found.values())


def selector_checks(r, m):
    # Only the prescribed code and its distinct binary tangent records.
    words = list(product((0,1), repeat=m))
    spans = set()
    for assignment in product(words, repeat=r):
        rows = []
        for i in range(1, r):
            # Selector entries 0 and i, followed by selector-tag blocks.
            rows.append((1,)+(0,)*(i-1)+(1,)+(0,)*(r-i-1)+assignment[0]+
                        (0,)*(m*(i-1))+assignment[i]+(0,)*(m*(r-i-1)))
        # Rows 1..r-1 are uniquely identified by the selector projection.
        assert len({t[:r] for t in rows}) == r-1
        spans.add(tuple(rows))
    assert len(spans) == 2**(r*m)
    return len(spans)


if __name__ == '__main__':
    print('flags', [flags(r) for r in range(2,7)])
    weights = [(1,1,1,1,1), (3,5,7,11,13), (17,19,23,29,31)]
    for r in range(2,6):
        tests = []
        for copies in ((1,), (3,), (1,1), (1,1,1), (1,2,2)):
            tests.append(volume(r, copies, [w[:r] for w in weights[:len(copies)]]))
        print('r, (positive rays, odd rays)',r,tests)
    print('selector records',[selector_checks(r,3) for r in (2,3,5)])
