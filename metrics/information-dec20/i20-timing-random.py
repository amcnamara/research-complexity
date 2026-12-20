"""Finite controls for randomized requests. Uses only the standard library."""
from fractions import Fraction as F
from itertools import combinations, product
from math import log2, sqrt


def entropy(p):
    if p in (0, 1):
        return 0.0
    return -p * log2(p) - (1-p)*log2(1-p)


def reverse(rho, p, d):
    return entropy(rho*p+(1-rho)*d)-rho*entropy(p)-(1-rho)*entropy(d)


def stationary(rho, p):
    c = 1+rho+rho*p
    v = (c-sqrt(c*c-8*rho*p))/2
    d = v/(2-v)
    assert 0 < d < p
    assert abs(rho*p+(1-rho)*d-v) < 1e-10
    return v, d


def grid():
    count = 0
    for i, j in product(range(1, 10), repeat=2):
        rho, p = i/10, j/10
        v, d = stationary(rho, p)
        optimal = v + reverse(rho, p, d)
        det_a = min(1.0, rho/(1-2**(-p)))
        det = det_a*p+entropy(rho)-det_a*entropy(rho/det_a)
        assert optimal < det - 1e-8
        for k in range(101):
            a = rho+(1-rho)*k/100
            det_r = entropy(rho)-a*entropy(rho/a)
            d = p*k/100
            rand_r = reverse(rho, p, d)
            assert abs(rho*p+(1-rho)*d-p*a) < 1e-12
            assert abs(reverse(rho, 1, k/100)-det_r) < 1e-12
            assert optimal <= p*a+rand_r+1e-12
            if k < 100:
                assert rand_r < det_r
            count += 1
    return count


def mask_laws():
    """Check requested joint outputs at all words, regardless of outside mixture."""
    cases = 0
    n, l = 5, 3
    p = F(2, 3)
    for d in [F(0), F(1, 4), p]:
        for s in combinations(range(n), l):
            for x in product(range(2), repeat=n):
                output = {}
                for flags in product(range(2), repeat=n):
                    prob = F(1)
                    for i, flag in enumerate(flags):
                        a = p if i in s else d
                        prob *= a if flag else 1-a
                    z = tuple(x[i] if flags[i] else None for i in s)
                    output[z] = output.get(z, F(0))+prob
                assert len(output) == 2**l
                for z, prob in output.items():
                    k = z.count(None)
                    assert prob == p**(l-k)*(1-p)**k
                cases += 1
    return cases


def channels():
    """Asymmetric reveal components must pay for blank-content dependence."""
    count = 0
    for a, b in product(range(21), repeat=2):
        reveal = (a+b)/40
        blank = 1-reveal
        post = (1-a/20)/(2*blank) if blank else 0
        post = max(0, min(post, 1))
        information = 1-blank*entropy(post)
        assert information+1e-12 >= reveal
        assert (abs(information-reveal) < 1e-12) == (a == b)
        count += 1
    return count


def support_check():
    """Binary symmetric mixture test under an interior deterministic optimum."""
    # c(w)=1-h(w). Main atom posterior p, main BSC crossover e.
    count = 0
    for e in [.1, .2, .3, .4]:
        rate = 1-entropy(e)
        p = 1-2**(-rate)
        rho = .6*p
        a = rho/p
        for q, w in product([.005, .2, .5, .8], [.1, .25, .5]):
            slope = log2(e/(1-e))*(w-e)
            tangent = entropy(e)-entropy(w)-q/p*slope
            tangent += q*log2(q/p)+(1-q)*log2((1-q)/(1-p))
            z = 1e-7
            new = a-z*q/p
            updated = (rho*e-z*q*w)/(rho-z*q)
            assert abs(new*p*updated+z*q*w-rho*e) < 1e-12
            before = a*(rate-entropy(p))
            after = new*(1-entropy(updated)-entropy(p))+z*(1-entropy(w)-entropy(q))
            assert abs((after-before)/z-tangent) < .001
            count += 1
    return count


if __name__ == "__main__":
    print("Wire pairs, exact joint laws, reveal channels, tangents:",
          grid(), mask_laws(), channels(), support_check())
    v, d = stationary(.5, .5)
    r = reverse(.5, .5, d)
    print("Fair half request: d, forward, reverse, total", d, v, r, v+r)
