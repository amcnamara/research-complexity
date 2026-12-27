"""Reroute the three independent switches of terminals.py to prescribed sites."""
from itertools import combinations, permutations, product
from terminals import V, binary, combined, join, local, owner, partitions, perp, stars


def relocated(w, rows, dest):
    """Add one track per owner. Each route here has length zero or one."""
    here = dest.index(w) if w in dest else None
    for row in rows:
        # A distant receiver has its own free end until it meets the sender.
        for value in ((None,) if here is None else
                      (row[-1],) if here == w else (0, 1)):
            bits = []
            for j, edge in enumerate(stars[w]):
                bits.extend(row[3*j:3*j+3])
                for i in owner:
                    on_route = dest[i] != i and i in edge and dest[i] in edge
                    bits.append((row[-1] if w == i else value) if on_route else 0)
            if here is not None:
                bits.append(value)
            yield tuple(bits)


def placements():
    primal = {w: local(w) for w in V}
    dual = {w: perp(primal[w]) for w in V}
    base = {w: combined(w, primal, dual, "both") for w in V}
    totals = fragments = 0
    for dest in permutations(V, 3):
        tables = {w: list(relocated(w, base[w], dest)) for w in V}
        order = [dest.index(w) for w in V if w in dest]
        assert {z for _, z in join(V, tables, 6)} == {
            tuple(x[i] for i in order) for x in binary(3) if x[0] ^ x[1]}
        dims = {}
        for length in (1, 2):
            for W in combinations(V, length):
                ids = [dest.index(w) for w in W if w in dest]
                pairs = set(join(W, tables, 6))
                assert {z for _, z in pairs} == set(binary(len(ids)))
                assert len(pairs) == len({b for b, _ in pairs})
                for flags in binary(3):
                    words = {b for b, z in pairs if all(t <= flags[i] for i, t in zip(ids, z))}
                    dim = len(words).bit_length() - 1
                    assert words and len(words) == 2**dim
                    dims[W, flags] = dim
                    assert dim == dims[W, (0, 0, 0)] + sum(flags[i] for i in ids)
                    fragments += 1
        for pi in partitions(V):
            for flags in binary(3):
                assert sum(dims[W, flags] - dims[W, (0, 0, 0)] for W in pi) == sum(flags)
                totals += 1
    print("placements", 24, "projected partitions", totals, "fragment dimensions", fragments)


def counts():
    # The mandatory value is one flip away from each requested address.
    for target, j in product(range(16), range(4)):
        shift = target ^ (1 << j)
        low, high = ({a ^ shift for a in row} for row in ((0,), (0, 1 << j)))
        assert high - low == {target} and low == high - {target}
    # Three test families. Tests may overlap at frozen inputs. A truth
    # table on one flag and two such inputs is arbitrary. Vary the frozen
    # values, so equal increments are selected only after freezing.
    frozen = ((0, 0), (0, 1), (1, 0), (1, 1))
    cases = 0
    for mask in range(256):
        def bit(i, on):
            a, b = frozen[i]
            return (mask >> (4*on + 2*a + b)) & 1

        def count(flags):
            return (sum(bit(i, x) for i, x in enumerate(flags)),
                    sum(1-bit(i, x) for i, x in enumerate(flags)),
                    sum(x ^ frozen[i][0] for i, x in enumerate(flags)))

        def delta(x, y):
            return tuple(a-b for a, b in zip(x, y))

        baseline = count((0,)*4)
        inc = [delta(count(tuple(int(j == i) for j in V)), baseline) for i in V]
        for flags in binary(4):
            assert delta(count(flags), baseline) == tuple(
                sum(inc[i][j] for i in V if flags[i]) for j in range(3))
            cases += 1
        for step in set(inc):
            values = {}
            for flags in binary(4):
                if all(inc[i] == step for i in V if flags[i]):
                    assert values.setdefault(sum(flags), count(flags)) == count(flags)
    # A shared test may have equal singleton increments but distinguish pairs.
    shared = lambda z: z[0] & z[1]
    assert {shared(z) for z in binary(3) if sum(z) == 1} == {0}
    assert {shared(z) for z in binary(3) if sum(z) == 2} == {0, 1}
    print("address translations", 64, "count assignments", cases, "shared AND fails as expected")


if __name__ == "__main__":
    placements()
    counts()
