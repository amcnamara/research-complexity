"""Exact checks for budgets.md, packing.md and intervals.md, using no optimization."""
from fractions import Fraction as F
from itertools import product


def budgets():
    checks = 0
    for a, b in product(range(-4, 5), repeat=2):
        for theta in (F(1, 3), F(1), F(3)):
            for share in (F(0), F(1, 2), F(1)):
                # Common price 1 after scaling. Test the same four columns.
                def column(x, y):
                    m = share * min(x, y)
                    return (m, x-m, y-m)
                plus = column(max(a, 0), theta * max(b, 0))
                minus = column(max(-a, 0), theta * max(-b, 0))
                u = [x-y for x, y in zip(plus, minus)]
                assert u[0]+u[1] == a and u[0]+u[2] == theta*b
                overlap, residual = abs(u[0]), abs(u[1])+abs(u[2])
                assert 2*overlap+residual == abs(a)+theta*abs(b)
                assert residual >= abs(a-theta*b)
                assert a*b > 0 or not overlap
                if share == 1:
                    assert residual == abs(a-theta*b)
                checks += 1
    print("budget tests", checks)


def signatures(p, q):
    delta = F(1, 8)
    tests = list(product(range(1, p//4+1), range((3*p+3)//4, p+1), range(q)))
    assert len(tests)*32 >= q*p*p
    codes = 2**((q-1).bit_length())
    weights = {(a, j): 1+F((-1)**(a+j), 2000*p)
               for a in range(1, p+1) for j in range(q)}
    rows = [(F(1, 4), lambda a, j: F(a, p)),
            (F(1, 4), lambda a, j: F(a*a, p*p))]
    rows += [(F(1, 2*codes), lambda a, j, b=b: (j & b).bit_count() % 2)
             for b in range(codes)]
    sig = {}
    checked = 0
    for test in tests:
        h, l, j = test
        pos = range(h+1, l+1)
        w = {a: weights[a, j] for a in pos}
        total = sum(w.values())
        avg = F(l+h+1, 2*p)
        var = F((l-h)**2-1, 12*p*p)
        assert sum(F(a, p) for a in pos)/(l-h) == avg
        assert sum((F(a, p)-avg)**2 for a in pos)/(l-h) == var
        sig[test] = []
        for _, d in rows:
            perturbed = {a: w[a]*(1+delta*d(a, j)) for a in pos}
            ratio = sum(perturbed.values())/total
            mean = (ratio-1)/delta
            assert abs(mean-sum(F(d(a, j)) for a in pos)/(l-h)) <= F(2, 1000*p)
            sig[test].append(mean)
            for k in sorted({1, 2, p//4, p//2-1, p}):
                blocks = [range(a, min(a+k, p+1)) for a in range(1, p+1, k)]
                run = [a for block in blocks if block[0] > h and block[-1] <= l
                       for a in block]
                edges = set(pos) - set(run)
                assert len(edges) <= 2*k
                groups = ([run] if run else []) + [[a] for a in edges]
                changes = [sum(perturbed[a]-ratio*w[a] for a in group)
                           for group in groups]
                assert sum(changes) == 0
                residual = sum(map(abs, changes))/total
                assert residual <= 9*delta*k/p and (k > 1 or not residual)
                checked += 1
    count = 0
    for left, right in product(tests, repeat=2):
        h, l, j = left
        a, b, i = right
        if i != j:
            assert sum(prob for (prob, _), u, v in zip(rows, sig[left], sig[right])
                       if abs(u-v) == 1) >= F(1, 4)
        else:
            e = max(abs(u-v) for u, v in zip(sig[left][:2], sig[right][:2]))
            assert max(abs(h-a), abs(l-b)) <= 19*p*(e+F(4, 1000*p))
        count += 1
    print("p, q, tests, signature pairs, block checks", p, q, len(tests), count, checked)


if __name__ == "__main__":
    budgets()
    signatures(8, 3)
    signatures(16, 5)
    signatures(23, 4)
