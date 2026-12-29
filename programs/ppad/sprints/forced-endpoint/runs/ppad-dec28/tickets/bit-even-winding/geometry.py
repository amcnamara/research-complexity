"""Inspect the two witnesses on one square, always fixing the same slot."""
from placements import address, sparse
from grid import inspect
from checks import pairs, rectangle
from expand import direct, expansion


def main():
    assert __debug__
    q, h = 4, 2
    n = 3*q
    height = 9*128*n
    supplied = address(height, 0, 3)
    p = expansion(q,h)
    pts = pairs(q,h) + rectangle(q)
    assert len(set(pts)) == 12
    labels = {}
    for t, (B,F,W) in enumerate(pts):
        D = W-4*q+1
        k = B+F+1
        selected = [(0,3)]
        for g, count in enumerate((F+D, B, B+1-D, F-1)):
            assert count >= 0
            for j in range(count):
                slot = 1+2*n*g+(t*5+g+3+j) % (2*n)
                selected.append((slot,g))
        expected = {address(height,*entry) for entry in selected}
        seam = [(-1 if D >= 0 else 1)*min(y,3*abs(D)) for y in range(height+1)]
        found = inspect(sparse(n, selected, seam))
        assert supplied in found and found == expected
        assert sum(s > 0 for *_,s in found) == k <= n
        assert len(found) == 2*k-1
        assert sum(s for x,_,_,s in found if x >= height//2) == D
        assert len(found) <= 3*abs(2*D-1)
        bit = direct(p,B,F,W)
        assert bit == int(D > 0)
        labels.setdefault(k, []).append(bit)
    print(supplied, "fixed on", len(pts), "grids,", len(pts)*2*height**2, "triangles")
    print(labels)


if __name__ == "__main__":
    main()
