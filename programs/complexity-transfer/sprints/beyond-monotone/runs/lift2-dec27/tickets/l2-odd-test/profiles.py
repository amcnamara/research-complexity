"""Finite controls for residues.md and coupling.md, without random sampling."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product

from examples import bits, eliminate, flags, par, rank, total, vector


def descend(a, h):
    """Propagate an entire nondecreasing truth table to each child."""
    assert len(h) == len(a)+1 and h == sorted(h)
    if len(a) == 1:
        return [h[0]]
    left, right = a[:len(a)//2], a[len(a)//2:]

    def give(child, sibling):
        t = sorted(h+sibling)
        sent = t[len(sibling):len(sibling)+len(child)+1]
        return descend(child, sent)
    return give(left, right)+give(right, left)


def all_profiles(lens, g):
    b, q, d = len(lens), sum(lens), g+1
    h = (q-g)//2
    assert 2*h+g == q
    blocks = [list(range(sum(lens[:i]), sum(lens[:i+1]))) for i in range(b)]
    decisions = saturated = 0
    for res in product(range(d), repeat=b):
        if (sum(res)-h) % d:
            continue

        def rounded(j, a):
            return a-(a-res[j]) % d

        def guard(x):
            return int(sum(rounded(j, sum(x[i] for i in block))
                           for j, block in enumerate(blocks)) >= h)
        outcomes = {}
        for inp in product((0, 1), repeat=q):
            count = [sum(inp[i] for i in block) for block in blocks]
            adjusted = [[int(rounded(j, c)+g >= v) for v in range(1, lens[j]+g+1)]
                        for j, c in enumerate(count)]
            assert guard(inp) == sorted(sum(adjusted, []), reverse=True)[h+b*g-1]
            signs = []
            for j, block in enumerate(blocks):
                others = sorted(sum(adjusted[:j]+adjusted[j+1:], []), reverse=True)

                def at(v):
                    return int(v < 1) if v <= 0 or v > len(others) else others[v-1]
                table = [at(h+(b-1)*g-rounded(j, c)) for c in range(lens[j]+1)]
                signs += descend([inp[i] for i in block], table)
            direct = [guard(inp[:i]+(0,)+inp[i+1:]) for i in range(q)]
            assert signs == direct
            outcomes[inp] = [guard(inp)]+signs
            if sum(inp) in (h, h+g) and guard(inp):
                lost = [c-rounded(j, c) for j, c in enumerate(count)]
                assert sum(lost) == sum(inp)-h
                assert sum(x > 0 for x in lost) <= g
                for j in range(b):
                    for i in blocks[j]:
                        assert signs[i] == int(bool(lost[j]) or not inp[i])
                saturated += 1
            decisions += 1
        for inp, outputs in outcomes.items():
            for i in range(q):
                raised = outcomes[inp[:i]+(1,)+inp[i+1:]]
                assert all(x <= y for x, y in zip(outputs, raised))
    print("blocks, gap, inputs with profiles, passing endpoint profiles",
          lens, g, decisions, saturated)


def local_masses():
    # Average over one five-slot permutation and both orientations,
    # fixing the data signs arbitrarily in each. Reserve omits a
    # uniform entry on the first list and adds one on the second.
    cases = 0
    for k in range(2, 7):
        for a, b, c, d in product((0, 1), repeat=4):
            hits, labels = Counter(), Counter()
            for perm in permutations(range(5)):
                for first, j in product((0, 1), range(k)):
                    w = {a, 2+b}
                    y = {c, 2+d}
                    if first and j != 0:
                        w.add(4)
                    if first or j == 0:
                        y.add(4)
                    hits.update(perm[i] for i in w)
                    hits.update(perm[i] for i in set(range(5))-y)
                    labels.update([perm[a], perm[2+(1-d)]])
            trials = 120*2*k*2
            for i in range(5):
                assert 1-2*Fraction(hits[i], trials) == Fraction(1, 5*k)
                assert Fraction(labels[i], trials) == Fraction(1, 5)
            cases += 1
    print("slot marginal checks", cases)


def data_control():
    # g=2, k=2, m=4, one chain and one repeated label. Work before
    # augmentation and contract common fillers. Leave inactive columns out.
    c = [0b0111, 0b1011, 0b1101, 0b1110]
    m, k = 4, 2
    u_star, u0, priv, theta, f1, f2 = [1 << j for j in range(8, 14)]
    t = u_star | ((1 << m)-1)
    f = [t ^ theta, f1, f2]
    reserve = [priv, priv ^ f1, f2, f2]
    data = []
    for j in range(m):
        u, v = 1 << j, 1 << (j+m)
        data.append([u, u ^ (c[j] << m), v, v ^ theta])
    assert rank(c) == m
    checks = 0
    for idx, pi in enumerate(permutations(range(m))):
        for a, b in product(range(1 << m), repeat=2):
            z = par(total(c, a) & b)
            choices = []
            enabled = [u_star, u0]
            aux = {}
            syndrome = total(c, a)
            chosen = [idx % k, (idx//2) % k]
            normal = theta | (b << m) | sum(
                (par(c[j] & b) & (a >> j)) << j for j in range(m))
            # Include the two test orientations on the actual active
            # slot and helper indicators. Each local permutation is a
            # deterministic function of the loop indices for this replay.
            for j in range(m):
                extra = pi[j]
                logical = data[j]+[reserve[extra]]
                selected = {a >> j & 1, 2+(b >> j & 1)}
                if (extra < k and (z or extra != chosen[0])) or (
                        extra >= k and z and extra == k+chosen[1]):
                    selected.add(4)
                offset = (idx+a+3*b+j) % 5
                positions = [(r+offset) % 5 for r in range(5)]
                choices.append((positions, selected))
                for r, pos in enumerate(positions):
                    e = 1 << (14+5*j+pos)
                    helper = e ^ logical[r]
                    enabled.append(helper)
                    if r in selected:
                        enabled.append(e)
                    if par(logical[r] & normal):
                        normal |= e
                    aux[j, r] = (e, helper)
            assert rank(enabled) == len(enabled)
            if z:
                assert par(normal & t)
                assert all(not par(normal & x) for x in enabled+f)
                assert len(enabled) == 33
                for j in range(m):
                    assert par(normal & aux[j, 3-(b >> j & 1)][0])
            else:
                assert rank(enabled+f) == 34
                _, relations = eliminate(enabled+[t])
                (_, w), = relations
                used = {enabled[i] for i in bits(w) if i != len(enabled)}
                for j in range(m):
                    assert set(aux[j, a >> j & 1]) <= used
                    if syndrome >> j & 1:
                        assert set(aux[j, 2+(b >> j & 1)]) <= used

            def read(j, label, orient):
                positions, present = choices[j]
                cells = {positions[r] for r in present}
                if not orient:
                    return int(any(p in cells and p == positions[label] for p in range(5)))
                return int(all(p not in cells or p != positions[label] for p in range(5)))

            for orient in (0, 1):
                pairs = []
                for i, row in enumerate(c):
                    for j in bits(row):
                        x = [read(i, v ^ orient, orient) for v in (0, 1)]
                        y = [read(j, 2+(v ^ orient), orient) for v in (0, 1)]
                        pairs.append((x[0] | y[0], x[1] & y[1]))
                assert flags(pairs)[orient] == int(z == orient)
            checks += 1
    print("permuted reserve and data endpoints", checks)


def match():
    # Two lists of k slots. Pair mass with identical block labels first
    # and permute the unmatched remainders. Every marginal stays uniform.
    k, tests = 3, 0
    for colors in product(range(3), repeat=2*k):
        a, b = colors[:k], colors[k:]
        first, second = Counter(a), Counter(b)
        best = max(sum(a[i] == b[perm[i]] for i in range(k))
                   for perm in permutations(range(k)))
        assert best == k-sum((first-second).values())
        tests += 1
    print("matched block-label lists", tests)


def differences(lens, g):
    # Test the single modular key in restricted.md. Small deterministic
    # weights are sufficient here. Check the separation property first.
    q, b = sum(lens), len(lens)
    h = (q-g)//2
    assert q == 2*h+g
    block = [i for i, size in enumerate(lens) for _ in range(size)]
    keys = list(combinations_with_replacement(range(b), g))
    bound = len(keys)**2+1
    w = [(g+1)**i for i in range(b)]
    assert max(w) <= bound
    modulus = g*bound+1
    assert len({sum(w[i] for i in key) % modulus for key in keys}) == len(keys)

    def table(x):
        states = [set() for _ in range(h+1)]
        states[0].add(0)
        for i in bits(x):
            for j in range(h, 0, -1):
                states[j].update((v+w[block[i]]) % modulus for v in states[j-1])
        return states[h]

    cases = 0
    for size in (h, h+g):
        for word in combinations(range(q), size):
            x = vector(word)
            allowed = table(x)
            omitted = [table(x & ~(1 << i)) for i in range(q)]
            assert size != h or len(allowed) == 1
            for residue in allowed:
                sets = [tuple(sorted(block[i] for i in set(word)-set(selection)))
                        for selection in combinations(word, h)
                        if sum(w[block[i]] for i in selection) % modulus == residue]
                assert len(set(sets)) == 1
                dirty = set(sets[0])
                assert len(dirty) <= g
                for i in range(q):
                    if block[i] not in dirty:
                        assert (residue in omitted[i]) == (i not in word)
                cases += 1
    print("modular key blocks, gap, compatible branches", lens, g, cases)


if __name__ == "__main__":
    all_profiles([2, 2, 3], 1)
    all_profiles([1, 2, 2, 3], 2)
    all_profiles([2, 1, 3, 1], 3)
    differences([2, 2, 3], 1)
    differences([1, 2, 2, 3], 2)
    differences([2, 1, 3, 1], 3)
    local_masses()
    data_control()
    match()
