"""Fixed small arithmetic tests for the projection and energy bounds."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb


def verify_sweep():
    # n=2 only. The four target scores are 0, x, y, x+y+z.
    # Include repeated directions, mixtures, irrational-free near degeneracy,
    # and projections parallel to either single input.
    directions = [(1, 0, 0), (0, 1, 0), (0, 0, -1), (1, -1, 1),
                  (F(1, 99991), -1, 1), (0, -1, 1), (-1, -1, 1)]
    total = collisions = 0
    for size in (1, 2, 3):
        k = 2**size
        scale = 48*size*(size+1)
        step = F(1, 2*k)
        for family in combinations_with_replacement(directions, size):
            readings = [(x, y, x+y+z) for x, y, z in family]
            witnesses = [max(range(3), key=lambda i: abs(row[i])) for row in readings]
            for weights in product(range(1, size+2), repeat=size):
                values = [sum(t*row[i] for t, i in zip(weights, witnesses, strict=True))
                          for row in readings]
                if all(abs(v) >= F(1, 6) for v in values):
                    break
            else:
                raise AssertionError("No admissible orientation")
            shifts = [tuple((scale if v > 0 else -scale)*c for c in row)
                      for v, row in zip(values, family, strict=True)]
            bad = set()
            corners = set()
            for subset in product((0, 1), repeat=size):
                dx, dy, dz = corner = tuple(sum(s*d for s, d in zip(subset, col, strict=True))
                                            for col in zip(*shifts, strict=True))
                collisions += corner in corners
                corners.add(corner)
                local = set()
                for j in range(k):
                    q = F(j, k)
                    x, y, z = dx, dy-2-q, dz+2*q
                    assert max(abs(x)+step, abs(y), abs(z)) <= 100*size**3
                    a, b = max(0, y), max(x, x+y+z)
                    second = max(a, b+step) + max(a, b-step) - 2*max(a, b)
                    if not any(subset):
                        assert a == b == 0 and second == step
                    else:
                        assert max(a, b) >= 2
                        if abs(a-b) < step:
                            local.add(j)
                        else:
                            assert second == 0
                assert len(local) <= 1
                bad.update(local)
            assert len(bad) < k
            total += 1
    print(total, "two-bit kernel lists,", collisions, "coincident corners beyond first occurrences")


def verify_energy():
    # The two-block test depends only on the two counts a and b.
    for k in range(1, 41):
        rows = [(a*a, -2*a*b, a*a-2*a*b) for a, b in product(range(k+1), repeat=2)]
        for column, bounds in zip(zip(*rows), [(0, k*k), (-2*k*k, 0), (-k*k, k*k)],
                                  strict=True):
            assert (min(column), max(column)) == bounds
    print("Antipodal extrema for 40 block sizes passed")


def verify_decoding():
    for n in range(2, 7):
        points = [x + tuple(a*b for a, b in combinations(x, 2))
                  for x in product((0, 1), repeat=n)]
        lines = {tuple(b-a for a, b in zip(p, q, strict=True))
                 for p, q in combinations(points, 2)}
        # Lexicographic order orients each line by its first changed single.
        assert len(lines) == comb(2**n, 2)
        assert all(next(a for a in row if a) == 1 for row in lines)
        assert sum(sum(map(abs, row)) for row in lines) == (
            n*2**(2*n-2) + 3*comb(n, 2)*2**(2*n-4))
    for x, y in product(range(-2, 3), repeat=2):
        output = set()
        for a, b, c in product((-1, 1), repeat=3):
            if min(a*x, b*y, c*(x-y)) < 0:
                continue
            if a > 0 and c > 0:
                output.add(1)
            elif b > 0 and c < 0:
                output.add(2)
            else:
                output.add(0)
        assert output == {i for i, value in enumerate((0, x, y)) if value == max(0, x, y)}
    print("Distinct field lines through six labels and 25 matching decoder tests passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    verify_sweep()
    verify_energy()
    verify_decoding()
