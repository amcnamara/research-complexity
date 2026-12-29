"""Direct moments on the two-population and terminal-population witnesses."""
from expand import C, direct, expansion, raw, select


def pairs(q, h):
    # Raw W, with both rounding endpoints represented.
    return [(B, F, W) for B, F, u, v in (
        (0, 3*q-h, q+h-1, 3*q),
        (q-h, q, 3*q-1, 5*q-h),
        (q, q-h, 3*q+h-1, 5*q),
        (2*q-h, q, 3*q-1, 5*q-1))
        for W in (u, v)]


def rectangle(q):
    return [(0, 3*q-1, q), (0, 3*q-1, 2*q),
            (q, 2*q-1, 5*q), (q, 2*q-1, 2*q)]


def valid(q, pts):
    for B, F, W in pts:
        z = W-4*q
        assert B >= 0 and F >= 1 and B+F < 3*q
        assert min(B-z, F+1+z) >= 0
        assert 3*abs(2*z+1) >= 2*(B+F)+1
    assert len(set(pts)) == len(pts)
    assert sum(W >= 4*q for B, F, W in pts) % 2 == 1


def moments(pts, bound, step):
    masks = [[sum(C(r[k], i) << t for t, r in enumerate(pts))
              for i in range(bound)] for k in range(3)]
    count = 0
    for l in range(0, bound, step):
        for i in range(bound-l):
            prod = masks[2][l] & masks[0][i]
            for j in range(bound-l-i):
                assert (prod & masks[1][j]).bit_count() % 2 == 0
                count += 1
    return count


def main():
    assert __debug__
    sizes = raw_tests = fixed_tests = rows = 0
    for n in range(2, 7):
        q = 2**n
        for a in range(1, n):
            h = 2**a
            pts = pairs(q, h)
            valid(q, pts)
            assert {B+F+1 for B, F, _ in pts} == {2*q-h+1, 3*q-h+1}
            raw_tests += moments(pts, 3*q+h, h)
            p = expansion(q, h)
            for B, F, W in pts:
                assert direct(p, B, F, W) == int(W >= 4*q)
                assert select(q//h, B//h, F//h, W//h) == int(W >= 4*q)
            sizes += 1
        pts = rectangle(q)
        valid(q, pts)
        fixed_tests += moments(pts, 2*q, 1)
        fixed = {(2*q, 0, 0), (q, 0, q)}
        for B,F,W,v in raw(q):
            if B+F+1 == 3*q:
                rows += 1
                assert direct(fixed, B, F, W) == v
    print(sizes, "scale pairs,", raw_tests, "raw column sums")
    print(fixed_tests, "unrestricted rectangle sums,", rows, "terminal rows")


if __name__ == "__main__":
    main()
