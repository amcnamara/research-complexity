"""Finite tests of formal differences, sparse masks, and the local product choices."""
from itertools import combinations, product
from radix import basis, contract, decompose, mul, rows, toggle
from lift import binary, by_profiles, pair


def subsets(items, through):
    for j in range(through+1):
        yield from combinations(items, j)


def difference(e, t):
    digits = [(i, 1 << j) for i, a in enumerate(e)
              for j in range(a.bit_length()) if a & (1 << j)]
    result = set()
    for J in subsets(range(t), t):
        for choices in product(J, repeat=len(digits)):
            mon = [0]*(len(e)*t)
            for (i, power), u in zip(digits, choices):
                mon[u*len(e)+i] += power
            toggle(result, tuple(mon))
    return result


def polarization():
    count = 0
    for e in [(i,) for i in range(1, 17)] + list(product(range(4), repeat=2))[1:]:
        d = sum(x.bit_count() for x in e)
        top = difference(e, d)
        assert top and not difference(e, d+1)
        count += 1
    assert difference((3,), 2) == {(1, 2), (2, 1)}
    assert difference((2**150,), 1) == {(2**150,)}
    print("top and next differences", count)


def masks():
    ground = set(range(6))
    I0, *indices = [frozenset(a) for a in combinations(range(6), 3)]
    # The ball identifies every squarefree polynomial of degree <=2.
    ball = [frozenset(a) for a in subsets(range(len(indices)), 2)]
    table = {a: {tuple(sorted(b)) for b in ball if b <= a} for a in ball}
    assert len(basis(table)[0]) == len(ball) == 191

    def decode(mask):
        def reduced_query(point):
            return sum(indices[i] <= point for i in mask) % 2
        all_bits = reduced_query(ground)
        active = [i for i in ground if all_bits ^ reduced_query(ground - {i})]
        return {I0} ^ {frozenset(J) for J in combinations(active, 3)}

    for mask in subsets(range(len(indices)), 1):
        assert decode(mask) == {I0} | {indices[j] for j in mask}
    # Extra masks have no correctness obligation. Exhibit a cubic dependence.
    target = frozenset((3, 4, 5))
    positions = [indices.index(frozenset((0, 1, i))) for i in target]
    assert sum(target in decode(mask) for mask in subsets(positions, 3)) % 2 == 1
    print("ball rank", len(ball), "one-term decodings", len(indices)+1, "cubic control passed")


def product_choices():
    count = 0
    for n in (2, 4):
        # All monomials for n=2, all affine forms for n=4.
        terms = [a for a in product(range(2), repeat=n) if n == 2 or sum(a) <= 1]
        polynomials = [set(a) for a in subsets(terms, len(terms))]
        for A, B in product(polynomials, repeat=2):
            def lift(F):
                return {binary(a, 2) for a in F}
            expected = lift(mul(A, B))
            for U, V, W in ((A, B, set()), (A, A ^ B, A), (B, A ^ B, B)):
                data = mul(lift(U), lift(V))
                resolved = by_profiles(data, 2, {pair(e, 2) for e in data})
                shifted = {tuple(z for x in a for z in (0, x)) for a in W}
                assert resolved ^ shifted == expected
            count += 1
    G = {(1, 1, 0), (0, 1, 1), (0, 0, 1)}
    A = G
    for j in range(1, 121):
        B = A ^ {(0, 0, 0)}
        raw = mul(A, B)
        shifted = {tuple(2*x for x in a) for a in A}
        assert A ^ B == {(0, 0, 0)}
        assert mul(A, A ^ B) ^ shifted == raw
        A = raw ^ A
        assert A == {tuple(x << j for x in a) for a in G}
    print("three product choices", count, "hidden iterates", j)


def dense_chain():
    n, D = 4, 2
    zero = (0,)*n
    G = {tuple(int(i in S) for i in range(n))
         for S in combinations(range(n), D) if sum(S) % 2}
    B = G ^ {zero}
    stages = choices = placements = 0
    A = G
    for t in range(1, 16):
        U = mul(A, B)
        result = U ^ A
        b = (t+1).bit_length()-1
        if t+1 != 1 << b:
            A = result
            continue
        q = 1 << b
        assert result == {tuple(q*x for x in a) for a in G}
        stages += 1
        if b >= 2:
            a, d = ({binary(e, b+1) for e in P} for P in (A, B))
            for u, v in ((a, d), (a, a ^ d), (d, a ^ d)):
                raw = mul(u, v)
                profiles = {pair(e, b+1) for e in raw}
                assert len(profiles) >= len(G)
                assert max(len(C) for T, C in profiles) >= b*D
                for e in G:
                    witness = tuple(z for x in e for z in [2*x]+[x]*(b-1)+[0])
                    assert witness in raw
                choices += 1
        for exponents in product(range(1, b+2), repeat=n):
            alphabet = tuple(1 << e for e in exponents)
            keep = {i for i, e in enumerate(exponents) if e == b}
            def supported(m):
                return all(i in keep or x == 0 for i, x in enumerate(m))
            GU = {m for m in G if supported(m)}
            if not GU:
                continue
            block = rows(U, alphabet)
            assert GU <= block[zero]
            assert all(not GU & row for r, row in block.items() if r != zero)
            assert zero in basis(block)[0]
            scalars = []
            for source, digit in ((A, q-1), (B, 1)):
                part = rows(source, alphabet)
                _, arrays = decompose(part)
                key = tuple(x*digit for x in next(iter(GU)))
                assert part[key] == {zero}
                table = next(arr for arr in arrays if key in arr)
                for S in combinations(keep, D):
                    m = tuple(int(i in S) for i in range(n))
                    index = tuple(x*digit for x in m)
                    assert part.get(index, set()) == ({zero} if m in G else set())
                    assert (index in table) == (m in G)
                scalars.append(table)
            carry = contract(*scalars, alphabet, zero)
            assert {m for m in carry if sum(m) == D and supported(m)} == GU
            placements += 1
        A = result
    print("chain stages", stages, "last-product choices", choices, "jump tests", placements)


if __name__ == "__main__":
    polarization()
    masks()
    product_choices()
    dense_chain()
