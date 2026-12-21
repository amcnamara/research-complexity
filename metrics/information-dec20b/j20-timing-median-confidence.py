"""Small adaptive experiments for the private median confidence proof."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, prod
from random import Random


def digit_geometry():
    count = 0
    for d in range(1, 7):
        for x in product(range(4), repeat=d):
            base, gain = 0, 0
            for i, digit in enumerate(x):
                size = 4**(d-1-i)
                tail = sum(x[k]*4**(d-1-k) for k in range(i+1, d))
                cdf = [(int(a < digit) if a != digit else Q(tail+1, size)) for a in range(4)]
                base += sum(cdf)/4
                gain += cdf[(digit-1) % 4]-cdf[(digit+1) % 4]
            assert gain == sum(a in (1, 2) for a in x)
            assert base == sum(Q(x[i], 4)*sum(Q(1, 4**j) for j in range(i+1))
                               + Q(1, 4**(d-i)) for i in range(d))
            count += 1
    return count


def paths(x):
    # Two digits, two random atoms per candidate, four adaptive users.
    # Within a path, each user asks a comparison at a cut determined by prior bits.
    n = 4
    atoms = list(product(range(2), range(4)))
    pairs = list(product(atoms, repeat=2))
    paths = list(product(range(2), repeat=n))

    def cut(bits):
        return (7 + sum((2*b-1)*2**(2-i) for i, b in enumerate(bits))) % 16

    def reply(atom, bits, bit):
        j, a = atom
        values = [4*a+z for z in range(4)] if j == 0 else [4*x[0]+a]
        return Q(2, 5) + Q(sum((v <= cut(bits)) == bit for v in values), 5*len(values))

    def atom_prob(sign, w, atom):
        j, a = atom
        adj = int((x[j]-a) % 4 == 1)-int((a-x[j]) % 4 == 1)
        return (0.25+0.2*sign*w[j]*adj)/2

    rows = []
    for bits in paths:
        # Deliberately select after looking even at the last observation.
        w = [Q(1+bits[0]+bits[-1], 3), Q(2-bits[1]+bits[-1], 3)]
        channel = [{a: reply(a, bits[:i], b) for a in atoms} for i, b in enumerate(bits)]
        null = [sum(q.values())/8 for q in channel]
        p0 = prod(null)
        stats = {}
        for pair in pairs:
            qs = [(q[pair[0]]+q[pair[1]])/2 for q in channel]
            zs = [v/u-1 for v, u in zip(qs, null)]
            variance = sum((v-u)**2/(u*(1-u)) for v, u in zip(qs, null))
            stats[pair] = (prod(qs), sum(zs), sum(z*z for z in zs), variance)
        rows.append((p0, w, stats))
    assert sum(p0 for p0, _, _ in rows) == 1
    for pair in pairs:
        assert sum(stats[pair][0] for _, _, stats in rows) == 1
        assert sum(float(p0)*exp(stats[pair][2]-2*stats[pair][3])
                   for p0, _, stats in rows) <= 1+1e-12
    shifts = []
    totals = []
    for sign in [-1, 1]:
        def prior(pair, w):
            return prod(float(atom_prob(sign, w, a)) for a in pair)
        r = {p: prior(p, [1, 1]) for p in pairs}
        kl = tilt = variance = score = second = naive = mix = 0.
        for p0, w, stats in rows:
            q = {p: prior(p, w) for p in pairs}
            alt = sum(r[p]*float(stats[p][0]) for p in pairs)
            kl += float(p0)*log(float(p0)/alt)
            mix += alt
            row_score = 0.
            for p in pairs:
                val, linear, square, predictable = stats[p]
                u = float(p0)*q[p]
                tilt += u*log(q[p]/r[p])
                variance += u*float(predictable)
                score += u*float(linear)
                row_score += q[p]*float(linear)
                second += u*float(square)
                naive += q[p]*float(val)
            if sign == -1:
                shifts.append(row_score)
            else:
                assert abs(shifts.pop(0)+row_score) < 1e-12
        assert abs(mix-1) < 1e-12
        assert second <= tilt + 2*variance + 1e-12
        assert kl <= tilt-score+2*second+1e-12
        totals.append((kl, tilt, variance, naive))
    assert sum(row[0]-3*row[1]-4*row[2] for row in totals) < 1e-12
    return max(abs(row[-1]-1) for row in totals)


def clipping():
    # Scalar objective. A minimizer of a convex piecewise linear function
    # on the box attains a vertex, or zero sum along an edge.
    rng = Random(204)
    for _ in range(200):
        v = [rng.randrange(-10, 11) for _ in range(5)]
        lam = Q(rng.randrange(1, 10), 2)
        feasible = [-1, 1]+[lam/z for z in v if abs(z) >= lam]
        dual = max(sum(min(z*u, lam) for z in v) for u in feasible)
        costs = []
        for w in product([0, 1], repeat=len(v)):
            s = sum(z*a for z, a in zip(v, w))
            penalty = lam*(len(v)-sum(w))
            costs.append(abs(s)+penalty)
            for z, a in zip(v, w):
                if z and not a and 0 <= Q(-s, z) <= 1:
                    costs.append(penalty+lam*Q(s, z))
        assert min(costs) == dual


if __name__ == "__main__":
    print("base-four paths", digit_geometry())
    gaps = [paths(x) for x in product(range(4), repeat=2)]
    assert max(gaps) > 0.01
    print("adaptive cuts", len(gaps), "largest normalization error", max(gaps))
    clipping()
    print("scalar minimax checks", 200)
