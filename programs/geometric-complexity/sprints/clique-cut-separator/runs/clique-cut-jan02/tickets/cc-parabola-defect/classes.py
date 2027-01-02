"""Tests on binary prefix classes at eight labels. Arithmetic uses integer masses."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random


n = 8
bits = [tuple(map(int, f"{i:03b}")) for i in range(n)]
depths = range(3)
edges = list(combinations(range(n), 2))
triples = list(combinations(range(n), 3))


def classify(e):
    d = next(d for d in depths if len({bits[i][d] for i in e}) == 2)
    i = next(i for i in e if sum(bits[j][d] == bits[i][d] for j in e) == 1)
    return d, i


classes = defaultdict(list)
for e in triples:
    classes[classify(e)].append(e)
tails = {(d, i): set(j for j in range(n) if bits[j][:d] == bits[i][:d] and
                     bits[j][d] != bits[i][d]) for d, i in classes}


def y_of(law):
    y = Counter()
    for t, wt in law.items():
        for e in combinations(t, 2):
            y[e] += wt
    return y


def singles(y):
    assert sum(y.values()) % 3 == 0
    p = [sum(y[e] for e in edges if i in e) for i in range(n)]
    assert all(a % 2 == 0 for a in p)
    return sum(y.values())//3, [a//2 for a in p]


def penalties(y):
    m, p = singles(y)
    return {g: m-p[g[1]]+sum(p[k] for k in range(n) if k != g[1] and k not in tail)
            for g, tail in tails.items()}


def evaluate(y):
    """Returns every nonlinear stage as well as the substituted pair array."""
    m, p = singles(y)
    L = penalties(y)
    z = {g: max(0, m-2*L[g]) for g in classes}
    run = []
    for v in z.values():
        run.append(max(v, run[-1] if run else 0))
    level = sum(z.values())
    assert level == run[-1]
    lead = [sum(z[g] for g in classes if g[1] == i) for i in range(n)]
    proposed = []
    beta = {}
    acc = 0
    for e in edges:
        h = sum(z[g] for g, tail in tails.items() if set(e) <= tail)
        v = max(0, y[e]+h-m)
        proposed.append(v)
        beta[e] = min(level, acc+v)-min(level, acc)
        acc += v
    inc = [sum(beta[e] for e in edges if i in e) for i in range(n)]
    selected = [min(lead[i], inc[j]) for i in range(n) for j in range(n) if i != j]
    residual = {e: y[e]-beta[e]-min(lead[i], inc[j])-min(lead[j], inc[i])
                for e in edges for i, j in [e]}
    stages = list(z.values())+run+proposed+list(beta.values())+selected+list(residual.values())
    taken = Counter()
    for i in range(n):
        if lead[i]:
            for e in edges:
                if beta[e]:
                    assert i not in e
                    taken[tuple(sorted((i, *e)))] += beta[e]
    return stages, residual, taken


def check(law):
    y = y_of(law)
    stages, residual, taken = evaluate(y)
    assert all(0 <= v <= law[t] for t, v in taken.items())
    assert Counter(residual) == y_of(law-taken)
    return stages, residual


def answers(y):
    m, p = singles(y)

    def square(subset, k):
        return k*k*m + (1-2*k)*sum(p[i] for i in subset) + 2*sum(
            y[e] for e in edges if set(e) <= subset)

    for s in depths:
        costs = {}
        for d, b, a in product(depths, (0, 1), (0, 1)):
            minority = {i for i in range(n) if bits[i][d] == b}
            marked = {i for i in minority if bits[i][s] == 1}
            costs[d, b, a] = (sum(y[i, j] for i, j in edges if bits[i][:d] != bits[j][:d])
                              + square(minority, 1) + square(marked, a))
        yield costs


def signatures():
    keys = {}
    for e in triples:
        d, i = classify(e)
        y = y_of(Counter([e]))
        sig = []
        for s, a in enumerate(answers(y)):
            assert min(a.values()) == 0
            hit = [k for k in a if a[k] == 0]
            assert hit == [(d, bits[i][d], bits[i][s])]
            sig.append(hit[0])
        assert keys.setdefault(tuple(sig), (d, i)) == (d, i)
        assert [g for g, val in penalties(y).items() if val == 0] == [(d, i)]
    assert len(keys) == len(classes)


def linearity():
    rng = Random(317)
    logs = {}
    for e in triples:
        logs[e], res = check(Counter([e]))
        assert not any(res.values())
    verified = 0
    for group in classes.values():
        for _ in range(10):
            law = Counter({e: rng.choice((0, 3, 7, 10**40)) for e in group})
            traces, res = check(law)
            assert not any(res.values())
            assert all(v == sum(w*logs[e][i] for e, w in law.items())
                       for i, v in enumerate(traces))
            verified += 1
    return verified


def mixed():
    active = separated = 0
    for e, f in combinations(triples, 2):
        y = y_of(Counter((e, f)))
        distinct = classify(e) != classify(f)
        assert (min(penalties(y).values()) > 0) == distinct
        assert (sum(min(a.values()) for a in answers(y)) > 0) == distinct
        separated += distinct
        for w in (1, 8, 10**60):
            _, res = check(Counter({e: w, f: 1}))
            active += int(0 < sum(res.values()) < 3*(w+1))
    return separated, active


def parity():
    trials = 0
    for pts in combinations(range(n), 6):
        box = [tuple(pts[2*j+b[j]] for j in range(3)) for b in product((0, 1), repeat=3)]
        u = Counter([box[i] for i in (0, 3, 5, 6)])
        v = Counter([box[i] for i in (1, 2, 4, 7)])
        for anchor in (Counter(), Counter({box[0]: 31})):
            assert y_of(u+anchor) == y_of(v+anchor)
            assert check(u+anchor) == check(v+anchor)
            trials += 1
    return trials


if __name__ == "__main__":
    signatures()
    assert not any(check(Counter())[0])
    print(len(classes), "classes,", linearity(), "linear traces")
    print("different-class pairs, partial peels", mixed())
    print("equal pair readings", parity())
