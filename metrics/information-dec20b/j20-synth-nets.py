"""Exercise both recurrences on a thin diagonal strip with integer tests."""
from itertools import product
from collections import defaultdict

K = 4
# The target norm on real pairs is max(|x|, |y|, K|x-y|).
# The current cube adds B times the infinity norm. All coordinates
# in a loop use one common denominator.


def norm(x, y, B):
    return max(B * max(abs(x), abs(y)), K * abs(x-y))


def run(err):
    # err is the additive gauge error in 256ths; 0 uses exact constants.
    factor, mul = (133, 32) if err else (33, 8)
    radius = 13-err if err else 16
    den = 16*K
    B = 2*K
    old = list(product(range(-8, 9), repeat=2))
    candidates = checks = 0
    sizes = [len(old)]
    while B > 1:
        B //= 2
        den *= factor
        new = []
        # A comparison can only discard across adjacent bins in each
        # transformed coordinate because both are bounded by the norm.
        bins = defaultdict(list)
        for x, y in old:
            for u, v in old:
                candidates += 1
                a, b = mul*(8*x+u), mul*(8*y+v)
                t = norm(a, b, B)
                # Noisy preshrink norm is (133/128)*t/den + err/256.
                if (266*t > (265-err)*den) if err else (t > den):
                    continue
                assert t <= den
                ix = 16*B*a//den
                iy = 16*K*(a-b)//den
                if any(256*norm(a-p, b-q, B) <= radius*den
                       for i in (ix, ix-1, ix+1)
                       for j in (iy, iy-1, iy+1)
                       for p, q in bins.get((i, j), ())):
                    continue
                bins[ix, iy].append((a, b))
                new.append((a, b))
        assert 0 < len(new) <= (44 if err else 33)**2
        assert all(256*norm(a-p, b-q, B) > radius*den
                   for i, (a, b) in enumerate(new) for p, q in new[:i])
        for x, y in product(range(-32, 33), repeat=2):
            if norm(x, y, B) > 32:
                continue
            assert any(norm(den*x-32*p, den*y-32*q, B) <= 4*den for p, q in new)
            checks += 1
        old = new
        sizes.append(len(old))
    return sizes, candidates, checks, den.bit_length()


if __name__ == "__main__":
    for offset in (0, -1, 1):
        print("error/256", offset, "sizes, candidates, grid checks, bits", run(offset))
