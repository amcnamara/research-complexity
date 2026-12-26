"""Fixed inputs and projections of every compatible invariant literal refinement."""
from itertools import combinations, permutations, product
from math import comb, factorial, perm
from single import subsets


def floor_power(n):
    assert n >= 1
    return 1 << (n.bit_length()-1)


def cycles(cells, turns):
    todo = set(cells)
    result = []
    while todo:
        orb = {todo.pop()}
        while True:
            more = {g(i, j) for i, j in orb for g in turns} - orb
            if not more:
                break
            assert more <= todo
            todo -= more
            orb.update(more)
        result.append(frozenset(orb))
    return result


def coupled(m, n, k):
    assert 2*k <= n < m
    q = 1 + (m-n+k-1)//k
    rem = m-q*k
    assert 0 <= rem <= n-k
    return q, rem


def columns(m, n, k):
    q, rem = coupled(m, n, k)
    board = {(i, i % k) for i in range(q*k)}
    board.update((q*k+i, k+i) for i in range(rem))

    def turn(i, j):
        return (i-i%k+(i+1)%k if i < q*k else i, (j+1)%k if j < k else j)

    p = cycles(board, [turn])
    z = cycles(set(product(range(m), range(n)))-board, [turn])
    assert len(p) == q+rem
    assert sorted(len(s) for s in p) == [1]*rem+[k]*q
    count = 0
    # Each compatible invariant negative mask is an arbitrary subset
    # of z, which can only increase the cost of the positive projection.
    for chosen in subsets(range(len(p))):
        positives = set().union(*(p[j] for j in chosen))
        if len({j for _, j in positives}) == len(positives):
            continue
        count += 1
        layers = {i//k for i, _ in positives if i < q*k}
        assert len(layers) >= 2
        for group in layers:
            assert all((k*group+j, j) in positives for j in range(k))
    assert count == (2**q-q-1)*2**rem
    return count, count*2**len(z)


def price(n, k):
    # Restrict to the two forced layers. Each of k named holes
    # receives an unordered pair. Changing the hole subset is independent.
    patterns = {tuple(tuple(sorted(w[i:i+2])) for i in range(0, 2*k, 2))
                for w in permutations(range(2*k))}
    assert len(patterns)*2**k == factorial(2*k)
    holes_only = set(permutations(range(n), k))
    assert len(holes_only) == perm(n, k)
    all_images = {(h, t) for h in combinations(range(n), k) for t in patterns}
    assert len(all_images) == comb(n, k)*factorial(2*k)//2**k
    print('holes/layersize', n, k, 'rows/holes/joint',
          len(patterns), len(holes_only), len(all_images))


def independent(m, n):
    h = floor_power(n//8)
    q = (m-n+3*h-1)//(3*h)
    rem = m-q*4*h
    assert 0 <= rem <= n-q*h
    if n > 32:
        return
    board = {(4*h*l+i, h*l+j)
             for l in range(q) for i in range(4*h) for j in range(h)}
    board.update((4*h*q+i, q*h+i) for i in range(rem))
    def g(i, j):
        return i-i%(4*h)+(i+1)%(4*h) if i < 4*h*q else i, j
    def f(i, j):
        return i, j-j%h+(j+1)%h if j < h*q else j
    assert sorted(map(len, cycles(board, [g, f]))) == [1]*rem+[4*h*h]*q
    assert 4*h*h*64 >= n*n


def empty_rows(m, n):
    k = floor_power(m)
    assert m-k <= n
    board = {(i+k, i) for i in range(m-k)}
    def turn(i, j):
        return (i+1)%k if i < k else i, j
    z = cycles(set(product(range(m), range(n)))-board, [turn])
    assert len([a for a in z if len(a) == k]) == n
    assert sum(len(a) for a in z if (0, next(iter(a))[1]) in a and
               next(iter(a))[0] < k) == k*n


if __name__ == "__main__":
    cases = projections = refinements = 0
    for n in range(1, 257):
        for m in range(n+1, 2*n+1):
            if n <= 32:
                empty_rows(m, n)
            if n >= 8:
                independent(m, n)
            if n >= 4:
                k = floor_power(n//2)
                coupled(m, n, k)
                if n <= 12:
                    a, b = columns(m, n, k)
                    cases += 1
                    projections += a
                    refinements += b
    print('coupled cases/positive projections/full columns',
          cases, projections, refinements)
    for n, k in [(4, 2), (6, 3), (8, 4)]:
        price(n, k)
    # With one common hole even a transitive rotation fixes the
    # all-positive term on it. Row orbit price one, joint price n.
    for m in (4, 8, 16):
        board = {(i, 0) for i in range(m)}
        assert len(cycles(board, [lambda i, j: ((i+1) % m, j)])) == 1
        assert all({(i, 0), (j, 0)} != {((i+1) % m, 0), ((j+1) % m, 0)}
                   for i, j in combinations(range(m), 2))
