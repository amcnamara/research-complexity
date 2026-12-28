"""Exact checks of the conditional selection step and the numerical slack."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def selection(weights, labels):
    """Per observer and label select precisely the positive contributions."""
    rows = range(len(weights))
    cols = range(len(weights[0]))
    mu = [sum(row) for row in weights]
    nu = [sum(col) for col in zip(*weights, strict=True)]
    assert min(mu) > 0 and min(nu) > 0
    answer = 0
    for label in set(labels):
        x = [int(a == label) for a in labels]
        y = [F(sum(weights[i][j]*x[i] for i in rows), nu[j]) for j in cols]
        z = [sum(weights[i][j]*y[j] for j in cols)/mu[i] for i in rows]
        w = [sum(weights[i][j]*z[i] for i in rows)/nu[j] for j in cols]
        answer += sum(nu[j]*max(F(), y[j]-F(4, 3)*w[j]) for j in cols)
        # Verify the square slack of the projection estimate exactly.
        residual = sum(weights[i][j]*(x[i]-4*z[i]-y[j]+4*w[j])**2
                       for i in rows for j in cols)
        assert (sum(a*b*b for a, b in zip(mu, x, strict=True))
                - sum(nu[j]*(3*y[j]-4*w[j])**2 for j in cols) == residual)
    return answer / sum(mu)


def gates():
    tested = 0
    for flat in product(range(3), repeat=6):
        law = [flat[i:i+2] for i in (0, 2, 4)]
        if not all(map(any, law)) or not all(map(any, zip(*law, strict=True))):
            continue
        for labels in ((0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 1, 2)):
            assert selection(law, labels) <= F(1, 6)
            tested += 1
    # For four labels, half identity and half uniform attains the bound.
    law = [[1+4*(i == j) for j in range(4)] for i in range(4)]
    assert selection(law, range(4)) == F(1, 6)
    # Restricting the start but retaining the old return mean can break it.
    # One column. The shared flag isolates row zero of mass 1/10.
    stale = 1-F(4, 3)*F(1, 10)
    assert stale == F(13, 15) > F(1, 6)
    assert selection([[1]], [0]) == 0
    assert selection([[1], [9]], [0, 1]) == 0
    print("joint laws with partitions", tested, "sharp", F(1, 6), "stale", stale)


def slack():
    K, tau = 10**10, F(1, 10**14)
    beta = F(1, 10**60)
    removed = beta + 4*(F(1, 10**50)+2*beta)/tau
    assert 2*K*removed < F(1, 10**24)
    assert F(4, 3)*(F(1, 10**24)+2*F(1, 10**10)) < F(3, 10**10)
    assert 1/(2*2**100*tau**2) < F(1, 8)
    assert F(1, 3)-4*K*tau > F(13, 40)
    assert F(13, 40)-F(1, 1000) > F(8, 25)
    assert 2*F(3, 10) < 2*F(13, 40)
    flag = 1-F(3, 40)/F(3, 10)**2
    inaccurate = (F(1, 10**5)+F(4, 10**94))/flag
    margin = F(8, 25)-F(2, 1000)
    minimum = (1+margin)/2-F(4, 3)*(1-margin)/2
    # Upper bound selection probability by solving the linear inequality.
    upper = (F(1, 6)+inaccurate*(minimum+F(4, 3)))/minimum
    assert flag == F(1, 6) and upper < F(5, 6)
    proceed = flag*(1-upper)
    assert proceed > F(1, 36)
    dist = F(1, 2*K+1)/F(5, 1000)**2
    total_loss = F(1, 10**9)+dist+2*F(1, 10**5)
    assert total_loss < F(1, 10**4)
    assert proceed/2-total_loss > F(1, 100)
    # Chebyshev after dyadic rounding to bias at least 1/200.
    assert F(1, 4*80001)/F(1, 200)**2 < F(1, 8)
    print("selection upper bound", float(upper), "advantage lower bound",
          float(proceed/2-total_loss))


def layout():
    # Number of fixed slots around the square boundaries, including n=1.
    sizes = set(range(1, 1001))
    sizes.update(k*k+e for k in (2**20, 10**40) for e in (-1, 0, 1))
    for n in sizes:
        t = isqrt(n-1)+1
        names = n.bit_length()
        assert n//t <= t and t*t >= n
        assert 2**(names-1) < n+1 <= 2**names
        assert (n//(t+1)) <= n//t
    # An empty exception list is a valid report of a unanimous sign.
    for n in range(1, 7):
        for labels in product((-1, 0, 1), repeat=n):
            alive = {i for i, a in enumerate(labels, 1) if a}
            if not alive:
                continue
            default = labels[min(alive)-1]
            exceptions = {i for i in alive if labels[i-1] != default}
            for mask in range(1, 2**n):
                covering = {i for i in alive if mask >> (i-1) & 1}
                values = {labels[i-1] for i in covering}
                if len(values) == 1:
                    assert (-default if exceptions & covering else default) in values
    print("slot checks", len(sizes), "plus unanimous and overlapping reports")


if __name__ == '__main__':
    gates()
    slack()
    layout()
