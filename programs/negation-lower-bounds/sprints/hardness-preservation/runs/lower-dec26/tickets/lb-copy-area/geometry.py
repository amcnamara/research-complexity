"""Short-word controls for the local affine lift and the projective tree."""
from collections import Counter
from itertools import product


identity = (1, 0, 0, 1, 0, 0)


def after(m, n):
    a, b, c, d, e, f = m
    g, h, i, j, k, l = n
    return (a*g+b*i, a*h+b*j, c*g+d*i, c*h+d*j, a*k+b*l+e, c*k+d*l+f)


def inverse(m):
    a, b, c, d, e, f = m
    assert a*d-b*c == 1
    return d, -b, -c, a, b*f-d*e, c*e-a*f


def affine_ball(k):
    letters = []
    for t in range(2):
        for mat in ((1, 1, 0, 1, t, 0), (1, 0, 1, 1, 0, t)):
            letters.extend((mat, inverse(mat)))
    ball = {identity}
    for _ in range(k):
        ball |= {after(m, z) for z in ball for m in letters}
    assert all(max(map(abs, w)) <= 3**k for w in ball)
    return list(sorted(ball)), letters


def collisions(k, R):
    ball, _ = affine_ball(k)
    hits = Counter()
    good = 0
    for x, y in product(range(R), repeat=2):
        table = {}
        for i, (a, b, c, d, e, f) in enumerate(ball):
            z = ((a*x+b*y+e) % R, (c*x+d*y+f) % R)
            if z in table:
                for j in table[z]:
                    hits[i, j] += 1
                table[z].append(i)
            else:
                table[z] = [i]
        good += int(len(table) == len(ball))
    assert max(hits.values()) <= R*2*3**k
    return len(ball), R*R-good, good, max(hits.values())


def project(a):
    # Canonical representative modulo sign.
    return max(a[:4], tuple(-x for x in a[:4]))


def verify_tree(depth):
    S = (0, -1, 1, 0, 0, 0)
    U = (0, -1, 1, 1, 0, 0)
    letters = [S, U, inverse(U)]
    assert project(after(S, U)) == (1, 1, 0, 1)
    assert project(after(S, inverse(U))) == (1, 0, 1, 1)
    nodes = {project(identity): identity}
    frontier = [(identity, -1)]
    for _ in range(depth):
        new = []
        for v, last in frontier:
            for i, step in enumerate(letters):
                if (i > 0) == last:
                    continue
                w = after(step, v)
                assert project(w) not in nodes
                nodes[project(w)] = w
                new.append((w, i > 0))
        frontier = new
    return len(nodes)


def normalized():
    # Normalize by a common reference and check (6) on every affine
    # edge of the sample, with several large linear references.
    ball, letters = affine_ball(4)
    refs = [identity, (13, 8, 8, 5, 0, 0), (89, -55, -55, 34, 0, 0)]
    tests = 0
    for w, move, ref in product(ball, letters, refs):
        L = after(w, inverse(ref))
        M = after(move, L)
        y = after(inverse(L[:4]+(0, 0)), L)[4:]
        z = after(inverse(M[:4]+(0, 0)), M)[4:]
        delta = after(inverse(M[:4]+(0, 0)), move)[4:]
        assert z == tuple(i+j for i, j in zip(y, delta))
        tests += 1
    return tests


if __name__ == "__main__":
    print("depth-18 projective words", verify_tree(18))
    print("normalized edges", normalized())
    print("k, R, maps, bad roots, good roots, maximum fixed-pair collisions")
    for k, R in ((2, 41), (2, 64), (3, 71), (3, 128)):
        print(k, R, *collisions(k, R))
