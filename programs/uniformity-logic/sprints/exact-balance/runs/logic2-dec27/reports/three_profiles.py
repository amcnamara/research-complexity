"""Small integer controls for three-profiles.md and simultaneous.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from pathlib import Path
from runpy import run_path


def mul(a, b):
    # Polynomial basis over F_2 with modulus X^3+X+1.
    v = 0
    while b:
        if b & 1:
            v ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 11
    return v


def cubic():
    table = [[mul(i, j) for j in range(8)] for i in range(8)]
    rows = [tuple(a ^ table[x][b ^ table[x][c ^ table[x][d]]] for x in range(8))
            for a, b, c, d in product(range(8), repeat=4)]
    projections = 0
    for slots in combinations(range(8), 4):
        assert len({tuple(r[s] for s in slots) for r in rows}) == len(rows)
        projections += len(rows)
    laws = 0
    for plus in range(9):
        for minus in range(9-plus):
            sign = [1]*plus+[-1]*minus+[0]*(8-plus-minus)
            for d in range(4, 9):
                hist = Counter(sum(sign[i] for i in r[:d]) for r in rows)
                x, y = F(plus+minus, 8), F(plus-minus, 8)
                a, b = d*x, d*(d-1)*y**2
                v, w = [F(sum(k**e*f for k, f in hist.items()), len(rows))
                        for e in (2, 4)]
                assert v == a+b
                assert w == a+4*b+3*d*(d-1)*x*x+6*(d-2)*x*b+(d-2)*(d-3)*b*y*y
                if a >= F(1, 2):
                    assert w <= 11*v*v and 11*(len(rows)-hist[0]) >= len(rows)
                    laws += 1
    print("cubic projection tuples and signed fourth moments", projections, laws)


def joint():
    # Exact probabilities on all subsets. Each bit of the mask selects
    # one profile. In particular a full even-parity row need not be iid.
    full = 15
    populations = [list(range(16)), [x for x in range(16) if x.bit_count()%2 == 0],
                   [x for x in range(16) if x.bit_count() == 2],
                   list(range(16))+[0]*8+[15]*8, [1, 2, 4, 8, 15, 15, 0, 0]]
    total = 0
    for pop in populations:
        for k in (3, 5, 8):
            both = [F(sum((x & s) == s for x in pop), len(pop))**k for s in range(16)]
            v = max(both[1 << j] for j in range(4))
            m = 1
            while 2*(1-v)**(m+1) >= 1:
                m += 1
            assert m*v <= 1 and F(1, 2) <= (1-v)**m < F(1, 2)+v
            # All requested tribes miss on one group, then all m.
            miss = [sum((-1)**t.bit_count()*both[t] for t in range(16)
                        if t & s == t)**m for s in range(16)]
            mass = [sum((-1)**(t^s).bit_count()*miss[t] for t in range(16)
                        if t & s == s) for s in range(16)]
            assert min(mass) >= 0 and sum(mass) == 1
            tv = sum(abs(x-F(1, 16)) for x in mass)/2
            assert tv <= 81*max(abs(miss[s]-F(1, 2**s.bit_count())) for s in range(16))
            loss = sum(min(s.bit_count(), 4-s.bit_count())*mass[s]/4 for s in range(16))
            assert abs(loss-F(5, 16)) <= tv
            total += sum(p > 0 for p in mass)
    print("joint gate populations, widths and positive output atoms", len(populations), 3, total)


def minority(h, p):
    return sum(F(min(i, h-i)*comb(h, i), h)*p**i*(1-p)**(h-i)
               for i in range(h+1))


def lower():
    pinned = Path(__file__).resolve().parent.parent / "tickets/l2-synth-tolerance/limit.py"
    monotone = run_path(str(pinned))["monotone"]
    cases = funcs = 0
    for h in range(3, 18, 2):
        j = h//2
        r = minority(h, F(1, 2))
        assert r == minority(h-1, F(1, 2))
        c = F((h-1)*comb(h-2, j-1), 4)*F(3, 16)**(j-1)
        for a in range(65):
            p = F(a, 64)
            assert minority(h, p) <= r-c*(p-F(1, 2))**2
            cases += 1
    for l in range(1, 5):
        masks = []
        for flags in product((0, 1, 2), repeat=l):
            # 0 fixed zero, 1 fixed one, 2 fresh fair in each profile.
            options = [x for x in range(1 << l)
                       if all(a == 2 or ((x >> j) & 1) == a for j, a in enumerate(flags))]
            masks.append((sum(1 << x for x in options), len(options), 6**flags.count(2)))
        for f in monotone(l):
            gap = extra = F()
            for m, d, w in masks:
                p = F((m & f).bit_count(), d)
                z = p*(1-p)
                gap += w*(F(1, 4)-z)
                extra += w*(F(5, 16)-z-z*z)
            assert extra >= gap >= F(8**l, 16*l)
            funcs += 1
    for h in (3, 5, 7):
        pop = [x for x in range(1 << h) for _ in range(3)]
        pop += [0]*(1 << (h-1)) + [(1 << h)-1]*(1 << (h-1))
        for a, b in combinations(range(h), 2):
            assert 2*sum(x >> a & 1 for x in pop) == len(pop)
            assert 8*sum(((x >> a) ^ (x >> b)) & 1 for x in pop) == 3*len(pop)
    print("minority bounds, monotone rows, exact paired populations", cases, funcs, 3)


def budgets():
    total = 0
    for h in range(4, 36, 2):
        c = 4+(h-1).bit_length()
        g = 1 << (comb(h, 2)-1).bit_length()
        den = max(128, 60+5*g)
        assert 5*max(45, 21+2*g) < 2*den
        for b in (1, 7, 24, 127, 512, 4096, 100000):
            for B in (b+2+(g.bit_length()-1), 3*b):
                j = 2*((B+1)//2)
                cost = levels = 0
                while j > 4*(c+8):
                    cost += j
                    j = 2*((j//2+c+8)//2)
                    levels += 1
                assert cost <= 2*(B+1)+2*(c+8)*levels
                assert levels <= 2+B.bit_length()
                total += 1
    print("schedule and width bounds", total)


def cover():
    # Exhaust all choices of four binary profiles, each on four triples.
    # For each pair put a witnessing triple in a separate slot.
    count = 0
    for family in combinations(range(16), 4):
        indices = [((x ^ y) & -(x ^ y)).bit_length()-1 for x, y in combinations(family, 2)]
        indices += [0, 0]
        out = [sum(((x >> i) & 1) << j for j, i in enumerate(indices)) for x in family]
        assert min((x ^ y).bit_count() for x, y in combinations(out, 2)) >= 1
        count += 1
    # Exact cost of one-sided selection at a finite tolerance.
    tests = 0
    for a, b, c, d in product(range(9), repeat=4):
        pos = max(0, a-c)+max(0, b-d)
        neg = max(0, c-a)+max(0, d-b)
        if pos <= 2 and abs(a+b-c-d) <= 2:
            assert neg + pos <= 6
            tests += 1
    print("four-profile witnesses and admissible one-sided readings", count, tests)


if __name__ == "__main__":
    cubic()
    joint()
    lower()
    budgets()
    cover()
