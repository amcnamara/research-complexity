"""Run with python3 -B cases.py. Tests of circuit semantics and charged gates."""

from copy import deepcopy
from itertools import product
from random import Random

from compiler import GridFailure, Positive, compile_proofs, supports


def packed(n, subset=None):
    if subset is None:
        size = 1 << n
        ones = (1 << size) - 1
        x = [ones // ((1 << (1 << j)) + 1) << (1 << j) for j in range(n)]
    else:
        size = len(subset)
        ones = (1 << size) - 1
        x = [sum(((word >> j) & 1) << i for i, word in enumerate(subset))
             for j in range(n)]
    return x, ones


def build(m):
    n = 8*m + 4
    s = Positive(n)
    color = set()
    positions = list(range(m))
    bits = (0, 1)

    def cell(i, b, c):
        return 2 + 4*i + 2*b + c

    def marker(i, b):
        return 2 + 4*m + 2*i + b

    row, col, v, left, right = {}, {}, {}, [], []
    for i in positions:
        for b in bits:
            row[i, b] = s.add('&', cell(i, b, 0), cell(i, b, 1))
            col[i, b] = s.add('&', cell(i, 0, b), cell(i, 1, b))
            v[i, b] = s.add('&', marker(i, b), marker(i, b) + 2*m)
        left.append(s.fold('|', (s.add('&', marker(i, b), row[i, b]) for b in bits)))
        right.append(s.add('|', col[i, 0], col[i, 1]))

    def balanced(nodes):
        if len(nodes) == 1:
            return nodes[0]
        mid = len(nodes) // 2
        g = s.add('&', balanced(nodes[:mid]), balanced(nodes[mid:]))
        color.add(g)
        return g

    L = balanced(left)
    color.add(L)
    V = [s.fold('|', (v[i, b] for i in positions)) for b in bits]
    R = s.add('&', s.fold('&', right), s.add('|', *V))
    D = s.add('&', L, R)
    color.add(D)
    assert len(s.gates) == 14*m - 1
    f = deepcopy(s)
    U = [f.fold('|', (f.add('&', v[i, b], row[i, b]) for i in positions))
         for b in bits]
    C = [f.fold('|', [V[1-b], U[b], 2 + 8*m + 2*b, 3 + 8*m + 2*b])
         for b in bits]
    F = f.fold('&', [D] + C)
    assert len(f.gates) == 18*m + 5
    return s, L, R, D, color, f, U, C, F


def majority(x, ones):
    k = len(x) // 2
    count = [ones] + [0] * k
    for b in x:
        for i in range(k, 0, -1):
            count[i] |= b & count[i - 1]
    return count[k]


def example(m):
    s, L, R, D, color, f, U, C, F = build(m)
    n = s.n
    k = n // 2
    circuit, out, T, w = compile_proofs(s, D, lambda p: p.bit_count() < k, color)
    assert (len(T[L].r), len(T[L].c)) == (2**m, 2*m)
    assert (len(T[R].r), len(T[R].c)) == (2*m, 2**m)
    assert w == 2*m
    low = [p for p in T[D].rows if p.bit_count() < k]
    assert {p.bit_count() for p in T[D].rows} == {k-1, k}
    assert len(low) == m * 4**m

    # Check the obstruction to a common additive price vector. Fix j=0.
    pairs = []
    for word in product((0, 1), repeat=m):
        chosen = sum(1 << (4*i + 3*b) for i, b in enumerate(word))
        p = next(p for p in low
                 if (p & chosen) == chosen and p >> (6*m) == 1 << word[0]
                 and all(((p >> (4*i + 3*(1-b))) & 1) == 0
                         for i, b in enumerate(word)))
        pairs.append((chosen, p))
    for (a, p), (b, q) in product(pairs, repeat=2):
        if p != q:
            assert a & ~q and b & ~p

    subset = None
    if m > 2:
        rng = Random(13 + m)
        subset = sorted(T[D].rows) + [rng.getrandbits(n) for _ in range(4096)]
        subset += [p | (1 << (8*m + j)) for p in subset[:512] for j in range(4)]
    x, ones = packed(n, subset)
    vals = f.evaluate(x, ones)
    g = majority(x, ones)

    def H(z0, z1):
        return vals[D] & (z0 | (g & vals[C[0]])) & (z1 | (g & vals[C[1]]))

    J = circuit.evaluate(x, ones)[out]
    simple = vals[D] & (vals[U[0]] | vals[U[1]])
    original = H(ones ^ g, ones ^ g)
    assert original == vals[F] == H(J, J) == H(0, 0) | J
    assert J == simple
    assert H(0, 0) != original and H(ones, ones) != original
    assert H(0, ones) != H(0, 0) and H(ones, 0) != H(0, 0)
    print('m', m, 'low', len(low), 'width', w, 'gates for J', len(circuit.gates),
          'words', ones.bit_length(), 'all' if subset is None else 'sample')


def grid_counterexample():
    s = Positive(6)
    l, r = s.fold('|', range(2, 5)), s.fold('|', range(5, 8))
    v = s.add('&', l, r)

    def off_diagonal(p):
        return not (p & (p >> 3) & 7)

    try:
        compile_proofs(s, v, off_diagonal, {l, r, v})
    except GridFailure as exc:
        assert exc.args == (6,)
    else:
        raise AssertionError("expected six uncovered pairs")
    result, out, _, _ = compile_proofs(s, v, off_diagonal, {l, v})
    x, ones = packed(6)
    oracle = 0
    for i, j in product(range(3), repeat=2):
        if i != j:
            oracle |= x[i] & x[j+3]
    assert result.evaluate(x, ones)[out] == oracle
    print('grid misses 6, mixed join exact on 64')


def shared_gate():
    # Same physical gate in both child slots. Tautological to Boolean absorption,
    # but the support language still distinguishes matching and mixed choices.
    s = Positive(3)
    l = s.fold('|', range(2, 5))
    root = s.add('&', l, l)
    x, ones = packed(3)
    for c in range(256):
        result, out, _, _ = compile_proofs(s, root, lambda p: (c >> p) & 1, set())
        P, _ = supports(s, root)
        oracle = sum(1 << i for i in range(8)
                     if any(p & i == p and (c >> p) & 1 for p in P[root]))
        assert result.evaluate(x, ones)[out] == oracle
    print('shared AND all 256 support languages, 8 words')


if __name__ == '__main__':
    grid_counterexample()
    shared_gate()
    for m in range(1, 6):
        example(m)
