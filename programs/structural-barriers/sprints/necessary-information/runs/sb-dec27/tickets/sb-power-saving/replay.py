"""Finite, exact checks of the new estimates. Run from the repository root."""
from fractions import Fraction as F
from itertools import product


def subsets(n):
    return [frozenset(i for i in range(n) if (a >> i) & 1) for a in range(1 << n)]


def lists():
    events = subsets(3)
    families = subsets(len(events))
    cases = 0
    for weights in product(range(1, 4), repeat=3):
        def mass(s):
            return F(sum(weights[i] for i in s), sum(weights))

        for family, theta in product(families, (F(1, 6), F(1, 3))):
            removed = set()
            chosen = []
            for i in sorted(family):
                if mass(events[i] - removed) > theta:
                    chosen.append(i)
                    removed.update(events[i])
            assert len(chosen) * theta <= 1
            assert all(mass(events[i] - removed) <= theta for i in family)
            assert all(any(x in events[i] for i in chosen) for x in removed)
            cases += 1
    print("conditional list cases", cases)


def transpose(a):
    return list(zip(*a))


def matrix(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in transpose(b)] for row in a]


def apply(a, f):
    return [sum(p*y for p, y in zip(row, f)) for row in a]


def transition(law, keep):
    return [[F(x*g, sum(row)) for x, g in zip(row, flags)]
            for row, flags in zip(law, keep)]


def marginal(law):
    total = sum(map(sum, law))
    return [F(sum(row), total) for row in law]


def walks():
    """All common edge restrictions, both parities of the midpoint."""
    paths = events = tails = witnesses = nontrivial = 0
    for law in ([[7, 2], [1, 3], [5, 6]], [[2000, 1], [3, 1750], [1, 1300]]):
        n, d = len(law), len(law[0])
        p = marginal(law)
        q = marginal(transpose(law))
        fwd = transition(law, [[1]*d for _ in p])
        rev = transition(transpose(law), [[1]*n for _ in q])
        scores = [[F(1), F(-1), F(-1)], [F(1), F(-1), F(1)]]
        tol = F(1, 12)
        for keep in product((0, 1), repeat=n*d):
            flags = [keep[i*d:(i+1)*d] for i in range(n)]
            g = transition(law, flags)
            h = transition(transpose(law), transpose(flags))
            two = matrix(g, h)
            walk = half = [[int(i == j) for j in range(n)] for i in range(n)]
            prev = [1]*n
            for k in range(1, 5):
                walk = matrix(walk, two)
                survival = list(map(sum, walk))
                assert all(0 <= x <= y for x, y in zip(survival, prev))
                prev = survival
                # K runs back from the midpoint to the original side.
                half = matrix(h if k % 2 else g, half)
                mid = q if k % 2 else p
                for i, j in product(range(n), repeat=2):
                    joint = sum(t * row[i] * row[j] for t, row in zip(mid, half))
                    assert p[i]*walk[i][j] == joint
                paths += 1

                for a in subsets(n):
                    hit = [sum(row[j] for j in a) for row in walk]
                    # It suffices to test the closed threshold at every jump.
                    for eta in set(hit):
                        low = [i for i in a if survival[i] >= F(1, 2) and hit[i] <= eta]
                        assert sum(p[i] for i in low) <= 4*eta
                        events += 1

                theta = F(0)
                forecasts = []
                for f in scores:
                    y = f
                    for r in range(2*k):
                        z = apply(fwd if r % 2 else rev, y)
                        for mean, row in zip(z, g if r % 2 else h):
                            tail = sum(t for t, v in zip(row, y) if abs(v-mean) > tol)
                            theta = max(theta, tail)
                        y = z
                    forecasts.append(y)
                for i, row in enumerate(walk):
                    failures = []
                    for f, means in zip(scores, forecasts):
                        bad = {j for j in range(n) if abs(f[j]-means[i]) > 2*k*tol}
                        lost = sum(row[j] for j in bad)
                        assert lost <= 2*k*theta
                        nontrivial += int(0 < lost <= 2*k*theta < 1)
                        failures.append(bad)
                        tails += 1
                    for a in subsets(n):
                        if sum(row[j] for j in a) > 4*k*theta:
                            assert any(row[j] > 0 for j in a.difference(*failures))
                            witnesses += 1
    assert nontrivial > 0 and witnesses > 0
    print("midpoint laws, event thresholds, tails, nonzero tails below one, witnesses",
          paths, events, tails, nontrivial, witnesses)

    # A tiny global loss can destroy every return from a rare component.
    a = 2**90
    p = marginal([[1, 0], [0, a-1]])
    g = transition([[1, 0], [0, a-1]], [[0, 0], [0, 1]])
    walk = matrix(g, g)
    eta = p[0]/8
    assert p[0] < F(1, 10**24)
    assert walk[0][0] < eta and p[0] > 4*eta and sum(walk[0]) < F(1, 2)
    print("without common survival filter, mass / claimed bound", p[0]/(4*eta))

