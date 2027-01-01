"""Checks for the closed-face prefix test on the fixed mask display."""
from itertools import combinations, product
from math import prod, comb

from menu import b


def blocks(k, edges, vectors):
    # Equivalence by transpositions, with the first member as representative.
    colors = dict(zip(edges, zip(*vectors)))
    def equivalent(i, j):
        return all(colors[tuple(sorted((i, u)))] == colors[tuple(sorted((j, u)))]
                   for u in range(k) if u not in (i, j))
    ids = [next(j for j in range(i+1) if equivalent(i, j)) for i in range(k)]
    assert all((ids[i] == ids[j]) == equivalent(i, j) for i, j in edges)
    return [[i for i in range(k) if ids[i] == j] for j in sorted(set(ids))]


def canonical(groups):
    N = prod(len(G)+1 for G in groups)
    result = {}
    for state in range(N):
        counts = []
        V = set()
        for G in groups:
            state, c = divmod(state, len(G)+1)
            counts.append(c)
            V.update(G[:c])
        assert not state
        result[tuple(counts)] = V
    assert len(result) == N
    return result


def audit(r):
    k = 3*r
    E = list(combinations(range(k), 2))
    d = len(E)
    C = 32*d*(1 << (((12*r+2)**2-1).bit_length())) + 2
    base = 2*C
    A = set(range(r))
    B = set(range(1, r+1))
    a, z = [[int(i in W and j in W) for i, j in E] for W in [A, B]]
    dv = [y-x for x, y in zip(a, z)]
    tail = [1-y for y in z]
    v = [a, dv, tail]
    G = [blocks(k, E, v[:i]) for i in (1, 2, 3)]
    reps = [canonical(groups) for groups in G]
    assert len(reps[0]) < len(reps[1]) == len(reps[2]) < 2**k
    # Integers proportional to w_A, w_A + w_B/base, then the same
    # plus a smaller positive multiple of the uniform pair vector.
    for prefix in (1, 2, 3):
        R = [base**2*x + (prefix >= 2)*base*y + (prefix == 3) for x, y in zip(a, z)]
        for i in range(prefix):
            scale = max(map(abs, R))
            assert scale > 0
            R = [u-scale*t for u, t in zip(R, v[i])]
            assert C*max(map(abs, R)) <= scale
        assert not any(R)
    tested = negative_steps = late = 0
    for s, t, *bits in product((0, 1), repeat=k+2):
        V = {i for i in range(k) if bits[i]}
        coeffs = [b(r, s, t, V, i, j) for i, j in E]
        D = [sum(m*l for m, l in zip(coeffs, col)) for col in v]
        negative_steps += sum(y < 0 for y in D)
        late += D[0] == D[1] == 0 and D[2] > 0
        value = 0
        for h in range(3):
            word = reps[h][tuple(len(V.intersection(P)) for P in G[h])]
            projected = [b(r, s, t, word, i, j) for i, j in E]
            assert D[:h+1] == [sum(m*l for m, l in zip(projected, col))
                               for col in v[:h+1]]
            value = base*value + D[h]
            assert value >= 0
            assert (value > 0) == any(D[:h+1])
            tested += 1
        assert (value > 0) == any(coeffs)
    assert negative_steps and late
    # A weak two-round check alone would allow a negative tail
    # in the direction of a pair outside both masks.
    edge = (k-2, k-1)
    bad = [base**2*x + base*y - (e == edge) for x, y, e in zip(a, z, E)]
    assert bad[E.index(edge)] == -1
    for i in range(2):
        scale = max(map(abs, bad))
        bad = [u-scale*t for u, t in zip(bad, v[i])]
        assert 0 < C*max(map(abs, bad)) <= scale
    assert bad[E.index(edge)] == -1
    # Full-support tilted law, exact numerators.
    masks = list(combinations(range(1, k+1), r))
    weights = list(map(sum, masks))
    den = sum(weights)
    tilted = {e: sum(t for W, t in zip(masks, weights)
                     if e[0]+1 in W and e[1]+1 in W) for e in E}
    assert 2*den == len(masks)*r*(k+1)
    gaps = 0
    for i, j in E:
        for l in range(k):
            if l in (i, j):
                continue
            diff = tilted[tuple(sorted((j, l)))] - tilted[tuple(sorted((i, l)))]
            assert diff == (j-i)*comb(k-3, r-2)
            assert C*diff > 2*den
            gaps += 1
    print(r, list(map(len, reps)), tested, 'prefix checks,', negative_steps,
          'negative steps,', late, 'first positive at round three,', gaps, 'tilt gaps')


if __name__ == '__main__':
    for r in (3, 4):
        audit(r)
