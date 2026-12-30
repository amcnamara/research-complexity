"""Exact finite checks, including all word columns in the side-two test."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def tiny():
    count = 0
    # Input order (+,0), (+,1), (-,0), (-,1).
    for scale, j in product((1, 17, 1024), range(17)):
        t = F(j, 16)
        rows = [[scale*x, scale*(1-x), scale*x+2*b, scale*(1-x)+2*b]
                for x in (1, 0) for b in (0, 1)]
        off = [t/2, (1-t)/2, 0, 0]
        other = [0, 0, t/2, (1-t)/2]
        a = F(1, 2)+F(scale, 4)
        nu1 = [-a, a, 0, 0]
        nu = [F(1, 4)-v for v in nu1]
        for col in zip(*rows):
            assert min(dot(nu, col), dot(nu1, col)) >= 0
        d = []
        for i, row in enumerate(rows):
            shift = scale*(t if i < 2 else 1-t)
            assert dot(row, off) + dot(row, other) == shift+i % 2
            assert 2*dot(row, off) == shift
            d.append(dot(row, off))
        assert -dot(nu, [0, 1, 0, 1]) == sum(d)/4 == F(scale, 4)
        count += 1
    print('two-word primal / dual optima', count)


def readings():
    # Sixteen possible residues. Count all outputs on all 256 inputs,
    # then the largest preimage of a prescription on four positions.
    blocks = [(1, 2, 4, 8, 9, 7, 3, 11),
              (5, 6, 12, 11, 2, 3, 8, 4),
              (7, 10, 13, 12, 5, 3, 14, 9)]
    def code(x):
        return tuple((dot(a, x) >> i) & 1 for a in blocks for i in range(4))
    values = [code(x) for x in product((0, 1), repeat=8)]
    sizes = []
    for positions in combinations(range(12), 4):
        freq = Counter(tuple(v[j] for j in positions) for v in values)
        sizes.append(max(freq.values()))
    print('four-position sets, largest preimage', len(sizes), max(sizes))
    assert max(sizes) <= 32


# Word and X order are y, left, right and row-major, respectively.
# Use monetary units 1/256 and weights 1 +/- 1/256.
P = 5*256
R = 29
H = 4
B = 8*P
K = 64
M = 64*K*B
WORDS = list(product((0, 1), repeat=6))
CUBE = list(product((0, 1), repeat=4))
EDGES = list(product(range(2), repeat=2))


def base(signs, pattern):
    X = [255+2*z for z in signs]
    # One subset per selector. The indicated rows pay right.
    splits = [X[2*a+j]*(1-pattern[2*i+a])
              for i in range(2) for a, j in EDGES]
    amounts = []
    for i in range(2):
        t = splits[4*i:4*i+4]
        amounts.extend([sum(t[2*a:2*a+2]) for a in range(2)])
        amounts.extend([sum(X[2*a+j]-t[2*a+j] for a in range(2))
                        for j in range(2)])
    old = [P-sum(X)] + X + amounts
    for k, paid in enumerate(splits):
        old.extend([paid, X[k % 4]-paid])
    assert len(old) == R and min(old) >= 0 and 2*max(old) <= B
    return X, amounts, [2*v for v in old]


def loss(X, amounts, w):
    charge = sum(w[i]*w[2+a]*amounts[4*i+a]
                 for i in range(2) for a in range(4))
    reward = sum(w[2+a]*w[4+j]*X[2*a+j] for a, j in EDGES)
    return P*(1-sum(w[:2]))**2 - reward + charge


def column(w):
    # Twice the normalized column.
    mask = int(sum(w[:2]) != 1)
    g = [mask] + [mask*(1-w[2+a]*w[4+j]) for a, j in EDGES]
    g.extend(mask*w[i]*w[2+a] for i in range(2) for a in range(4))
    for i in range(2):
        for a, j in EDGES:
            m = (1-mask)*w[i]
            g.extend([m*w[2+a]*(1-w[4+j]), m*w[4+j]*(1-w[2+a])])
    assert len(g) == R and set(g) <= {0, 1}
    return g


# A gate form has constant, four input coefficients and sparse parents.
# All gate values are doubled so that no floating point enters.
ZERO = (0, [0]*4, {})


def circuit():
    forms = []
    def relu(const, prices, parents):
        forms.append((ZERO, (const, prices, parents.copy())))
        return len(forms)-1

    for e in range(H):
        # raw sign in {-1,+1}, at the mean use 0.
        prices = [2*int(e == j) for j in range(H)]
        relu(1, prices, {})
        relu(-1, prices, {})

    outputs = []
    for block in range((R+2)//3):
        # Cyclic choices of three coordinates. A test of payments,
        # separate from the dispersion count in readings().
        parents = {}
        for j in range(3):
            e = (block+j) % H
            parents[2*e] = 1 << j
            parents[2*e+1] = -(1 << j)
        for i in reversed(range(6)):
            k = 1 << i
            first = relu(2-2*k, [0]*H, parents)
            second = relu(-2*k, [0]*H, parents)
            parents[first], parents[second] = -k, k
            if i < 3:
                outputs.append((first, second))
    for a, b in outputs[:R]:
        forms.append(((0, [0]*H, {a: -1, b: 1}),
                      (-2, [0]*H, {a: 1, b: -1})))
    c = [1]*len(forms)
    for j in reversed(range(len(forms))):
        left, right = (f[2] for f in forms[j])
        for i in left.keys() | right.keys():
            c[i] += max(abs(left.get(i, 0)), abs(right.get(i, 0)))*(2*c[j]-1)
    return forms, c


def evaluate(forms, c, inputs):
    y, slacks = [], []
    for gate in forms:
        vals = [a+dot(prices, inputs)+sum(y[j]*v for j, v in parents.items())
                for a, prices, parents in gate]
        y.append(max(vals))
        slacks.append(tuple(y[-1]-v for v in vals))
    return dot(c, y), slacks


def presentation(forms, c, slacks, side, flip=None):
    mass = c.copy()
    p = [None]*len(c)
    evals = [0]*5
    for j in reversed(range(len(c))):
        assert 1 <= mass[j] <= 2*c[j]-1
        a, b = slacks[j]
        i = side if a == b else int(b < a)
        if j == flip:
            i = 1-i
        p[j] = (mass[j]*(1-i), mass[j]*i)
        if j >= len(c)-R:
            assert sum(p[j]) == 1
        const, prices, parents = forms[j][i]
        for k, v in enumerate([const]+prices):
            evals[k] += v*mass[j]
        for k, v in parents.items():
            mass[k] += v*mass[j]
    return p, evals


def flatten(pairs):
    return [a for pair in pairs for a in pair]


def coupled_row(slacks, f):
    row = [d*(M//2) for d in flatten(slacks[:-R])]
    for du, v in zip(slacks[-R:], f, strict=True):
        for d in du:
            row.extend([d*(M//2), d*(M//2)+v])
    return row


def coupled_column(p, g):
    # Doubled preimage, including the unmodified gate inputs.
    col = [2*x for x in flatten(p[:-R])]
    for mass, v in zip(p[-R:], g, strict=True):
        for t in mass:
            col.extend([t*(2-v), t*v])
    return col


def paired_example():
    forms, c = circuit()
    means = evaluate(forms, c, [0]*4)
    trials = [(means[1], j) for j in range(2)]
    for x in CUBE[::5]:
        test = evaluate(forms, c, [2*u-1 for u in x])
        trials.append((test[1], 0))
    lifts = [presentation(forms, c, sl, j) for sl, j in trials]
    # Blocks zero and four use identical inputs. Force the losing
    # alternative at one or the other repeated terminal readout.
    _, trial = evaluate(forms, c, [-1]*4)
    for offset in (0, 12):
        lifts.append(presentation(forms, c, trial, 0, len(c)-R+offset))
    assert lifts[-1][1] == lifts[-2][1] and lifts[-1][0] != lifts[-2][0]
    gs = {word: column(word) for word in WORDS}
    cols = [{word: coupled_column(p, g) for word, g in gs.items()}
            for p, _ in lifts]
    # One column per ambient sum. The constant in (17) is read on
    # the first selector single, all entries here scaled by 2*P.
    cache = {}
    for (_, z), table in zip(lifts, cols, strict=True):
        Z = [0]*21
        Z[0] = M*(z[0]-256*sum(z[1:]))
        for j, (a, b) in enumerate(combinations(range(6), 2), 6):
            if 2 <= a < 4 <= b:
                Z[j] = P*M*z[1+2*(a-2)+b-4]
        for w, col in table.items():
            point = w + tuple(a*b for a, b in combinations(w, 2))
            key = tuple(t+2*P*u for t, u in zip(Z, point, strict=True))
            table[w] = cache.setdefault(key, col)
    assert len(cache) <= len(WORDS)*(len(lifts)-1)
    assert all(cols[-1][w] is cols[-2][w] for w in WORDS)
    print('presentations, distinct sum columns', len(WORDS)*len(lifts), len(cache))
    for p, z in lifts[:2]:
        assert means[0] == z[0]
        assert p[0][1] >= 1 and p[1][0] >= 1

    checks = losing = cap = 0
    rows = {}
    for x in CUBE:
        raw = [2*u-1 for u in x]
        support, slacks = evaluate(forms, c, raw)
        assert all(sorted(pair) == [0, 2] for pair in slacks[-R:])
        deficits = []
        for p, z in lifts:
            cost = support-dot([1]+raw, z)
            assert dot(flatten(p), flatten(slacks)) == cost >= 0
            deficits.append(cost*(M//2))
        # The indicated two slacks add to half a unit on every sign.
        hold = 4*H*256*(slacks[0][1]+slacks[1][0])//2
        for a in CUBE:
            X, b, f = base(x, a)
            row = coupled_row(slacks, f)
            assert len(row) == 2*len(forms)+2*R
            rows[x, a] = row
            winner = (1, 0, 0, 0, 0, 0)
            common = cols[0][winner].copy()
            for pos in (1, 2):
                # scale the equality by M to keep the payment integral
                assert common[pos]*M >= 2*4*H*256
            common = [M*v for v in common]
            for pos in (1, 2):
                common[pos] -= 2*4*H*256
            assert dot(row, common) == 2*M*(deficits[0]-hold)
            assert hold >= sum(X)
            for w, g in gs.items():
                target = loss(X, b, w)
                assert dot(f, g) == 2*target
                added = [max(0, hold-sum(X)), P]+X+b
                new = [1, (1-sum(w[:2]))**2]
                new += [1-w[2+i]*w[4+j] for i, j in EDGES]
                new += [w[i]*w[2+j] for i in range(2) for j in range(4)]
                assert dot(added, new) == target+hold
                cap += 1
                for cost, table in zip(deficits, cols, strict=True):
                    assert dot(row, table[w]) == 2*(target+cost)
                    checks += 1
                    losing += int(cost > 0)

    # Uniform test on the two small cubes. Each alpha is supported at
    # a single X and moves one selector bit. Check (5) at all paid rows.
    sums = [sum(v) for v in zip(*rows.values())]
    count = 0
    for x in CUBE:
        for i in range(4):
            lo = (0,)*4
            hi = tuple(int(j == i) for j in range(4))
            for total, l, r in zip(sums, rows[x, lo], rows[x, hi], strict=True):
                assert K*len(rows)*abs(r-l) <= total
                count += 1
    print('gates, total row count without box', len(forms), len(sums))
    print('joint entries, losing, fresh row checks, signed inequalities',
          checks, losing, cap, count)


if __name__ == '__main__':
    tiny()
    readings()
    paired_example()
