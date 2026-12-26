"""Finite checks for gap.md. Run python3 -B gap.py with assertions on."""
from itertools import combinations, product
from random import Random


def test_cut(r, edges, inside, chosen, aux, rng):
    # Each chosen vertex is opposite the low auxiliary bit of its edge.
    toggles = [u if (u in inside) != aux[j][0] else v
               for j in chosen for u, v in [edges[j]]]
    assert len(set(toggles)) == len(chosen)
    assert all((v in inside) != aux[j][0] for v, j in zip(toggles, chosen))
    points = []
    for row in product((0, 1), repeat=len(toggles)):
        x = [0] * r
        for v, b in zip(toggles, row):
            x[v] = b
        a = c = 0
        for j, ((u, v), (iy, iz)) in enumerate(zip(edges, aux)):
            z, y = divmod(x[u]+x[v], 2)
            d = x[u]*(u in inside) + x[v]*(v in inside) - y*iy - 2*z*iz
            f = x[u]*(u not in inside) + x[v]*(v not in inside)
            f -= y*(not iy) + 2*z*(not iz)
            assert d + f == 0 and -3 <= d <= 2 and -3 <= f <= 2
            if j in chosen:
                assert abs(d) == y and z == 0
            a += d * 8**j
            c += f * 8**j
        assert c == -a
        points.append((a, c))
    points.sort()
    s = len(points)
    assert len({a for a, _ in points}) == s == len({c for _, c in points})
    scale, error = 2**(4*r), 2**r+2
    assert 4*s*error < 2*scale
    exact = [[scale*abs(a+c) for _, c in points] for a, _ in points]
    for i, (a, _) in enumerate(points):
        for j, (_, c) in enumerate(points):
            assert (1 + scale*(a+c) > 0) == (i >= j)
            assert abs(abs(1+scale*(a+c))-exact[i][j]) <= 1
    # Include extreme, asymmetric errors on the entire grid.
    perturbed = [[v + rng.choice((-error, error)) for v in row] for row in exact]

    def mixed(h, i, j):
        return h[i+1][j+1] - h[i][j+1] - h[i+1][j] + h[i][j]

    for i in range(s-1):
        row = [mixed(perturbed, i, j) for j in range(s-1)]
        for j, entry in enumerate(row):
            expect = -2*scale*(points[i+1][0]-points[i][0]) if i == j else 0
            assert mixed(exact, i, j) == expect
            assert abs(entry-expect) <= 4*error
        assert 2*abs(row[i]) > sum(map(abs, row))
    return s*s


def run(r):
    # Small dense examples test the digit argument separately from sparsity.
    rng = Random(20261226)
    edges = list(combinations(range(r), 2))
    splits = cuts = entries = 0
    for size in range((r+2)//3, 2*r//3+1):
        for subset in combinations(range(r), size):
            inside = set(subset)
            used = set()
            chosen = []
            for j, (u, v) in enumerate(edges):
                if (u in inside) != (v in inside) and not used.intersection((u, v)):
                    chosen.append(j)
                    used.update((u, v))
            assert len(chosen) == min(size, r-size)
            splits += 1
            for bits in product((False, True), repeat=len(chosen)):
                aux = [[rng.randrange(2), rng.randrange(2)] for _ in edges]
                for j, b in zip(chosen, bits):
                    aux[j][0] = b
                entries += test_cut(r, edges, inside, chosen, aux, rng)
                cuts += 1
    print(f"K{r} splits={splits} placements={cuts} crossed entries={entries}")


if __name__ == "__main__":
    run(6)
    run(8)
