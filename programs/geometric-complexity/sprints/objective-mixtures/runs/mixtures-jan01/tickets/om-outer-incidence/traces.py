"""Sign-neighborhood tests from traces.md. All masses and thresholds are rational."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb

checks = Counter()


def signs(r, w):
    k, u = 3*r, r//2
    m = sum(w.values())/comb(r, 2)
    p = [sum(x for pair, x in w.items() if i in pair)/(r-1) for i in range(k)]
    values = {}
    for a in range(k):
        values['H', a] = p[a]-m/2
        for i in range(k):
            if a == i:
                continue
            values['L', a, i] = p[i]-5*(m-p[a])/(4*u)
            values['U', a, i] = p[i]-2*(m-p[a])/u
            values['E', a, i] = w[min(a, i), max(a, i)]-p[a]/(10*u)
    return values


def cap(r, val):
    # Give both bits value one at an exact tie. All upper constraints in the
    # sign projection are monotone in the inputs, so this also bounds fractions.
    k, u = 3*r, r//2
    high = {i for i in range(k) if val['H', i] >= 0}
    low = {i for i in range(k) if any(val['L', a, i] >= 0 and val['U', a, i] <= 0
                                        for a in high-{i})}
    bad = high | {i for i in range(k) if any(val['L', a, i] <= 0 or val['U', a, i] >= 0
                                               for a in high-{i})}
    N = int(all(val['H', i] <= 0 for i in range(k)))
    pairs = sum(val['E', i, j] >= 0 for i in low for j in (high | low)-{i})
    return (N, F(len(bad), k-u+1), pairs), high, low, bad


def test(r, shift):
    k, u, c = 3*r, r//2, comb(r, 2)
    labels = [(i+shift) % k for i in range(k)]
    A, V = set(labels[:r]), set(labels[r:r+u])
    edges = list(combinations(range(k), 2))
    anchor = {e: F(set(e) <= A) for e in edges}
    mu = {e: F(c, comb(k, 2)) for e in edges}
    bank = {e: F(c, comb(2*r, 2))*set(e).isdisjoint(A) for e in edges}

    def layer(j):
        # Bank mask uniform conditional on j hits. Values by pair type.
        probs = (F(comb(r-j, 2), comb(2*r-u, 2)), F(j*(r-j), u*(2*r-u)),
                 F(comb(j, 2), comb(u, 2)))
        return {e: probs[len(set(e) & V)]*set(e).isdisjoint(A) for e in edges}

    zero, one, two = map(layer, range(3))
    tight = {e: (one[e]+two[e])/2 for e in edges}
    near = {e: (3*anchor[e]+tight[e])/4 for e in edges}
    tiny = F(1, 2**90)
    # Uniform alone lies on the U walls when u=4. Mix with a law missing
    # one label to perturb those ties on a fixed side, retaining full support.
    perturb = {e: (2*mu[e]+F(c, comb(k-1, 2))*(labels[0] not in e))/3 for e in edges}
    assert all(signs(r, perturb).values())
    for y in (mu, anchor, bank, zero, one, two, tight, near):
        row = signs(r, {e: (1-tiny)*y[e]+tiny*perturb[e] for e in edges})
        assert all(row.values())
        parts, *_ = cap(r, row)
        assert sum(parts) >= 1
        checks["positive_laws"] += 1
        if y is near:
            assert parts[0] == 0 and parts[1] < 1 and parts[2] > 0
            checks["pair_needed"] += 1

    old = signs(r, anchor)
    ids = {i: divmod(j, 2) for j, i in enumerate(labels[r:])}
    for code in (0, 1, 13):
        tau = F(code != 0, 2*c*comb(2*r, r))
        changed = bank.copy()
        for i, j in combinations(ids, 2):
            (a, s), (b, t) = ids[i], ids[j]
            if a != b:
                changed[min(i, j), max(i, j)] += tau*(-1)**(s+t+(a+b) % code) if code else 0
        b = {e: (4*one[e]-zero[e])/3 + changed[e]/(12*r*r) for e in edges}
        for delta in (F(1, 1000), tiny):
            marked = signs(r, {e: anchor[e]+delta*b[e] for e in edges})
            assert all(old[g]*marked[g] >= 0 for g in old)
            checks["compatible_signs"] += len(old)
            # Discard even the specified signs not needed in the exclusion.
            for g in marked:
                typ, a, *rest = g
                if typ in ('L', 'U') and (a not in A or (rest[0] not in V and typ == 'L')):
                    marked[g] = 0
                if typ == 'E' and (a not in V or rest[0] not in A | V):
                    marked[g] = 0
            parts, high, low, bad = cap(r, marked)
            assert (high, low, bad) == (A, V, set(labels)-V)
            assert sum(parts) == F(k-u, k-u+1) < 1
            checks["excluded_faces"] += 1


if __name__ == "__main__":
    for r in (8, 9, 12, 19):
        for shift in (0, 3, 2*r+1):
            test(r, shift)
    print(dict(checks))
