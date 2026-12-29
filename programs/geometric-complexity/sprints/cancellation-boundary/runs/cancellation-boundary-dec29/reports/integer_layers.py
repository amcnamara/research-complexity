"""Finite checks for the projected integer restriction. No optimization routine."""

from itertools import combinations, product


def coordinates(n):
    return [(i, i) for i in range(n)] + list(combinations(range(n), 2))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def normal(weights, ell):
    v = (*weights, *(-2**i for i in range(ell)))
    return [-v[i]*v[j]*(1 if i == j else 2)
            for i, j in coordinates(len(v))]


def saved_faces():
    """Check the square expansion and unique zero completion."""
    tests = 0
    for j, B in [(2, 1), (3, 1), (2, 2)]:
        K = 4*B+1
        ell = (4*B*j).bit_length()
        n = j + ell
        labels = coordinates(n)
        for a in product(range(K), repeat=j):
            u = normal(a, ell)
            assert max(map(abs, u)) <= 2*(n*K)**2
            for x in product(range(2), repeat=j):
                correct = dot(x, a)
                for code in range(2**ell):
                    bits = x + tuple(code >> i & 1 for i in range(ell))
                    observed = dot(u, [bits[i]*bits[l] for i,l in labels])
                    assert observed == -(correct-code)**2
                    assert (observed == 0) == (correct == code)
                    tests += 1
    return tests


def visibility():
    """Deliberate bias cancellation at selected weights including pair axes."""
    j, B, R = 3, 4, 5
    K = 4*B+1
    ell = (4*B*j).bit_length()
    n = j + ell
    M = 8*R*(n+1)**2
    labels = coordinates(n)
    keep = [labels.index(e) for e in coordinates(j)]
    target = [(0,0,0), (1,1,1), (1,2,3), (3,2,1)]
    comparisons = []
    for i, tup in enumerate(target):
        v = [0]*len(labels)
        v[keep[0 if i == 0 else i+2]] = 10**i
        v[labels.index((i % j, j))] = -17*i
        v[labels.index((j,j))] = 7
        bias = -M*dot(v, normal(tup, ell))
        comparisons.append((v, bias))
    # Invisible nonzero slope difference vanishes for every retained probe.
    hidden = [0]*len(labels)
    hidden[labels.index((j,j))] = 1
    bad = [0]*B
    avoided = 0
    for a in product(range(K), repeat=j):
        u = normal(a, ell)
        assert M*dot(hidden, u)+M == 0 and all(hidden[t] == 0 for t in keep)
        stable = True
        for i, (v, c) in enumerate(comparisons):
            gap = abs(M*dot(v, u)+c)
            V = max(abs(v[t]) for t in keep)
            if 8*gap <= M*V:
                bad[i] += 1
                stable = False
            else:
                assert gap > R*sum(abs(v[t]) for t in keep)
        avoided += int(stable)
    assert all(1 <= num <= 4*K**(j-1) for num in bad)
    assert avoided >= K**j - sum(bad) > 0
    return bad, avoided, K**j


def end_tests():
    """Probe gaps, exact row formula and scale for heavy rectangles."""
    tests = 0
    for m in range(1, 7):
        labels = coordinates(m)
        E = 2+4*m+2*m*m
        T = 16*(m*m+1)*E*4**m
        assert 4*9**m*(m*m+1)*E < 4**m*T
        records = {x: [x[i]*x[j] for i,j in labels]
                   for x in product(range(2), repeat=m)}
        for x, a in records.items():
            wx = [2*(2*xi-1) for xi in x] + [0]*(len(a)-m)
            row = [x[i]*x[j]*(1 if i == j else -2) for i,j in labels]
            assert sum(map(abs,row)) == sum(x)**2
            for y, b in records.items():
                t = dot(x,y)
                assert 1-dot(row,b) == (1-t)**2
                if x != y:
                    assert dot(wx,a)-dot(wx,b) >= 2
                    assert max(abs(u-v) for u,v in zip(a,b)) == 1
                tests += 1
    return tests


if __name__ == "__main__":
    print("binary completions", saved_faces())
    print("excluded by comparison, simultaneous successes, grid size", visibility())
    print("terminal pairs", end_tests())
