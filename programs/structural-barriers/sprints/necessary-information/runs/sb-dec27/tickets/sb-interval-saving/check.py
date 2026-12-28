"""Exact finite checks for proof.md and groups.md, using only the standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

D = 7
M = 3
T = 3
# The address classes have sizes 1, 4, 9 before marking. The rest are short.
LABELS = {v: g for g in range(M) for v in product(range(D), repeat=2)
          if sum(i*i for i in range(1, g+1)) <= (v[0]+D*v[1])*11 % (D*D)
          < sum(i*i for i in range(1, g+2))}
PI = (F(1, 6), F(2, 6), F(3, 6))
WINDOWS = (3, 6, 12)
OFFSETS = {v: tuple((v[1]-k*v[0]) % D for k in (1, 2, 3))
           for v in product(range(D), repeat=2)}
PAIRS = ((0, 1), (0, 2), (1, 2))


def assertions_for_labels():
    sizes = Counter(LABELS.values())
    assert sizes == Counter({0: 1, 1: 4, 2: 9})
    assert all(PI[i]**2 == F(sizes[i], 36) for i in sizes)
    for i, j in PAIRS:
        assert len({(o[i], o[j]) for o in OFFSETS.values()}) == D**2
    # A restriction to a single address can break independence.
    sample = [OFFSETS[v] for v in LABELS if LABELS[v] == 1]
    assert any(sum(o[0] == i and o[1] == j for o in sample)*len(sample)
               != sum(o[0] == i for o in sample)*sum(o[1] == j for o in sample)
               for i, j in product(range(D), repeat=2))


def mean(weights, f):
    return F(sum(w*f(x) for x, w in weights.items()), sum(weights.values()))


def horizontal(i, offset, y):
    a = (y & (1 + 3*i + 2*offset)).bit_count() % 2
    return a ^ int((y + i*offset) % (offset+3) == 1)


def children(weights, g):
    groups = defaultdict(dict)
    for y, w in weights.items():
        groups[y & WINDOWS[g]][y] = w
    return list(groups.values())


def check_windows():
    assertions_for_labels()
    # Nonproduct law. First condition on a trace bit and a short observation.
    start = defaultdict(dict)
    for y in range(32):
        start[(y ^ (y >> 3)) & 1, y & 16][y] = 1 + (y*y + 5*y + 2) % 11
    functions = [(i, j) for i in range(3) for j in range(D)]
    history_count = products = restrictions = nonzero = 0
    for root in start.values():
        budget = Counter()
        states = {0: F(1)}
        for t in range(T):
            new = Counter()
            for seen, path_prob in states.items():
                # Merge repeated observations and identical sample sets.
                for g in range(M):
                    new[seen | WINDOWS[g]] += path_prob*PI[g]
                partition = defaultdict(dict)
                for y, w in root.items():
                    partition[y & seen][y] = w
                for weights in partition.values():
                    history_count += 1
                    weight = path_prob*F(sum(weights.values()), sum(root.values()))
                    base = {k: mean(weights, lambda y: horizontal(*k, y)) for k in functions}
                    for g in range(M):
                        parts = children(weights, g)
                        law = {i: sum(part.values()) for i, part in enumerate(parts)}
                        f = {k: [mean(part, lambda y: horizontal(*k, y)) for part in parts]
                             for k in functions}
                        energy = {k: mean(law, lambda u: (f[k][u]-base[k])**2)
                                  for k in functions}
                        for k in functions:
                            assert mean(law, lambda u: f[k][u]) == base[k]
                            assert mean(law, lambda u: f[k][u]**2)-base[k]**2 == energy[k]
                            budget[k] += weight*PI[g]*energy[k]
                        for v, label in LABELS.items():
                            if label != g:
                                continue
                            keys = list(enumerate(OFFSETS[v]))
                            error = abs(mean(law, lambda u: prod(f[k][u] for k in keys))
                                        - prod(base[k] for k in keys))
                            pairs = F(0)
                            for i, j in PAIRS:
                                a, b = keys[i], keys[j]
                                bound = mean(law, lambda u:
                                             abs((f[a][u]-base[a])*(f[b][u]-base[b])))
                                assert bound**2 <= energy[a]*energy[b]
                                pairs += bound
                            assert error <= pairs
                            nonzero += error > 0
                            products += 1
                        for i, j in PAIRS:
                            vals = [energy[i, o[i]]*energy[j, o[j]]
                                    for o in OFFSETS.values()]
                            ex = sum(energy[i, k] for k in range(D))/D
                            ey = sum(energy[j, k] for k in range(D))/D
                            assert sum(vals)/D**2 == ex*ey
                            on_label = [r for r, v in zip(vals, OFFSETS) if LABELS.get(v) == g]
                            freq = F(len(on_label), D**2)
                            assert freq*sum(on_label)/D**2 <= freq*ex*ey
                            assert freq*ex*ey <= freq*((ex+ey)/2)**2
                            restrictions += 1
            states = new
            assert sum(states.values()) == 1
        assert all(budget[k] <= base_max(root, k) for k in functions)
    assert nonzero
    print(history_count, 'histories,', products, 'conditional products,', nonzero,
          'nonzero discrepancies,', restrictions, 'address pair tests')


def base_max(root, key):
    p = mean(root, lambda y: horizontal(*key, y))
    return p*(1-p)


def check_omission():
    u, z, lam = F(225, 1000), F(55, 100), F(736, 1000)
    threshold = F(548, 1000)
    assert 4*u*z*2*threshold > lam**2
    assert (1-lam)*(1+F(74, 100)) > 2*u
    assert F(74, 100)**2 <= threshold
    assert F(551, 549)**500 > 2
    assert F(1001**2, 4000) < 251
    assert F(37, 100)**3 < F(551, 1000)**5
    d = F(552, 1000)
    assert d-lam*d*(1-d) < F(37, 100)
    grid = [threshold, F(2, 3), F(7, 10), lam, F(741, 1000), F(3, 4),
            F(4, 5), F(5, 6), F(9, 10), F(1)]
    cases = 0
    for p in product(grid, repeat=3):
        if min(p[i]*p[j] for i, j in PAIRS) < threshold:
            continue
        # Given the small layer bit, each horizontal is one or its permission.
        for flags in product(range(2), repeat=3):
            s, t, r = [F(1) if on else prob for on, prob in zip(flags, p)]
            upper = u*(s+t) + z*r
            middle = lam + max(r-lam, 0)*s*t
            assert middle <= upper
            weights = []
            for a, b in product(range(2), repeat=2):
                prob = (p[0] if a else 1-p[0])*(p[1] if b else 1-p[1])
                joint = r*(a or flags[0])*(b or flags[1])
                weights.append((prob*lam, prob*joint))
            scores = [sum(row[v] for row, v in zip(weights, code))
                      for code in product(range(2), repeat=4)]
            assert max(scores) == middle
            cases += len(scores)
    # Negative control. A common variable has three states. The vertical
    # accepts the first two. Horizontal rules are one, small layer, or
    # small layer AND local permission. Only the latter pays a pair deficit.
    s = F(7, 10)
    first, second, third = d*(1-s), d*s, 1-d
    assert first + second + third == 1 and first + second == d
    assert first + d*second + d*s*third == d
    hit = first + d*second
    assert hit**3 > d**5 and s*s < threshold
    print(cases, 'vertical truth tables, violating example joint hit', hit,
          'and pair product', s*s)


def check_bins():
    # Rational group examples at distinct masses and changing group counts.
    count = 0
    for e in (F(1, 10**k) for k in range(1, 12)):
        for n in (1, 3, 17, 257, 1024):
            gains = [min(e, F((i+1)**2, n**4)) for i in range(n)]
            x = sum(gains)
            pairs = (x*x - sum(u*u for u in gains))/2
            assert x-pairs/(500*e) <= x-(x*x-e*x)/(1000*e) <= 251*e
            count += 1
    print(count, 'bin checks')


if __name__ == '__main__':
    check_windows()
    check_omission()
    check_bins()
