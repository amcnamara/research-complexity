"""Finite promise, equal-block and quotient checks. No size lower bound by testing."""
from itertools import combinations, permutations, product


def boards(h):
    bits = {(i, h+j): 1 << (h*i+j) for i in range(h) for j in range(h)}
    diagonal = [sum(bits[i, h+p[i]] for i in range(h)) for p in permutations(range(h))]
    # All h+1 subsets have the same planted type in the full vertex group.
    masks = [sum(bits.get(edge, 0) for edge in combinations(S, 2))
             for S in combinations(range(2*h), h+1)]
    count = 0
    for B in range(1 << (h*h)):
        neg = any((B & m) == m for m in diagonal)
        pos = any((B & m) == 0 for m in masks)
        assert neg != pos
        count += neg
    return 1 << (h*h), count


def coloured():
    # Compare direct presence within every marked set against all trials
    # on four vertices, including collisions and empty colour classes.
    vertices = range(4)
    pairs = list(combinations(vertices, 2))
    masks = [set(e for i, e in enumerate(pairs) if word >> i & 1) for word in range(64)]
    count = passed_by_collision = 0
    for P in (set(x for x in vertices if tag >> x & 1) for tag in range(16)):
        for c in product(vertices, repeat=4):
            seen = {c[x] for x in P}
            collision = len(P) != len(seen)
            for graph in masks:
                actual = any(set(combinations(t, 2)) <= graph for t in combinations(sorted(P), 3))
                edges = {tuple(sorted((c[x], c[y]))) for x, y in graph if x in P and y in P}
                image = any(set(combinations(t, 2)) <= edges for t in combinations(sorted(seen), 3))
                assert (collision or image) == (collision or actual)
                passed_by_collision += collision and actual and not image
                count += 1
    return count, passed_by_collision


def block(h, K, parity):
    v = 4*h*K - parity
    k = (v+1)//2
    r = k-h-1
    assert r >= 0 and r+2*h*K <= v
    all_core = range(r+2*h*K)
    fixed = {(x, y) for x, y in combinations(all_core, 2) if x < r}
    prior = set()
    for i in range(K):
        s = r + 2*h*i
        plant = set(combinations(range(s, s+h+1), 2))
        colour = {(x, y) for x, y in combinations(range(s, s+2*h), 2)
                  if y != x+h}
        yes, no = fixed | prior | plant, fixed | prior | colour
        assert fixed | prior <= yes and len(no)-len(yes) == h*(3*h-5)//2
        for graph in (yes, no):
            degree = [0]*v
            for x, y in graph:
                degree[x] += 1
                degree[y] += 1
            flags = [d >= r+2*h for d in degree]
            assert all((sum(flags)-bit >= r) == (x >= r) for x, bit in enumerate(flags))
            assert all(d-r < 2*h for d in degree[r:])
        prior |= colour
    return K


def pad(h, m):
    q, rem = divmod(m, h)
    sizes = [q+(i < rem) for i in range(h)]
    assert min(sizes) >= 2 and sum(sizes) == m
    classes = list(range(h))*2 + [c for c, n in enumerate(sizes) for _ in range(n-2)]
    assert all(classes[x] != classes[y] or y == x+h for x, y in combinations(range(2*h), 2))


if __name__ == "__main__":
    print("boards and matching witnesses by size", [boards(h) for h in range(2, 5)])
    print("quotient cases and true plants needing the collision branch", coloured())
    print("packed rounds", sum(block(h, K, e) for h in range(2, 7)
                               for K in range(2, 7) for e in range(2)))
    for h in range(2, 33):
        for m in range(2*h, 2*h+25):
            pad(h, m)
    print("balanced extensions", 31*25)
