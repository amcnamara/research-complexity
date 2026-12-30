"""Exact adversarial tests for the diagonal, phase orders and (23)."""
from fractions import Fraction as F
from itertools import permutations, product


def height(bits):
    # Gate order for descending i: p=max(0,r), e=max(0,p-1).
    # Bit is p-e. Step = 1, ramp half-width = 1/8.
    bound = [[0] * (2*bits) for _ in range(2*bits)]
    for j in range(bits):
        for h in range(j):
            # The earlier clipped bits subtract their entire value from
            # the next input, divided by twice the ramp half-width.
            bound[2*j][2*h] = bound[2*j][2*h+1] = 4*(1 << (bits-1-h))
        bound[2*j+1][2*j] = 1
    c = [0] * (2*bits)
    for i in reversed(range(2*bits)):
        c[i] = 1 + sum(bound[j][i]*(2*c[j]-1) for j in range(i+1, 2*bits))
    return c


def trace(bits, raw):
    # Input in sixteenths, output and gates in quarters.
    prefix = 0
    values = []
    tests = {}
    for i in reversed(range(bits)):
        cand = prefix + 4*(1 << i)
        r = raw - 4*cand + 2
        p = max(0, r)
        e = max(0, p-4)
        values.extend((p, e))
        tests[i] = cand, r, p
        prefix += (p-e)*(1 << i)
    return prefix, values, tests


def ramp_checks():
    trials = clipped = 0
    for bits in range(3, 10):
        c = height(bits)

        def cost(values):
            return F(sum(a*b for a, b in zip(c, values, strict=True)), 4)

        for q in range(4, 1 << bits, 4):
            k = (q & -q).bit_length()-1
            for a, b in product((2, 4, 6, 8), repeat=2):
                # Feasible on the same diagonal at phase 1/2+a/16 and 1/2-b/16.
                left = 16*q-a
                right = 16*q+b
                v1, g1, t1 = trace(bits, left)
                v0, g0, t0 = trace(bits, right)
                _, middle, _ = trace(bits, (left+right)//2)
                assert (v1, v0) == (4*(q-1), 4*q)
                charge = 0
                for i in range(1, k):
                    c1, r1, p1 = t1[i]
                    c0, r0, p0 = t0[i]
                    assert (c1, c0) == (4*(q-(1 << i)), 4*(q+(1 << i)))
                    slack = F(min(p1+p0, p1+p0-r1-r0), 8)
                    assert slack >= 2*((1 << i)-1)
                    charge += slack
                    clipped += 1
                assert charge >= 2*((1 << k)-k-1) > 0
                assert (cost(g1)+cost(g0))/2-cost(middle) >= charge
                trials += 1
    print('carry pairs, charged first clipping gates', trials, clipped)


def tied_wing():
    # Side six in the active problem, side twelve in the larger problem.
    # There are three free selectors, five ordinary left totals per selector.
    # Units are 1/16 of a grid step.
    unit = 16*4096*36
    low, high = unit-unit//128, unit+unit//128
    X = {(a, j): (high if (a+2*j) % 3 else low)
         for a, j in product(range(6), repeat=2)}
    y, z = 4, 5
    checks = patterns = 0
    for t in range(17):
        free = []
        for i in range(3):
            A = {a for a in range(5) if (a+i) % 3 != 0}
            b, c = [0]*6, [0]*6
            for (a, j), w in X.items():
                guard = y if a in A else z
                if j == guard:
                    paid = (3*unit//8+t) if a < 5 else w//2
                else:
                    paid = 0 if a in A else w
                assert 0 <= paid <= w
                b[a] += paid
                c[j] += w-paid
            for omit in range(4):
                J = (set(range(4)) - {omit}) | {y}
                loss = (sum(b[a] for a in A) + sum(c[j] for j in J)
                        - sum(X[a, j] for a in A for j in J))
                assert loss == 0
                checks += 1
            free.extend(b[:5])
        assert all((v-t) % (16*32) == 0 for v in free)
        seen = set()
        for theta in range(17):
            if not all(2 <= (v-theta) % 16 <= 14 for v in free):
                continue
            answers = [(v-theta)//16 - (v-t)//16 for v in free]
            assert len(set(answers)) == 1
            seen.add(answers[0])
            patterns += 1
        assert seen == ({-1} if t < 2 else {0} if t > 14 else {-1, 0})
    print('zero tied cuts, diagonal phase readings', checks, patterns)


def ordered_phases():
    instances = 0
    for d in range(1, 7):
        for order in permutations(range(d)):
            # Decreasing, strictly interior target, summing prefix masses.
            u = {i: F((d-j)**2, (d+1)**2) for j, i in enumerate(order)}
            seq = [F(1)] + [u[i] for i in order] + [F(0)]
            masses = [x-y for x, y in zip(seq, seq[1:])]
            assert min(masses) > 0 and sum(masses) == 1
            mean = [F(0)] * d
            fractions = {i: F(d-j, d+1) for j, i in enumerate(order)}
            for j, mass in enumerate(masses):
                phase = F(2*(d-j)+1, 2*(d+1))
                chosen = {i for i, t in fractions.items() if t > phase}
                assert chosen == set(order[:j])
                for i in chosen:
                    mean[i] += mass
            assert all(mean[i] == u[i] for i in range(d))
            instances += 1
    print('ordered targets', instances)


if __name__ == '__main__':
    ramp_checks()
    tied_wing()
    ordered_phases()
