"""Condition on a shared index and a nonuniform history law in the rank tests.

The linear-algebra helpers are the published PARTITION examples. The checks
below concern the new conditioning, ambiguous increments and row sample.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path

source = Path(__file__).resolve().parent.parent / "sf-residual" / "reference.py"
digest = "a11bddd3181481920f255e0c1649c27d25e5d1c51c161919a432b79e5a6de74f"
assert sha256(source.read_bytes()).hexdigest() == digest, "Use reference.py at 647679395"
parent = run_path(str(source))
histories, cols, subsets, labels, rank, inc, fits, part, reduction, basis_rows = (
    parent[k] for k in ("histories", "cols", "subsets", "labels", "rank",
                        "inc", "fits", "part", "reduction", "basis_rows"))
P, T, M = 3, 2, 2
tau = Q(1, 4)


def index(sig):
    return sig[0][0] ^ sig[1][1]


def matrix(key):
    # Two different references. The index itself leaks a future bit when the
    # earlier bit is known. These are just numerical arrays.
    return tuple(tuple((k == y)*(x[h]-bit) + key*(k == h)*(j == bit)*(x[1-h]-1)
                       for j,x,k in cols)
                 for h,y,bit in product(range(T),range(M),range(2)))


def context(sig, train, h, j):
    bits = tuple(sig[u] for u in sorted(train))
    past = tuple(sig[u][v] for v in range(T) for u in sorted(labels-train)
                 if (v,u) < (h,j))
    return index(sig), train, bits, h, j, past


def probabilities(law):
    weights = Counter()
    for sig, wt in law.items():
        for train in subsets:
            for h,j in product(range(T), sorted(labels-train)):
                ctx = context(sig, train, h, j)
                weights[ctx,sig[j][h]] += wt
    return weights


def check(law):
    weights = probabilities(law)
    cases = Counter()
    predictions = {}
    uncertain, resolved = set(), set()
    for sig, wt in law.items():
        B = matrix(index(sig))
        for train in subsets:
            a = frozenset(range(len(cols)))
            old = ()
            declared = ()
            flags = set()
            total_wrong = total_correct = 0
            for h in range(T):
                fresh = ()
                group = range(4*h,4*h+4)
                child = frozenset(i for i in a if cols[i][1][h] == sig[cols[i][0]][h])
                for i in group:
                    if not fits(B[i], old+fresh, child):
                        fresh += (B[i],)
                        declared += ((h,i),)
                k = old + fresh
                prev, ss = part(child,train), part(a,train)
                z = {i: reduction(k, sorted(child), tuple(list(B[i]))) for i in group}
                for i in group:
                    if not fits(B[i], k, ss) and fits(B[i], k, prev):
                        flags.add(i)
                for j in sorted(labels-train):
                    yes, no = part(child,{j}), part(a-child,{j})
                    ctx = context(sig,train,h,j)
                    c0, c1 = (weights[ctx,b] for b in range(2))
                    if min(c0,c1) >= tau * (c0+c1):
                        uncertain.add(ctx)
                        total_wrong += inc(old,prev,no)
                        total_correct += inc(old,prev,yes)
                    else:
                        resolved.add(ctx)
                    opp = frozenset(i for i in no if not any(cols[i][1][h+1:]))
                    chosen = basis_rows(tuple(z.values()),opp)
                    count = 0
                    for f in chosen:
                        i = next(i for i in group if z[i] is f)
                        assert fits(B[i], k, prev|yes)
                        if i in flags and not fits(B[i],k,prev|no):
                            count += 1
                            # The message can depend on the whole draw. Check
                            # no inconsistent answers among identical prefixes,
                            # training data, disclosed bases and row flags.
                            clue = (ctx, declared, i)
                            assert predictions.setdefault(clue,sig[j][h]) == sig[j][h]
                    cases[count] += 1
                    prev |= yes
                old += tuple(B[i] for i in group)
                a = child
            assert total_correct <= T * len(declared)
            yield wt*total_wrong, wt*total_correct
    assert uncertain and resolved and predictions
    print("uncertain, low-entropy, prediction contexts, sample counts",
          len(uncertain),len(resolved),len(predictions),sorted(cases.items()))


def replay():
    for law in ({s: 1 for s in histories},
                {s: 1 + 7*s[0][1] + 12*(s[1] == s[2]) for s in histories},
                {s: 1 + s[1][1] for s in histories if s[2][0] != s[0][1]}):
        pairs = list(check(law))
        wrong, right = map(sum,zip(*pairs))
        assert tau*wrong <= right
        print("weighted old increments",wrong,right)
    count = 0
    for den in range(2,41):
        for num in range(1,den):
            for a,b in product(range(6),repeat=2):
                p = Q(num,den)
                assert min(p,1-p)*(p*b+(1-p)*a) <= p*a+(1-p)*b
                count += 1
    print("two-point inequalities",count)


if __name__ == "__main__":
    replay()
