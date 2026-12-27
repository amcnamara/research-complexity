"""Exact checks of the two averaging operators used in path.md, without search."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def gram(t, z):
    n = t*t
    indices = range(n)
    addresses = tuple(product(indices, range(2)))
    columns = tuple(product(range(2), repeat=n))
    row_id = {a: i for i, a in enumerate(addresses)}
    count = comb(n, t) * 2**t
    ga = [[0]*len(addresses) for _ in addresses]
    gb = [[0]*len(columns) for _ in columns]
    for chosen in combinations(indices, t):
        for signs in product(range(2), repeat=t):
            left = [row_id[j, r ^ z] for j, r in zip(chosen, signs)]
            right = [k for k, y in enumerate(columns)
                     if tuple(y[j] for j in chosen) == signs]
            assert (len(left), len(right)) == (t, 2**(n-t))
            for i, k in product(left, right):
                j, b = addresses[i]
                assert columns[k][j] ^ b == z
            for matrix, support in ((ga, left), (gb, right)):
                for i, k in product(support, repeat=2):
                    matrix[i][k] += 1

    def scale(g, size):
        # Input L2 uses probability mass 1/len(g), giving the factor len(g).
        return [[F(entry*len(g), count*size**2) for entry in row] for row in g]

    def verify(g, basis):
        vectors = []
        values = []
        for f, expected in basis:
            assert any(f)
            assert all(sum(x*y for x, y in zip(f, v)) == 0 for v in vectors)
            vectors.append(f)
            assert all(sum(x*y for x, y in zip(row, f)) == expected*value
                       for row, value in zip(g, f))
            values.append(expected)
        assert len(vectors) == len(g)
        assert values[0] == 1 and max(values[1:]) == F(1, t)
        return values

    def row_basis():
        yield [1]*len(addresses), F(1)
        for j in indices:
            yield [(-1)**b * (i == j) for i, b in addresses], F(1, t)
        for j in range(1, n):
            yield [(i < j) - j*(i == j) for i, b in addresses], F(n-t, t*(n-1))

    def column_basis():
        for k in range(n+1):
            for subset in combinations(indices, k):
                yield [(-1)**sum(y[j] for j in subset) for y in columns], F(comb(t, k), comb(n, k))

    a = verify(scale(ga, t), row_basis())
    b = verify(scale(gb, 2**(n-t)), column_basis())
    # Tensor eigenvalues. A product with at least one centered factor contracts.
    for eig in (a, b):
        assert max(x*y for x, y in product(eig, repeat=2) if x*y != 1) == F(1, t)
    print(f"t={t}, target={z}, {count} restrictions, dimensions {len(a)} and {len(b)}, "
          f"both centered squared norms 1/{t}")


def paths():
    tests = 0
    for length in range(1, 11):
        for word in product(range(2), repeat=length):
            for start in range(length):
                for stop in range(start+1, length+1):
                    inside = word[start:stop]
                    forced = (0,)*start + inside + (1,)*(length-stop)

                    def transitions(bits):
                        w = (0,)+bits+(1,)
                        return [j for j in range(len(w)-1) if w[j] != w[j+1]]

                    assert transitions(forced) == [start+i for i in transitions(inside)]
                    tests += 1
    print(f"{tests} comparisons with both interval boundaries")


if __name__ == "__main__":
    for side in (0, 1):
        gram(2, side)
    paths()
