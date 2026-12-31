"""Fixed exact finite tests of the projection criterion at n=2,3."""
from itertools import product


def display(n, primes):
    assert len(primes) == n*n+1
    out = []
    for x in product((0, 1), repeat=n):
        j = sum(t << i for i, t in enumerate(x))
        tail = []
        for p in primes:
            for a in range(p):
                bit = int(j % p == a)
                tail.extend([bit] + [t * bit for t in x])
        out.append(x + tuple(x[i]*x[j] for i in range(n)
                             for j in range(i+1, n)) + tuple(tail))
    return out


def dot(w, x):
    return sum(i*j for i, j in zip(w, x, strict=True))


def face(V, w):
    vals = [dot(w, x) for x in V]
    h = max(vals)
    return [x for x, v in zip(V, vals, strict=True) if v == h]


def add(x, y, c=1):
    return tuple(i+c*j for i, j in zip(x, y, strict=True))


def direction(V, w, d):
    return max(dot(d, x) for x in face(V, w))


def basis(m, i, sign=1):
    return tuple(sign * int(i == j) for j in range(m))


def pair(A, B, D):
    # A and B here denote the dual coordinate forms alpha and beta.
    # The first form is absent at zero. D lists the transverse forms.
    L = len(B) + 1
    u = tuple(-x for x in B)
    vertices = [tuple(-x for x in A)] if A else []
    vertices += [add(u, x, c) for x in D for c in (-L, L)]
    return vertices, vertices + [tuple(0 for _ in B)]


def test():
    words = display(2, [2, 3, 5, 7, 11])
    m = len(words[0])
    assert m == 87
    E = [basis(m, j) for j in range(m)]
    z = (0,)*m
    v = basis(m, 2, -1)      # expose 00,01,10
    d = E[0]                 # 10 is the only secondary winner
    f = add(basis(m, 0, -1), E[1], -1)  # at zero, only 00
    # Price bases (v,d+v,E1,E3,...) and (f,E1,E2,...).
    guards = [pair(add(v, E[0], -1), E[0], [E[1]] + E[3:]),
              pair(None, basis(m, 0, -1), [add(E[1], E[0], -1)] + E[2:])]
    assert [len(A)+len(B) for A, B in guards] == [343, 345]
    assert [len(face(words, w)) for w in (v, z)] == [3, 4]
    gaps = []
    for i, (w, t) in enumerate(((v, d), (z, f))):
        assert len(face(face(words, w), t)) == 1
        assert len(face(words, add(t, w))) == 1
        for A, B in guards:
            assert set(face(A, w)) <= set(face(B, w))
        diffs = [direction(A, w, t)-direction(B, w, t) for A, B in guards]
        assert diffs[i] == -1 and max(diffs) <= 0
        gaps.append(sum(diffs))
    # Along -d at v there are two winners. Both modifications are invisible.
    assert len(face(face(words, v), basis(m, 0, -1))) == 2
    assert all(direction(A, v, basis(m, 0, -1)) ==
               direction(B, v, basis(m, 0, -1)) for A, B in guards)
    # All grid prices on the ordinary three coordinates, plus all six masks.
    trials = [tuple(t)+(0,)*(m-3) for t in product(range(-2, 3), repeat=3)]
    trials += [tuple(-int(h >= 3 and x[h] == y[h] == 0) for h in range(m))
               for i, x in enumerate(words) for y in words[i+1:]]
    count = 0
    for w in trials:
        nwin = len(face(words, w))
        if nwin >= 2:
            for A, B in guards:
                assert set(face(A, w)) <= set(face(B, w))
                if nwin == 2:
                    assert set(face(A, w)) == set(face(B, w))
            count += nwin == 2
    # A projected interior point can have just one preimage. Exposed
    # endpoints have 2 and 3. All secondary directions with >=2 winners
    # admit a final canonical perturbation yielding each desired two.
    W = display(3, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])
    # Fixed table on the 11-residue indicator block, with distinct
    # residues for the eight words. The extrema have unequal multiplicities.
    offset = 6 + 4*(2+3+5+7)
    values = {offset+4*j: a for j, a in enumerate([0, 0, 1, 2, 3, 4, 4, 4])}
    p = tuple(values.get(i, 0) for i in range(len(W[0])))
    assert sorted(dot(p, x) for x in W) == [0, 0, 1, 2, 3, 4, 4, 4]
    refinements = 0
    for sign in (-1, 1):
        t = tuple(sign*a for a in p)
        F = face(W, t)
        assert len(F) == (2 if sign < 0 else 3)
        for i, x in enumerate(F):
            for y in F[i+1:]:
                mask = tuple(-int(h >= 6 and x[h] == y[h] == 0) for h in range(len(t)))
                assert set(face(W, add(t, mask))) == {x, y}
                refinements += 1
    print('eligible', count, 'simultaneous discrepancies', gaps,
          'interior multiplicity 1, endpoint refinements', refinements)


if __name__ == '__main__':
    test()
