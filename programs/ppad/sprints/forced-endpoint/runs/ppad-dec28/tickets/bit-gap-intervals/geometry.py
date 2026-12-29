"""Realize the eight winding rows on one square with a fixed supply."""
from placements import address, sparse
from grid import inspect
from rounded import examples


def check(q, h):
    n = 3*q-h+1
    H = 9*128*n
    supplied = address(H, 0, 3)  # first slot, a right negative
    cases = 0
    for B, F, W, bit in examples(q, h):
        D = W-4*q+1
        k = B+F+1
        A = D+F
        E = k-A
        placed = [(0, 3)]
        for group, size in enumerate((A, B, E, F-1)):
            for j in range(size):
                # Vary locations across rows within four independent pools.
                i = 1+group*(2*n)+(cases+3*group+j) % (2*n)
                placed.append((i, group))
        expected = {address(H, i, group) for i, group in placed}
        seam = [(-1 if D >= 0 else 1)*min(y, 3*abs(D)) for y in range(H+1)]
        actual = inspect(sparse(n, placed, seam))
        assert actual == expected and supplied in actual and len(actual) == 2*k-1
        right = sum(sign for x, _, _, sign in actual if x >= H//2)
        assert right == D and int(right > 0) == bit
        assert 3*abs(2*right-1) >= len(actual)
        assert sum(s == 1 for *_, s in actual) <= n
        cases += 1
    assert cases == 8
    print(cases, 'complete grids at cap', n, 'with supply', supplied,
          'and', cases*2*H*H, 'triangles')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    check(4, 2)
