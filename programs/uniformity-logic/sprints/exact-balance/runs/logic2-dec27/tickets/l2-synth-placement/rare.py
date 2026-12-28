"""Literal placement, normalized amplification, and rare comparison controls."""
from fractions import Fraction as Q
from math import comb, perm, isqrt


def draw(total, x, a, l):
    return Q(perm(x, a)*perm(total-x, l), perm(total, a+l))


def edge_checks():
    cases = averages = 0
    for n in range(10, 62, 2):
        h, N = n//2-1, n-1
        for x in range(h+1):
            g = 2*(h-x)
            for r in range(min(n//4, 9)):
                average = 0
                for a in range(r+1):
                    l = r-a
                    p = draw(N, h, a, l)
                    mass = draw(N, x, a, l) / p
                    for z in (0, 1):
                        next_p = draw(N, h, a+z, l+1-z)
                        child = draw(N, x, a+z, l+1-z) / next_p
                        cap = (h-a) if z else (N-h-l)
                        assert child-mass == (1-2*z)*g*mass/(2*cap)
                        average += comb(r, a)*next_p*abs(child-mass)
                        cases += 1
                assert average == Q(g, N-r)
                averages += 1
    return cases, averages


def amplification():
    cases = 0
    for k in range(2, 12):
        r = 2**k
        n = 16*r*r
        pi = Q(perm(n//2, r), perm(n-1, r))
        assert pi <= Q(1, 2**(r-1))
        for mix in (pi, pi*pi):
            m = 1-mix+mix/pi
            tv = mix/pi/m
            assert m-1 == mix*(1/pi-1)
            assert tv >= mix / (2*pi)
            if mix == pi:
                assert tv > Q(1, 2)
            cases += 1
    return cases


def tied(n, side, c, tagged, small):
    # Duplicate a complete accepted nonisolate component, tying the two orders.
    N, h, j = n-1, n//2-1, n//2
    size = 2*c*side**2
    w = size-2
    u = N-w
    pad = N-2*(size-1)
    assert pad > 10 and pad % 2 == 1 and w > 4
    if small:
        # Edges and a P3. All pad slots pass the optional component test.
        tag, edges = pad, pad-3
    else:
        # P3's, followed if necessary by one P4 or P5.
        tag = pad if pad % 3 == 0 else (pad//3-1)*3
        edges = 0
    # Event on three prescribed losers, then the same event on a fourth.
    # The latter ballot is prescribed, its answer otherwise arbitrary.
    choices = 2*(side-1)*(tag if tagged else u-2)
    def mass(r):
        count = choices*perm(u-3, r-3)
        return Q(count, perm(j, r))*Q(perm(w, r), perm(h, r))
    before, after = mass(3), mass(4)
    assert after / before == Q((w-3)*(u-3), (h-3)*(j-3))
    return before, after, Q(edges, (tag if tagged else u-2))


def rare_controls():
    # Reduced side and arm constants for exact odds, without large graph generation.
    cases = 0
    for c in (123, 259):
        for small in (11, 23):
            for power in range(7, 23):
                side = 2**power*small
                n = 2*c*side**2
                for tagged in (False, True):
                    p, q, edges = tied(n, small, c, tagged, True)
                    u, v, no_edges = tied(n, side//4, c, tagged, False)
                    assert not no_edges
                    odds = isqrt(n)
                    small_weight = odds*u/(odds*u+p)
                    big_weight = 1-small_weight
                    assert p*small_weight == odds*u*big_weight
                    a = p*small_weight/(p*small_weight+u*big_weight)
                    b = q*small_weight/(q*small_weight+v*big_weight)
                    assert (a-b)*edges > 0
                    if (power, c, small) == (16, 259, 23):
                        assert Q(88, 100) < (a-b)*edges < Q(89, 100)
                    if power == 22:
                        assert (a-b)*edges > Q(997, 1000)
                    cases += 1
    return cases


if __name__ == "__main__":
    print("literal edges and averages", *edge_checks())
    print("mixing and conditional odds", amplification(), rare_controls())
