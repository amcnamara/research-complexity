"""Local cardinalities for path products with two, three or five fibres."""

from itertools import combinations


def edges(q, r):
    fibre = {(i*r+a, i*r+b)
             for i in range(q) for a, b in combinations(range(r), 2)}
    return fibre | {(u, u+r) for u in range((q-1)*r)}


partitions = 0
for r in range(1, 5):
    E = edges(5, r)
    n2, n3 = (len(edges(i, r)) for i in (2, 3))
    options = []
    for vertices in combinations(range(5*r), 2*r):
        partitions += 1
        block = set(vertices)
        if sum(i in block and j in block for i, j in E) < n2:
            continue
        if sum(i not in block and j not in block for i, j in E) < n3:
            continue
        options.append(vertices)
    assert options == [tuple(range(2*r)), tuple(range(3*r, 5*r))]
print(partitions, "partitions, exactly two orders at each tested r")

# Partition the source vertices into ends of 2, ends of 3 and centres
# of 3. A subset of rows of any one kind has its largest Hall demand
# when it contains every row of that kind. Omit empty kinds.
allowed = ({1, 2, 4, 5}, {1, 3, 5}, {2, 4})
rows = passed = 0
for T in range(51):
    for u in range(-30, 31):
        R, S = T+3*u, T-2*u
        if R < 0 or S < 0:
            continue
        assert 2*R+3*S == 5*T and R+S-T == T+u
        for t in range(min(R, S, T)+1):
            rows += 1
            count = (2*(R-t), 2*(S-t), S-t)
            assert sum(count) == 5*(T-t)
            valid = True
            for mask in range(1, 8):
                chosen = [i for i in range(3) if count[i] and mask & (1 << i)]
                names = set().union(*(allowed[i] for i in chosen))
                if sum(count[i] for i in chosen) > len(names)*(T-t):
                    valid = False
            assert valid == (t <= T-4*abs(u))
            if valid:
                passed += 1
                assert 3*T <= 4*(T+u)
                assert 3*abs(u) <= T+u
                if u:
                    assert min(R, S, T) > t
print(rows, "residual counts,", passed, "support all vertex assignments")

padding = 0
for z in range(1, 31):
    for u in range(-z, z+1):
        if not u:
            continue
        T = 8*z
        R, S = T+3*u, T-2*u
        assert R-S == 5*u and T-4*abs(u) >= 4*z
        for old in range(4*abs(u), 4*z//3+1):
            if old+u > z:
                continue
            padding += 1
            add = T-old
            assert add >= 6*z and R == old+3*u+add and S == old-2*u+add
print(padding, "surplus enlargements")

# Diagonals of squares for ladders, non-triangle edges otherwise.
routed = 0
for r in range(2, 10):
    for i in (2, 3, 5):
        E = edges(i, r)
        nb = [set() for _ in range(i*r)]
        for a, b in E:
            nb[a].add(b)
            nb[b].add(a)
        if r == 2:
            out = {(a, b) for a, b in combinations(range(i*r), 2)
                   if len(nb[a] & nb[b]) >= 2}
        else:
            tri = {(a, b) for a, b in E if nb[a] & nb[b]}
            assert len(tri)*2 == i*r*(r-1)
            out = E-tri
        expected = {(r*j+a, r*(j+1)+(1-a if r == 2 else a))
                    for j in range(i-1) for a in range(r)}
        assert out == expected
        routed += 1
print(routed, "path routings")
