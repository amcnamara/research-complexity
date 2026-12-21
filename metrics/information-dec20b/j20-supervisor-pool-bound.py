"""Exact permutation and adaptive controls plus floating-point dephasing checks."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import exp, expm1, log, sin, sqrt

def controls():
    rates = (1, 2, 2, 4, 6)
    avg = F(sum(rates), 5)
    var = sum((x-avg)**2 for x in rates)/5
    orders = list(permutations(rates))
    cells = 0
    for k in range(1, 6):
        for indices in combinations(range(5), k):
            costs = [(sum(w[i] for i in indices)-k*avg)**2 for w in orders]
            assert sum(costs)/len(orders) == k*(5-k)*var/4
            cells += len(costs)
    # At round two query a singleton after a hit, the remaining four otherwise.
    # First observation is Bernoulli with parameter w[0]/8. Conditioning with
    # the real history changes the law of the hidden permutation.
    def cost(w, hit):
        s = w[0] if hit else sum(w[1:])
        k = 1 if hit else 4
        return (s-k*avg)**2/k
    def total(ref):
        return sum(p*cost(w, True)+(1-p)*cost(w, False)
                   for w in orders for p in [(avg if ref else F(w[0]))/8])/len(orders)
    assert total(True) == var*(avg/8+(1-avg/8)/4)
    assert total(False) > total(True)
    print(cells, "cell checks, adaptive reference vs true", total(True), total(False))

def physical():
    def prob(n,x,g):
        r = x/n
        return sin(sqrt(r*(g-r))/2)**2
    def hit(n,x,g,t):
        r = x/n
        return (-expm1(-t*r) + r/(g-2*r)*(exp(-t*(g-r))-exp(-t*r)))/2
    counts = 0
    for k in range(10, 24):
        n = 2**k
        blocks = n//16
        marks = [(4,4), (16,1)]
        weights = [[(prob(n,x,g),blocks*m) for (x,m),g in zip(marks,gs)]
                   for gs in [(2,1),(1,2)]]
        fills = [(1-sum(p*m for p,m in side))/(n-5*blocks) for side in weights]
        assert all(0.1 < n*f < 2 for f in fills)
        assert abs(fills[0]-fills[1])*n*n < 30
        assert abs(sum(p*m for p,m in weights[0])-.75)<.02
        assert min(abs(log(p/q)) for p,_ in weights[0] for q,_ in weights[1]) > .6
        for j in range(k+1):
            t = 2**j
            diff = blocks*(4*(hit(n,4,2,t)-hit(n,4,1,t))-
                           (hit(n,16,2,t)-hit(n,16,1,t)))
            assert abs(diff) < 100*t/n
            counts += 1
    print(counts, "node-time checks")
if __name__ == "__main__":
    controls()
    physical()
