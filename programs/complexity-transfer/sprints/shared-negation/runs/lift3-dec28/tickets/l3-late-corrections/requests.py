"""Test the clipped old tag, lower prefix approximation and joint requests."""
from collections import Counter
from itertools import product


def exercise(k, P, d):
    N, stats = 1 << k, Counter()
    H = N//2
    w = P//(H+1)+1
    c = d//w//2
    assert c > 0
    skip = c.bit_length()-1
    eps = (1 << skip)-1
    groups = [(a, min(N-1, a+c-1)) for a in range(0, N, c)]
    for hi in (False, True):
        def code(p):
            return max(p-H, 0) if hi else min(p, H-1)

        def signed(tag):
            return max(0, tag-2*H) if hi else min(tag, 2*H-1)

        vals = [signed(tag) for tag in range(2*N)]
        assert sorted(vals) == vals
        for p, sign, v in product(range(N), range(2), range(P+1)):
            if not hi and p >= H:
                continue
            if hi and sign and p < H:
                continue
            stats["low_negative"] += hi and p < H
            rank = code(p)+v//w
            Z = v+sign*d
            assert rank < N
            assert signed(2*p+sign)+2*(v//w) == 2*rank+sign
            stats["signed"] += 1
            lo = code((p >> skip) << skip)
            assert lo <= code(p) <= lo+eps
            must, ban, mask = 0, 0, 0
            for t, (a, b) in enumerate(groups):
                good = sign and rank >= a
                bad = not sign and rank <= b
                out = Z+w*lo >= w*(b+1)
                assert not (bad and out or good and not out)
                mask |= int(out) << t
                must |= int(good) << t
                ban |= int(bad) << t
                stats["tests"] += 1
            # An increasing table of prefix queries is evaluated by the
            # single old traversal. Check its threshold algebra separately.
            for req in range(1 << len(groups)):
                earliest = (req & -req).bit_length()-1
                value = bool(req and Z+w*lo >= w*(groups[earliest][1]+1))
                assert value == bool(req & mask)
                assert value or not req & must
                assert not value or (req | ban) != ban
                stats["requests"] += 1
    print(k, P, d, w, c, skip, dict(stats))


if __name__ == "__main__":
    for spec in [(3, 11, 6), (4, 21, 16), (5, 45, 40), (6, 100, 96)]:
        exercise(*spec)
