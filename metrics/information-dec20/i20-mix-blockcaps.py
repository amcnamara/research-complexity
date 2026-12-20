"""Exact finite controls for the cap and curvature arguments."""
from fractions import Fraction as F
from itertools import product


def f(x, y):
    return (1 if y else -2)*F(2)**(-x*y)


def local():
    for x in [-1, 1]:
        assert sum(f(x, y)*F(2)**(x*y) for y in [-1, 0, 1]) == 0
        for r in range(-64, 65):
            z = F(2)**(r*x)
            val = sum(f(x, y)*F(2)**(r*y) for y in [-1, 0, 1]) / (
                1+z+1/z)
            assert val == (z-2)**2 / (2*(1+z+z*z))
            assert val >= 0
            if x*r <= 0:
                assert val >= F(1, 6)
    print("258 exact conditional rows")


def weight(t):
    return max(F(0), min(F(1), 2-abs(t)/2))


def global_scores():
    # Four different skew log-base-two cross scores, all 6^4 words.
    n = 4
    words = list(product(product([-1, 1], [-1, 0, 1]), repeat=n))
    hits = 0
    for k in [-5, -1, 0, 3]:
        ratios = []
        mass = bad = small = 0
        for w in words:
            x, y = zip(*w)
            T = sum(map(f, x, y))
            score = sum((k+i)*x[i]-i*y[i] for i in range(n))
            score += sum(x[i]*x[j]+k*x[i]*y[j]-y[i]*x[j]+(i-j)*y[i]*y[j]
                         for i in range(n) for j in range(i+1, n))
            q = F(2)**score
            mass += q
            for i in range(n):
                h = -i + sum((j-i)*y[j]+k*x[j] for j in range(i))
                h += sum((i-j)*y[j]-x[j] for j in range(i+1, n))
                H = k+i + sum(x[j]-y[j] for j in range(i))
                H += sum(x[j]+k*y[j] for j in range(i+1, n))
                tau = T-f(x[i], y[i])
                wt = weight(tau)
                ratios.append((i, q*wt*f(x[i], y[i])))
                if x[i]*h <= 0:
                    bad += q*wt
                    hits += (wt > 0)
                if abs(H) <= 2:
                    small += q*wt
        # Conditional error lower bound and conditional sign uncertainty.
        assert bad <= 6*sum(value for _, value in ratios)
        assert small <= 17*bad
        assert sum(value for _, value in ratios) <= (4+2*n)*mass
    print(4*len(words), "skew score words,", hits, "positive weighted errors")


def completion():
    num = 0
    for n in range(1, 6):
        for w in product(product([-1, 1], [-1, 0, 1]), repeat=n):
            x, y = zip(*w)
            s, t = sum(x), sum(y)
            z = sum(a*b for a, b in w)
            for k in range(-n, n+1, 2):
                score = k*t-sum(x[i]*y[j] for i in range(n)
                                for j in range(n) if i != j)-2*n*(s-k)**2
                assert score == z+(k-s)*t-2*n*(s-k)**2
                assert score == z if k == s else score <= z-6*n
                num += 1
    print(num, "count sections in base two")
    for t, x, y in product([F(1), F(100), F(2**64)], [-1, 1], range(-2, 3)):
        score = t/2*(x+y/t-x*y*y/(2*t*t))**2
        assert score == t/2+x*y-x*y**3/(2*t**2)+y**4/(8*t**3)
    print("30 rank-one local checks")


if __name__ == "__main__":
    local()
    global_scores()
    completion()
