"""Toy controls for simultaneous parity tests. No host simulation."""
from itertools import product, combinations
from collections import Counter

out = Counter()


def image(words, mask):
    return {x & mask for x in words}


def flats(n):
    # All affine subsets of a fixed four-bit star, including empty.
    out = {frozenset([0])}
    for i in range(n):
        out |= {A | frozenset(a ^ x for a in A) for A in out for x in range(1 << n)}
    return {frozenset(x ^ s for x in A) for s in range(1 << n) for A in out} | {frozenset()}


def check_flats():
    F = flats(4)
    for X in F:
        masks = [a for a in range(16) if a.bit_count() <= 2]
        domains = [(m, image(X, m)) for m in masks]
        approx = {x for x in range(16) if all((x & m) in vals for m, vals in domains)}
        inc = sum(len(image(X, 1<<i)) > 1 for i in range(4))
        free = sum(all(x ^ (1<<i) in X for x in X) for i in range(4))
        if inc <= 2 or free >= 2:
            assert approx == X
            out['admitted'] += 1
        if approx != X:
            out['losses'] += 1
            assert inc >= 3 and free <= 1
    even = {a for a in range(16) if (a & 7).bit_count() % 2 == 0}
    assert all(image(even, m) == image(range(16), m) for m in masks)
    out['flats'] = len(F)


def signed_graph():
    # 0 is a fixed reference. Parallel edges may prescribe both signs.
    n = 4
    pairs = list(combinations(range(n), 2))
    for relations in product(range(4), repeat=len(pairs)):
        paths = [1<<i for i in range(2*n)]
        for (u,v), R in zip(pairs, relations):
            for a,b in product([0,1], repeat=2):
                if R >> (a^b) & 1:
                    paths[2*u+a] |= 1 << (2*v+b)
                    paths[2*v+b] |= 1 << (2*u+a)
        for k in range(2*n):
            for i in range(2*n):
                if paths[i] >> k & 1:
                    paths[i] |= paths[k]
        ok = all(not (paths[2*i] >> (2*i+1) & 1) for i in range(n))
        exact = any(all(not (R & ~(1 << ((x>>i ^ x>>j) & 1)))
                        for (i,j),R in zip(pairs,relations)) for x in range(0,1<<n,2))
        assert ok == exact
        out['systems'] += 1
        out['consistent'] += ok


def pairing():
    # Internal terminals can force the loss of extra strands.
    for n in range(3, 14):
        parent = [(i-1)//2 for i in range(n)]
        leaves = range(n)
        for setbits in product([0,1], repeat=len(leaves)):
            mark = dict(zip(leaves, setbits))
            unused = {}
            pairs = []
            for i in reversed(range(n)):
                pending = [[i]] if mark.get(i) else []
                for j in [2*i+1,2*i+2]:
                    if unused.get(j):
                        pending.append(unused[j]+[i])
                if len(pending) >= 2:
                    pairs.append(pending[0]+list(reversed(pending[1][:-1])))
                    unused[i] = []
                else:
                    unused[i] = pending[0] if pending else []
            assert 4*len(pairs)+1 >= sum(setbits)
            visited = set()
            for path in pairs:
                assert all(parent[i] == j or parent[j] == i for i,j in zip(path,path[1:]))
                assert mark[path[0]] and mark[path[-1]]
                assert not visited.intersection(path)
                visited.update(path)
            out['pairings'] += 1


def conjunction():
    # Both orientations are exposed on the product rows, and zero
    # stays feasible separately even when parity is impossible.
    for a,b in product([False,True],repeat=2):
        left,right = {0} | ({1} if a else set()), {0} | ({1} if b else set())
        for length in range(1,9):
            for parities in product([0,1],repeat=length+1):
                if sum(parities)%2 != 1:
                    continue
                full = []
                for d in left:
                    trace = [d]
                    for p in parities:
                        trace.append(trace[-1]^p)
                    if trace[-1] in right:
                        full.append(trace)
                assert bool(full) == (a or b)
                if a and b:
                    assert all(set(pair) == {0,1} for pair in zip(*full))
                out['path masks'] += 1


if __name__ == '__main__':
    check_flats()
    signed_graph()
    pairing()
    conjunction()
    print(dict(out))
