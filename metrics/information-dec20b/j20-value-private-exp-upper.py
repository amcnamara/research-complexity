"""Check individual map reports and product variance without floats."""
from fractions import Fraction as F
from itertools import product
from math import prod, sqrt


def check(p):
    m = 2
    hashes = [(0, 0, 1, 1), (0, 1, 0, 1), (0, 1, 1, 0)]
    d = len(hashes)
    q = [sum(w for w, x in zip(p, h) if x == b)
         for h in hashes for b in range(m)]
    assert sum(q) == d
    distortion = sum(x*sqrt(x) for x in q)/d - sum(x*sqrt(x) for x in p)
    assert -1e-12 <= distortion <= sqrt(1/3)+1e-12
    outcomes = []
    for j in range(d):
        for s in product([-1,1], repeat=m):
            prob = (1 + sum(p[i]*s[hashes[j][i]] for i in range(len(p)))/8)/(4*d)
            y = [8*d*s[b] if h == j else 0 for h in range(d) for b in range(m)]
            outcomes.append((prob, y))
    assert sum(u for u,_ in outcomes) == 1
    for i in range(d*m):
        assert sum(u*y[i] for u, y in outcomes) == q[i]
        for j in range(d*m):
            assert sum(u*y[i]*y[j] for u,y in outcomes) == (i==j)*64*d
    tested = 0
    for r in [1,2,3]:
        mean = raw = F()
        for row in product(outcomes, repeat=r):
            prob = prod(u for u,_ in row)
            score = F(sum(prod(y[i] for _,y in row) for i in range(d*m)),d)
            mean += prob*score
            raw += prob*score*score
            tested += 1
        assert mean == sum(x**r for x in q)/d
        assert raw == F(m,d)*(64*d)**r
        assert raw-mean**2 <= sum((x*x+64*d)**r-x**(2*r) for x in q)/d**2
    return tested


if __name__ == "__main__":
    print("records", sum(check([F(x, sum(weights)) for x in weights]) for weights in
                         [(1,0,0,0), (1,1,1,1), (3,4,5,7), (0,1,1,3)]))


def grid_control():
    # L=3. Each atom has its own block with exactly uniform projections
    # onto two coordinates. Arbitrary occupation up to two per map.
    profiles = [[F(0), F(1,2), F(1,2)], [F(1,6), F(2,3), F(1,6)]]
    assert [sum(x**2 for x in q) for q in profiles] == [F(1,2)]*2
    assert abs(sum(x*sqrt(x) for x in profiles[0]) -
               sum(x*sqrt(x) for x in profiles[1])) > 0.02

    def law(p, indices):
        answer = [F() for _ in range(2**len(indices))]
        for columns in product(product(range(3), repeat=2), repeat=3):
            q = [sum(w*(c[j] == 0) for w,c in zip(p, columns)) for j in indices]
            for pos, bits in enumerate(product([0,1], repeat=len(indices))):
                answer[pos] += prod(z if b else 1-z for z,b in zip(q, bits))/729
        return answer

    matched = mismatched = 0
    for indices in product(range(2), repeat=4):
        a, b = [law(p, indices) for p in profiles]
        assert sum(a) == sum(b) == 1
        if sum(indices) == 2:
            assert a == b
            matched += 1
        else:
            assert a != b
            mismatched += 1
    print("ideal assignments and overloads", matched, mismatched)


if __name__ == "__main__":
    grid_control()
