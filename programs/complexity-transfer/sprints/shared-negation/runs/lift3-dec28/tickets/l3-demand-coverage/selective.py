"""Small checks of the occupancy, domain and true-count arguments."""
from itertools import combinations, product


def distinct():
    # Restrictions to an arbitrary possible set versus its difference set.
    count = 0
    for d in range(1, 5):
        for size in range(2, min(6, 1 << d)+1):
            for vals in combinations(range(1 << d), size):
                changes = {tuple((j & (v ^ vals[0])).bit_count() & 1 for v in vals[1:])
                           for j in range(1 << d)}
                changes.discard((0,)*(size-1))
                signs = {tuple((j & v).bit_count() & 1 for v in vals)
                         for j in range(1 << d)}
                assert len([s for s in signs if any(s) and not all(s)]) >= len(changes)
                count += 1
    return count


def occupancy():
    # Every nonempty subset of the two-level four-letter tree.
    count = 0
    for mask in range(1, 1 << 16):
        classes = [(mask >> j) & 15 for j in range(0, 16, 4)]
        first = sum(x != 0 for x in classes)
        second = max(x.bit_count() for x in classes)
        assert mask.bit_count() <= first * second
        p = (first >= 3) + (second >= 3)
        assert mask.bit_count() <= 4**p * 2**(2-p)
        count += 1
    return count


def clocks():
    count = 0
    for n in range(1, 65):
        for l, k in product(range(1, n+1), repeat=2):
            first_copies = k - int(k > l)
            assert first_copies == (k if l >= k else k-1)
            for width in (2, 3, 5, 13, 19):
                assert (k % width == first_copies % width) == (l >= k)
                count += 1
    return count


def bounds():
    checks = 0
    for ell in (32, 48, 64, 96, 128, 256, 512, 1024, 2048, 4096, 8192):
        P = 1 << ell
        for H in (1, ell, ell**2, ell**3):
            r = ell**2+H
            a = P//(256*r)
            n = r*a
            if a < 64*r:
                continue
            for g in {16, ell//2, ell}:
                B = P-2*n-2*a-r-g
                K = 15*P
                assert K+n-r+n+2*a+2*r+B+g == 16*P
                assert 2*n+2*a+r+1+B <= P+2*g
                assert 9*n+2*a+r+1 <= P+2*g
                ncols = K+16*n+2*n+4*a+3*n+B+2*g-1
                assert ncols <= 16*P+19*n+2*a+g <= 18*P
                assert (a//(8*r))*(2*r) <= a//4
                checks += 1
            # Only test the asymptotic entropy inequalities after enough slack.
            if ell >= 4096:
                s = (r+63)//64
                assert n*s+8*n+7*n*(ell+1-s) < -n
                for degree in (1, 4, 8, 64):
                    loss = 1+degree*ell+2*r*r+a*degree*ell
                    assert 2*(r-1)*a-16*loss >= r*a
                    assert 32*s <= r
                    checks += 1
    return checks


if __name__ == "__main__":
    print("distinct restrictions", distinct())
    print("two-level families", occupancy())
    print("cut comparisons", clocks())
    print("lift and entropy budgets", bounds())
