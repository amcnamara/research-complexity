"""Small exact tests for the logarithmic bin argument.
The columns below start after physical signature recognition.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

counts = Counter()


def span(rows):
    out = {0}
    for r in rows:
        out |= {x ^ r for x in out}
    return out


def orthogonal(rows, n):
    # Enumerate only this small model.
    return {x for x in range(1 << n)
            if all(not ((x & r).bit_count() & 1) for r in rows)}


def basis(vectors):
    b, space = [], {0}
    for v in sorted(vectors):
        if v not in space:
            space |= {x ^ v for x in space}
            b.append(v)
    assert space == set(vectors)
    return b


# Two representatives in a bundle share 11 coordinates. Each uses the
# kernel of the checks with columns (1,i) for i=0,...,10. Add up to
# two optional pairs of coordinates with a pin at either end.
n0 = 11
checks = [(1 << n0)-1] + [sum(1 << i for i in range(n0) if i >> j & 1)
                           for j in range(4)]
code = orthogonal(checks, n0)
assert len(code) == 64 and min(w.bit_count() for w in code if w) >= 4
base = basis(code)
assert {w & 3 for w in code} == {0,1,2,3}


def model(mask, slack=False):
    left = list(base)
    right = list(base)
    for j in range(2):
        if mask >> j & 1:
            a = n0 + 2*j
            if not slack:
                left.append(1 << a)
            right.append(1 << (a+1))
            # The unpinned value can feed old checks.
            if not slack:
                left[j] ^= 1 << (a+1)
                right[j+2] ^= 1 << a
    S = (1 << n0) - 1
    S |= sum(3 << (n0+2*j) for j in range(2) if mask >> j & 1)
    dual = span(left) & span(right)
    assert min(x.bit_count() for x in dual if x) >= 4
    assert {w & 3 for w in dual} == {0,1,2,3}
    if not slack:
        assert len(left) == len(right) == (S.bit_count()+1)//2
    # Difference assignments for all free switches.
    solutions = [(a,b) for a in orthogonal(left,n0+4) if not a & ~S
                 for b in orthogonal(right,n0+4) if not b & ~S and a ^ b < 4]
    assert all(a == b for a,b in solutions)
    union = 0
    for a,b in solutions:
        union |= a | b
    return S,union,solutions


def index_set(s):
    return frozenset(i for i in range(s.bit_length()) if s >> i & 1)


def test_bin():
    local = [model(m) for m in range(4)]
    # All possible stars at either bundle. Neither the search nor
    # pruning has access to which star is real except via its marks.
    stars = [(index_set(s),index_set(live),[index_set(a|b) for a,b in sol])
             for s,live,sol in local]
    assert all(live == index_set((1 << n0)-1) for _,live,_ in stars)
    all_ids = index_set((1 << (n0+4))-1)
    stars += [(frozenset(),frozenset(),[frozenset()])]
    d = 3
    for (X,L,witness),offset in product(stars, range(d)):
        # Other bundles contribute an arbitrary common additive count.
        u = len(X) + d-1-offset

        @lru_cache(None)
        def reject(J,root):
            if len(X-J)+len(J) > u:
                counts["count exits"] += 1
                return True
            if len(J) == d:
                counts["depth exits"] += 1
                return False
            for Y,live,_ in stars:
                if not J <= Y:
                    continue
                if root is not None and root not in live:
                    continue
                if X-Y:  # positive conflict
                    counts["conflicts"] += 1
                    continue
                counts["extension clauses"] += 1
                if not any(reject(J | {i},root) for i in sorted(Y-J)):
                    return False
            return True

        absent = all(reject(frozenset({i}),None) for i in all_ids)
        assert absent == (not X)
        lower = frozenset(i for i in all_ids
                          if not reject(frozenset({i}),i))
        assert L <= lower <= X
        counts["seed labels"] += len(all_ids)
        # The second computation is implemented by dualization in the
        # circuit. In this model all active edges share both endpoints.
        def prune(A):
            return frozenset().union(*(w for w in witness if w <= A))
        assert prune(X) == prune(lower) == L
        counts["profiles"] += 1

    # Releasing one pin changes local excess. A new pair now has a
    # genuine degree of freedom even though the dual distance holds.
    old,_,_ = model(0)
    new,live,_ = model(1,True)
    assert (new ^ old).bit_count() == 2
    assert (live & ~old).bit_count() == 1
    counts["slack failures"] += 1


def sandwich():
    # Vary seed uncertainty and allow many rounds of dependencies.
    # f_i(A) = [i in A and its successor (if present) is in A].
    for n in range(1,8):
        I = frozenset(range(n))
        def step(A):
            return frozenset(i for i in A if i+1 == n or i+1 in A)
        def iterate(A):
            for _ in range(n):
                A = step(A)
            return A
        for m in range(1 << n):
            X = I & index_set(m)
            Z = iterate(X)
            for k in range(len(X-Z)+1):
                for extra in combinations(X-Z,k):
                    Y = Z | set(extra)
                    assert iterate(Y) == Z
                    counts["sandwiches"] += 1
            if iterate(X) != step(X):
                counts["needs repetition"] += 1


if __name__ == "__main__":
    test_bin()
    sandwich()
    print(dict(counts))
