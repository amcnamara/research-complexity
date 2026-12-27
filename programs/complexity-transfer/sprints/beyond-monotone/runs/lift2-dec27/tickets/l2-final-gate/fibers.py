"""Small checks of the transcript, score quantiles and integer updates."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import prod

K, R, d = 3, 4, 2
M = 1 << K
L = 6*M*d
J = range(2*R+R-1, R+L+1)
X, Y = (1, 3, 5), (2, 4, 6)  # x_0 on weights 1,2
laws = ({1: 14, 3: 1, 5: 1}, {2: 8, 4: 1, 6: 7})
assert all(sum(law.values()) == 16 for law in laws)


def step_input(j, score, stage, data, prev, hidden):
    # At most one gate may distinguish labels beyond score and earlier
    # outputs. The other two need only score and the observed prefix.
    key = score + sum((1-b)*(40 >> i) for i, b in enumerate(prev))
    if j == hidden:
        # Distinguish even equal-weight true inputs and ignore the other blocks.
        key += 14*bool(data[1] & 2) + 3*bool(stage >= 2)
    return int(key >= (54, 70, 77)[j])


@lru_cache(maxsize=None)
def transcript(stage, data, score, hidden):
    pad = score - sum(x.bit_count() for x in data) - stage
    assert 0 <= pad <= L
    p = []
    for j in range(K):
        p.append(step_input(j, score, stage, data, p, hidden))
    return sum(b << (K-1-i) for i, b in enumerate(p))


def fixed(stage, data, score, hidden, a):
    # The answer here is the AND of all unbypassed first bits.
    answer = int(all(x & 1 for x in data[stage:]))
    z = [(a >> j) & 1 for j in reversed(range(K))]
    value = answer
    for j in reversed(range(K)):
        bit = step_input(j, score, stage, data, z[:j], hidden)
        value = min(bit, value) if z[j] else max(bit, value)
    actual = transcript(stage, data, score, hidden)
    assert value == ((actual, answer) >= (a, 1))
    return value


def quantiles(hidden):
    ranges = {w: set() for w in J}
    b, laws_by_stage = [], []
    for i in range(R):
        p = [laws[int(j < i)] for j in range(R)]
        samples = [(x, prod(q[t] for q, t in zip(p, x))) for x in product(*p)]
        dist, curve = {}, {}
        for w in J:
            hist = Counter()
            for x, weight in samples:
                hist[transcript(i, x, w, hidden)] += weight
            assert sum(hist.values()) == 16**R
            ranges[w].update(hist.keys())
            dist[w] = hist
            curve[w] = max(a for a in hist if
                           R*sum(v for t, v in hist.items() if t >= a) >= (R-i)*16**R)
        assert list(curve.values()) == sorted(curve.values())
        b.append(curve)
        laws_by_stage.append(dist)
    assert max(map(len, ranges.values())) == 2
    total = forced = rises = 0
    for i in range(R-1):
        p = [laws[int(j < i)] if i != j else {0: 1} for j in range(R)]
        for w in list(J)[:-d]:
            a = b[i][w]
            sum_x = sum_y = 0
            gap = False
            for temp in product(*p):
                wt = prod(q[t] for q, t in zip(p, temp))
                S = sum(u.bit_count() for u in temp) + i
                pad = w-S-1
                assert 0 <= pad <= L
                masses = []
                for side, law in enumerate(laws):
                    mass = 0
                    for x, weight in law.items():
                        data = temp[:i] + (x,) + temp[i+1:]
                        val = fixed(i, data, S+pad+x.bit_count(), hidden, a)
                        if side == 0:
                            assert val >= (transcript(i, data, w, hidden) >= a)
                        else:
                            assert val <= (transcript(i+1, data, w+d, hidden) > a)
                        mass += weight * val
                    masses.append(mass)
                sum_x += wt * masses[0]
                sum_y += wt * masses[1]
                gap |= R*(masses[0]-masses[1]) >= 16
                total += 1
            assert R*sum_x >= (R-i)*16**R
            assert sum_y <= sum(value for t, value in laws_by_stage[i+1][w+d].items() if t > a)
            if R*(sum_x-sum_y) < 16**R:
                assert b[i+1][w+d] > a
                rises += 1
            if b[i+1][w+d] <= a:
                assert gap
                forced += 1
    assert rises and forced
    return total, forced, rises


def curves():
    count = tight = 0
    for top in range(1, 5):
        for step in range(1, 5):
            for seq in combinations_with_replacement(range(top+1), 11):
                marks = {}
                for w in range(len(seq)):
                    for y in range(w+1, len(seq)):
                        if y-w <= step*(seq[y]-seq[w]):
                            marks[w] = y
                            break
                n = len(marks)
                while marks:
                    w = min(marks)
                    y = marks[w]
                    marks = {i: j for i, j in marks.items() if i >= y}
                assert n <= step*top
                tight += n == step*top
                count += 1
    print("charge curves", count, "tight", tight)


def update():
    # Four positives and four negatives. On this layer any subset can
    # be tested monotonically by the OR of its selected minterms.
    u, v = [1]*4, [1]*4
    n = 4
    D = 4*R**2-2
    a, b = [0]*4, [0]*4
    tests = list(product((0, 1), repeat=8))
    for j in range(2*n*D):
        U, V = sum(u), sum(v)
        gap, test = min((sum(k*w for k, w in zip(t[:4], u))*V -
                         sum(k*w for k, w in zip(t[4:], v))*U, t)
                        for t in tests if R*(sum(k*w for k, w in zip(t[:4], u))*V -
                                            sum(k*w for k, w in zip(t[4:], v))*U) >= U*V)
        for i in range(4):
            u[i] *= 2*R-test[i]
            v[i] *= 2*R+test[4+i]
            a[i] += test[i]
            b[i] += test[4+i]
        assert R*gap >= U*V and sum(u)*sum(v) <= D*U*V
    assert min(a) > max(b)
    print("integer updates", 2*n*D, "passing count separation", min(a), max(b))


if __name__ == "__main__":
    for gate in range(K):
        print("position", gate+1, "contexts, forced gaps, strict rises", quantiles(gate))
    curves()
    update()
