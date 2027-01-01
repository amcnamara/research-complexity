"""Finite adverse checks for the mixed-only argument. No target lift is sought."""
from itertools import product
from math import comb
from hidden_cuts import rank, outer, sub


def winners(m=2):
    words = list(product(range(2), repeat=m))
    count = ties = 0
    for test in product(list(product(range(2), words)), repeat=m):
        wins = 0
        for e, x, y in product(words, repeat=3):
            value = (sum(e)-1)**2
            A = outer(x, y)
            for j, (side, u) in enumerate(test):
                if e[j]:
                    value += sum(abs(t) for t in sub((x, y)[side], u))
                    A = sub(A, outer(x, u) if side else outer(u, y))
            if sum(e) == 1:
                side, u = test[e.index(1)]
                assert A == (outer(x, sub(y, u)) if side else outer(sub(x, u), y))
                assert (value == 0) == ((x, y)[side] == u)
            if value == 0:
                assert sum(e) == 1 and not any(A)
                wins += 1
            count += 1
        assert wins == m*len(words)
        ties += wins
    return count, ties


def one_side(m=3):
    # Test only a signed reading of a raw reference table, grouped by column.
    words = list(product(range(2), repeat=m))
    table = {}
    for j, x, y, c in product(range(m), words, words, range(m)):
        v = x + tuple(int(i == j) for i in range(m))
        table[j, x, y, c] = tuple(a*y[c] for a in v)
    count = 0
    for u in product(words, repeat=m):
        for j, x, y in product(range(m), words, words):
            got = []
            for c in range(m):
                row = table[j, x, y, c]
                got.append(tuple(row[i]-sum(row[m+t]*u[t][i] for t in range(m))
                                 for i in range(m)))
            assert tuple(a for col in got for a in col) == outer(y, sub(x, u[j]))
            count += 1
    costs = []
    for x in words:
        costs.append(sum(rank([table[0, x, y, c] for y in words]) for c in range(m)))
    assert set(costs) == {m}
    assert sum(rank([table[0, x, (1,)*m, c] for x in words]) for c in range(m)) == m*(m+1)
    return count


def sampling():
    # All ordered triples of rows with replacement, on a signed table.
    # Whole rows may generate strictly more than the single columns do.
    words = list(product(range(2), repeat=2))
    table = {(x, y): (1, x[0]-y[1], x[1]+y[0], x[0]*y[1]-x[1]*y[0])
             for x in words for y in words}
    cases = misses = strict = 0
    for y in words:
        b = rank([table[x, y] for x in words])
        for samples in product(words, repeat=3):
            missed = []
            for i, x in enumerate(samples):
                others = samples[:i] + samples[i+1:]
                row = [table[t, z] for t in others for z in words]
                col = [table[t, y] for t in others]
                v = table[x, y]
                r = rank(row+[v]) > rank(row)
                c = rank(col+[v]) > rank(col)
                assert not r or c
                strict += int(c and not r)
                if r:
                    missed.append(v)
            assert len(missed) == rank(missed) <= b
            misses += len(missed)
            cases += 1
    assert strict and misses
    return cases, misses, strict


def prefix():
    # Arbitrary fixed groups. Sum of increments at all successive prefixes.
    words = list(product(range(2), repeat=2))
    d = list(product(range(2), words))
    table = {(j, x, y): [(1, j, *x), (1, 1-j, *y), (1, *outer(x, y))]
             for j, x, y in product(range(2), words, words)}
    chains = 0
    for test in product(d, repeat=2):
        P = [[], [], []]
        charged = 0
        for j, (side, u) in enumerate(test):
            for i, rows in enumerate(P):
                start = rank(rows)
                rows.extend(table[j, x, y][i] for x, y in product(words, repeat=2)
                            if (x, y)[side] == u)
                charged += rank(rows)-start
        assert charged == sum(map(rank, P)) <= 4+4+5
        chains += 1
    return chains


def constants():
    # m = 2^s, tau = 2^t. Integer checks, never generate those words.
    checks = 0
    for s in range(64, 257):
        m = 2**s
        for t in range(9, 80):
            tau = 2**t
            if tau**3*s*2**24 > m:
                continue
            b = tau*m*m//64
            h = m*m//(2**22*tau**3)
            u = 2**9*tau*tau
            L = m//(64*tau)
            assert b+1 <= m**4 and h >= m*s
            assert m*m <= 2**23*h*tau**3
            assert 4*s*(m*m//(64*h)) <= m//16
            assert 4*s*u <= m//4096
            assert 64*h*tau*u*64 <= m*m
            assert L*tau*m*64 <= m*m and (L+1)*64*tau > m
            assert m*m*2**22*tau**4*h >= m*m*32*b
            checks += 1
    for m in range(64, 1025, 8):
        paths = sum(comb(m, a) for a in range(m//32+1))
        assert paths**4 <= 2**m
        assert paths*51**(m-m//32)*2**(m//2) <= 100**(m-m//32)
    return checks


if __name__ == '__main__':
    print('penalties and ties', winners())
    print('one fixed side', one_side())
    print('sample triples, misses and strict improvements', sampling())
    print('prefix paths', prefix())
    print('budget cases', constants())
