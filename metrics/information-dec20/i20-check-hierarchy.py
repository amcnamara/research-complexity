"""Rare collision and noisy header redraw. Exact probabilities, numerical entropy."""
from fractions import Fraction as F
from math import comb, log2, ceil


def hostile():
    b = 16
    eta = F(1, b**3)
    # Public table is active with probability 2^-16. Only then may H=1.
    # H=1 needs eight initial short types and a nonzero four-bit payload tag.
    event = F(1, 2**16 * comb(16, 8))
    print("rare common event", float(event))
    for g in (F(94, 100), F(98, 100)):
        a = g/b**2
        gamma = eta+(1-2*eta)*g
        alpha = eta+(1-2*eta)*a
        prob = F(15, 16) * gamma**8
        assert prob > F(1, 2) > F(15, 16)*alpha*gamma**7
        redraw = []
        naive = []
        loss = 0.
        for j in range(9):
            pi = comb(8, j)*g**j*(1-g)**(8-j)
            likelihood = F(15, 16)*(1-eta)**j*eta**(8-j)
            naive.append(pi*likelihood/prob)
            redraw.append(pi)
            loss -= float(pi)*log2(float(likelihood))
        assert sum(naive) == sum(redraw) == 1
        assert naive[0]*2**95 < redraw[0]
        assert loss <= -log2(float(prob))/float(eta)
        print("modal mass, redraw bits, ordinary posterior shift",
              float(prob), loss, float(naive[-1]-redraw[-1]))


def endpoints():
    checked = 0
    for b in (3, 8, 31):
        for n in range(b, b+14):
            u = n//2
            v = n-u
            for i in range(u+1):
                for j in range(v+1):
                    a, g, T = F(i, u), F(j, v), F(2*(i+j), n)
                    H = ceil(b*T)
                    G = min(F(1), max(F(1, 2), F(H+1, b)))
                    assert abs(T-a-g) <= F(1, b) and 0 <= H <= 2*b
                    if g > F(1, 2)+b*a:
                        assert g <= G <= g + F(4, b)
                        assert g/(2*G) <= F(1, 2)+b*a
                    checked += 1
    print("endpoint tests", checked)


if __name__ == "__main__":
    hostile()
    endpoints()
