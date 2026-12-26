"""Exact checks of path absorption and gains across both budget ranges."""
from functools import cache
from fractions import Fraction as F
from itertools import permutations, product
from math import comb
from pathlib import Path
import importlib.util

from marked import evaluate, toggle
from ranges import ranks

parent = Path(__file__).resolve().parents[1] / 'sim-limit-advantage' / 'groups.py'
spec = importlib.util.spec_from_file_location("comparison", parent)
groups = importlib.util.module_from_spec(spec)
spec.loader.exec_module(groups)


def paths():
    # Average over masks with retention 1/2, including all prefix pivots.
    checked = discounted = full = signed_falls = 0
    for P in ranks():
        words = list(product((0, 1), repeat=4))
        T = {x: (P(x), evaluate(P(x), (-1,)*4, x)[0]) for x in words}
        weights = {}
        for x in words:
            b = [F(0)]*4
            for mask in words:
                rho = tuple(-1 if mask[i] else x[i] for i in range(4))
                leaf, Q = evaluate(P(x), rho, x)
                assert leaf == T[x][1]
                for i in range(4):
                    if mask[i] and (i in Q or P(x) != P(toggle(x, i))):
                        b[i] += F(1, 8)
            weights[x] = b
        for D in range(1, 5):
            for shift in range(5):
                # The cut location varies with the actual transcript.
                def answer(x, label):
                    lo = (T[x][0] + 2*T[x][1] + shift) % 5
                    return int(sum(x) >= lo + (1-label)*D)

                for x in words:
                    h = answer(x, 1)-answer(x, 0)
                    for order in permutations([i for i in range(4) if not x[i]], D):
                        y, bill, residual = x, F(0), F(0)
                        for i in order:
                            z = toggle(y, i)
                            b = weights[y][i]
                            assert weights[z][i] == b and 0 <= b <= 1
                            assert b == 1 or T[y] == T[z]
                            g = answer(z, 0)-answer(y, 0)
                            assert (1-b)*g >= 0
                            signed_falls += int(g < 0)
                            residual += (1-b)*g
                            bill += b
                            y = z
                        assert h <= residual + h*bill
                        full += int(h and bill >= 1)
                        discounted += int(h and 0 < bill < 1)
                        checked += 1
    assert discounted and full and signed_falls
    return checked, full, discounted, signed_falls


def ratios():
    cases = 0
    for L in (10**8, 10**10, 10**12):
        for p in (F(5, 32), F(3, 16), F(7, 32)):
            # Ratio pi_j/pi_{j+i} is largest at the top of the central window.
            h = int(L**(2/3))
            while (h+1)**3 <= L**2:
                h += 1
            while h**3 > L**2:
                h -= 1
            j = int(p*L)+h
            r = F(1)
            for i in range(1, 33):
                r *= F(j+i, L-j-i+1)*(1-p)/p
                assert r <= 2
                cases += 1
    return cases


def schedule(N, q):
    a0 = (N.bit_length()-1).bit_length()-1
    s = min(q-1, a0)
    k, u = 2**s, q-s
    return k, max(k-1, 1), u


@cache
def tails(N, k, K, W):
    z = [(1+F(W, N)-F(j, K+1))/2 for j in range(1, K+1)]
    return [F(1)]+[1-(1-p**k)**(2**k) for p in z]+[F(0)]


def gains():
    checked = 0
    regimes = set()
    for vertices in (8, 12, 16):
        N = comb(vertices, 2)
        a0 = (N.bit_length()-1).bit_length()-1
        for q, D in product(range(1, N.bit_length()), (1, 2, 3)):
            k, K, u = schedule(N, q)
            regimes.add((q > a0)-(q < a0))
            for W in range((N+2)//3, 2*N//3+1):
                t = tails(N, k, K, W)
                base, plus, minus = F(0), F(0), F(0)
                for i in range(k):
                    j = min(i+1, K)
                    mass = F(1) if k == 1 else t[i]-t[i+1]
                    p = t[j]
                    x = groups.pmf(u, p)
                    base += mass*groups.prob_x_synth(x, x)
                    plus += mass*groups.hit(u, p, p, tails(N, k, K, W+D)[j])
                    minus += mass*groups.hit(u, p, tails(N, k, K, W-D)[j], p)
                assert base == F(1, 2) and min(plus, minus) > 0
                checked += 2
    assert regimes == {-1, 0, 1}
    return checked


if __name__ == '__main__':
    print("paths, full hit charges, fractional hit charges, falls", *paths())
    print("slice ratios", ratios())
    print("central gains across the crossover", gains())
