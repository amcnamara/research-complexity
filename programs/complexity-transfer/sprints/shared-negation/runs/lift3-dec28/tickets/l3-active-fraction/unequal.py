"""All feasible three-position bit patterns against unequal position charges."""

from fractions import Fraction as F
from itertools import product


def menu(n, terminal):
    for wire in product(((0, 0), (1, 0), (1, 1)), repeat=2*n-terminal):
        # Upper comparisons on the individual links only.
        A, B = zip(*wire)
        if any(A[i] > A[i+1] for i in range(0, len(A)-1, 2)):
            continue
        if tuple(sorted(B)) != B:
            continue
        D = [a-b for a, b in wire]
        net = [D[2*i]-2*(D[2*i+1] if 2*i+1 < len(D) else 0) for i in range(n)]
        assert net.count(1) <= 1
        if 1 in net:
            pos = net.index(1)
            assert all(B[2*i] for i in range(pos+1, n))
        yield net, B[::2]


def check():
    n, G = 3, 2
    yes = no = checks = 0
    for terminal in (0, 1):
        families = list(menu(n, terminal))
        for P, power in product((5, 11, 27), (1, 2)):
            z, delta, u, beta = F(), [], [], []
            for i in range(n):
                t = G*z
                assert t <= G
                delta.append((1+t**power)/P)
                u.append(power*t**(power-1))
                beta.append(1+t**power-u[i]*t)
                z += delta[i]
            for price in product((1, 2, 5), repeat=n):
                w = list(price)
                for i in reversed(range(n)):
                    w[i] += sum((G*u[j]*w[j]/P for j in range(i+1, n)), F())
                bill = sum(a*b for a, b in zip(price, delta))
                assert P*bill == sum(a*b for a, b in zip(w, beta))
                for net, veto in families:
                    c = price[net.index(1)] if 1 in net else 1
                    payout = sum(w[i]*(P*net[i]-G*u[i]*veto[i]) for i in range(n))
                    assert payout <= P*c
                    if bill > 1:
                        assert payout < P*c*bill
                    checks += 1
                if bill > 1:
                    no += 1
                else:
                    yes += 1
                    before = [a*b for a, b in zip(price, delta)]
                    after = [p/c for p, c in zip(before, price)]
                    assert sum(before) <= 1
                    for i in range(n):
                        assert P*after[i] == 1+(G*sum(after[:i]))**power
    print("feasible prices, infeasible prices, menu checks", yes, no, checks)


if __name__ == "__main__":
    check()