def grid():
    """Every mask at m=2. Check with distinct symbols per component.

    A component symbol can be assigned either bit independently.
    Equality of symbols implies correctness for every permitted labeling.
    """
    m = 2
    rows = 4*m
    n = m*rows
    blocks = [(i, (i+1) % rows) for i in range(rows)]
    words = [frozenset((m*u+i, m*v+j)) for (u,v), i, j in
             product(blocks, range(m), range(m))]
    assert len(words) == rows*m*m
    # Only singletons and the possible pairs are positive right sides.
    rights = [frozenset([i]) for i in range(n)] + words
    masses = [F(len(a)*sum(a <= w for w in words), m*len(words)) for a in rights]
    assert max(masses) == F(1, n)
    hits = mixed = 0
    for mask in range(1 << n):
        cells = [[m*u+i for i in range(m) if (mask >> (m*u+i)) & 1] for u in range(rows)]
        component = list(range(n))
        for u,v in blocks:
            for a,b in product(cells[u], cells[v]):
                if component[a] != component[b]:
                    component = [component[a] if t == component[b] else t for t in component]
        for u,v in blocks:
            if cells[u] and cells[v]:
                report = [component[cells[u][0]]]*m
                mixed += 1
            else:
                report = [None]*m
                for a in cells[u]+cells[v]:
                    report[a % m] = component[a]
            # Every active cell is a possible actual hit in this interval.
            for a in cells[u]+cells[v]:
                assert report[a % m] == component[a]
                hits += 1
    print("masks, two active rows, legal indexed predictions", 1 << n, mixed, hits)
    true = F(2, 3)+F(1, 3)*F(1, 30)
    false = F(2, 3)*F(7, 15)+F(1, 3)*F(1, 30)
    assert true-F(1, 180) > F(2, 3) and false+F(1, 180) < F(1, 3)
    assert F(1, 12) < F(7, 24)**2
    assert F(1, 2)+2*(F(4, 128)+F(1, 32)) == F(5, 8) < F(2, 3)


def constants():
    k, L = 10**10, 10**44
    tau, beta = F(1, 10**14), F(1, 10**60)
    mass = beta + 4*(F(1, 10**50)+2*beta)/tau
    assert 2*k*mass < F(1, 10**24)
    # pi^2<10 and log(2/beta)<142, with log2(2/theta)>=1.
    assert 2*k*(1+8*10*10**28*142) < L
    assert 4*k*tau < F(1, 1000)
    assert 4*k*F(1, 10**24)+4*(k+1)*8*k*F(1, 10**32) < F(1, 10**6)
    assert 32*10**32 < 2**112
    assert F(613, 3000)*(F(5, 6)-F(1, 10**4))-F(4, 3*10**4) > F(1, 6)
    assert F(1, 72)-F(1, 10**4) > F(1, 100)
    assert F(1, 2*k+1)*200**2 < F(2, 10**6)
    # Logarithmic budgets. Simulate short prefixes at full sketch cost.
    for ell in (1, 2, 3, 17, 1000):
        r = 0
        for i in range(40):
            assert r+ell <= (201*L)**i*ell
            r += L*(112+2*r+6*ell)
    print("mass, precision, sign, distance and cost checks passed")


if __name__ == "__main__":
    lists()
    walks()
    grid()
    constants()
