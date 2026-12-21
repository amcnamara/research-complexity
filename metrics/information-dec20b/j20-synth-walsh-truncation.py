"""Exact controls for the relative normalization and the rare cylinder."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def batches():
    count = 0
    # Enumerate the ordered records under a strongly nonuniform law.
    probs = [F(0), F(1, 50), F(49, 50)]
    d, c = len(probs), F(4, 5)
    for K, M in product([2, 3, 4], [1, 2]):
        offset = [F(2), F(1, 2), F(1)]
        t = [a + c*d*p for a, p in zip(offset, probs)]
        L = sum(x**K for x in t)
        ev = [F(0)]*d
        law = [F(0)]*d
        var = dev = F(0)
        for w in product(range(d), repeat=K*M):
            prob = prod(probs[i] for i in w)
            V = [prod(offset[i]+c*d*w[j:j+M].count(i)/M
                      for j in range(0, K*M, M)) for i in range(d)]
            z = sum(V)
            var += prob*(z-L)**2
            dev += prob*abs(z-L)
            for i in range(d):
                ev[i] += prob*V[i]
                law[i] += prob*V[i]/z
            count += 1
        assert ev == [x**K for x in t]
        assert sum(abs(law[i]-ev[i]/L) for i in range(d)) <= dev/L
        u = c*d/M
        assert var <= sum((x*x+u*x)**K-x**(2*K) for x in t)
        for j in range(K):
            assert sum(x**(K+j) for x in t)**K <= L**(K+j)
    return count


def cylinders():
    # Test the true replacement rate and Walsh correction on the zero prefix.
    # K=8, c=1, upper offset 2 illustrate the fixed-power generalization.
    count = 0
    for m in (400, 800, 1600):
        n = 2*m
        rate, k = F(100, n), n//100
        ranks = [comb(m, j)*3**j for j in range(k+1)]
        r = sum(ranks)
        assert r <= 16**k * F(19, 16)**m < F(3, 2)**m
        h = (1-3*rate/4)**m
        ratio = (rate/4)/(1-3*rate/4)
        # Sum of h_y^8 over all nonzero prefixes, relative to h^8.
        tail = (1+3*ratio**8)**m-1
        rho = (1-rate)**(3*n//4)
        for H in [2**(m//2), 2**m]:
            assert H*r < 4**m
            f = 1 + H*(1-F(r, 4**m))
            g = 1 + H*(h-sum(v*(1-rate)**j for j,v in enumerate(ranks))/4**m)
            assert f/4**m < F(1, 1000)
            assert g >= H*h
            assert f-g/rho < -100*H
            assert 2**7*(4**m*3**8/(H*h)**8+tail) < F(1, 1000)
            count += 1
    return count


if __name__ == "__main__":
    print(batches(), "batch records and", cylinders(), "cylinder controls passed")
