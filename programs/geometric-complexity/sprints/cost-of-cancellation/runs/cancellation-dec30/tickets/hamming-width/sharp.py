"""Check (21) and (22) on small explicit output lists, using exact arithmetic.

These examples use distinct nonzero binary tags plus a parity bit to
separate changes on at most three inputs. The random sample existence
argument and the asymptotic encoder in rank.md are separate hand proofs.
"""

from collections import Counter
from fractions import Fraction as F
from math import ceil, lcm
from random import Random

from rank import cut_ranks, rank


def bit(a, s):
    return (a & s).bit_count() % 2


def check(m):
    n, L = m*m, m
    cube = range(1 << n)
    full = len(cube)-1
    raw = [1 << j for j in range(n)]
    sample = [sum(x for j, x in enumerate(raw) if (j+1) & (1 << i))
              for i in range(n.bit_length())] + [full]
    repeat = ceil(F(8*n, len(sample)))
    for a in cube[1:]:
        if a.bit_count()*L <= n:
            assert 8*sum(bit(a, s) for s in sample) >= len(sample)
    bank = Counter(raw*L + sample*repeat)
    code = [[bit(x, s) for s in bank] for x in cube]
    assert min(sum(c*w for c, w in zip(row, bank.values())) for row in code[1:]) >= n

    # One circuit per collection of outputs. Common prefixes within
    # a circuit share gates and their demands must be added.
    theta, eps, delta = F(9, 10), F(1, 1024), F(1, 100000)
    gates = []
    cuts = Counter()
    balance = Counter({x: F(1) for x in raw})

    def supply(demand):
        cuts.update(demand)
        for s in sorted(cube[1:], key=int.bit_count, reverse=True):
            u = demand[s]
            if not u:
                continue
            if s in raw:
                balance[s] -= u
                continue
            a = s & -s
            b = s ^ a
            gates.append((a, b, u))
            for x in (a, b):
                demand[x] += (1+eps)*u

    supply(Counter({full: theta}))
    supply(Counter({s: 2*c*delta for s, c in bank.items()}))
    assert min(balance.values()) > 0
    cuts.update(balance)
    scale = lcm(*(x.denominator for x in cuts.values()),
                *((eps*u).denominator for _, _, u in gates),
                *(u.denominator for _, _, u in gates))
    H = [0]*len(cube)
    for a, b, u in gates:
        states = [2*bit(x, a)+bit(x, b) for x in cube]
        assert set(states) == set(range(4))
        table = [scale*u*((1+eps)*z.bit_count()-z.bit_count() % 2) for z in range(4)]
        assert all(x.denominator == 1 for x in table)
        for s in range(4):
            g = [table[v ^ s] for v in range(4)]
            assert all((v == s) == (g[v] == 0) for v in range(4))
            assert len(set(g)) == 3 and min(g) == 0  # Every product is a noncut.
        for x in cube:
            H[x] += int(table[states[x]])

    # Both sums depend only on the XOR difference. Thus this checks every
    # ordered pair, allowing exact diagonalization by the sign characters.
    for x in cube:
        assert H[x]+sum(scale*u*bit(x, s) for s, u in cuts.items()) == scale*x.bit_count()
    projected = 0
    for s in cube:
        if s.bit_count() > 1:
            ev = sum((1-2*bit(x, s))*H[x] for x in cube)
            assert 2*ev == len(cube)*scale*cuts[s]
            projected += ev != 0
    assert projected == len({s for s in sample+[full] if s.bit_count() > 1})

    # Compare the actual list costs under both parity restrictions.
    rng = Random(100+m)
    tests = 0
    for it in range(32):
        A, B = [[rng.choice(cube) for _ in range(k)] for k in (7, 6)]
        A[-1], B[-1] = A[0], B[0]
        W = [[rng.randrange(-1, 2) if it % 2 else 1 for _ in B] for _ in A]
        for side in (None, 0, 1):
            rows = [i for i, a in enumerate(A) if side is None or bit(a, full) == side]
            cols = [j for j, b in enumerate(B) if side is None or bit(b, full) == side]
            if not rows or not cols:
                continue
            mat = [[W[i][j] for j in cols] for i in rows]
            rr = cut_ranks(mat, [A[i] for i in rows], [B[j] for j in cols], code)
            cost = sum(c*(rr[2*h]+rr[2*h+1]) for h, c in enumerate(bank.values()))
            blocks = [[W[i][j]*(bit(A[i], raw[y*m+x])-bit(B[j], raw[y*m+x]))
                       for j in cols for y in range(m)] for i in rows for x in range(m)]
            assert m*rank(blocks) <= cost
            tests += 1
    print(f"m={m} L={L}, {len(cube)**2} pairs, {4*len(gates)} noncuts, "
          f"projected rank {projected}, {tests} weighted rank tests")


if __name__ == "__main__":
    check(2)
    check(3)
