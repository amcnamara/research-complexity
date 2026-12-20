"""Finite controls for correlated simulation with frozen labels."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product

bits = (0, 1)


def tv(a, b):
    return sum(abs(a.get(k, 0) - b.get(k, 0)) for k in set(a) | set(b))/2


def iid_binary(p):
    return (1-p, p)


def draw(row, table, label):
    allowed = [q if table[i] == label else 0 for i,q in enumerate(row)]
    norm = sum(allowed)
    return tuple(q/norm for q in allowed) if norm else (Q(1), Q(0))


def test_table(prior, frozen, paid, fair):
    # Alice samples T1 conditional on X. Bob samples T2 given T1,S.
    # Bob outputs a noisy function of T2,S. Both wires transmit the
    # exact sampled symbol, isolating the two extraction comparisons.
    true = defaultdict(Q)
    ideal_with_label = defaultdict(Q)
    actual = defaultdict(Q)
    e1, e2 = Q(0), Q(0)
    for x,s in product(bits,repeat=2):
        wt = prior[2*x+s]
        row = iid_binary(Q(1,2) if fair else Q(1+x, 3))
        e1 += wt*abs(sum(row[i] for i in bits if not frozen[i])-Q(1,2))
        for i in bits:
            row2 = iid_binary(Q(1+i+2*s, 5))
            e2 += wt*row[i]*abs(sum(row2[j] for j in bits if not paid[i][j])-Q(1,2))
            for j in bits:
                for y, p in enumerate(iid_binary(Q(1+j, 3) if s else Q(0))):
                    a = wt*row[i]*row2[j]*p
                    true[x,s,y] += a
                    ideal_with_label[frozen[i],x,s,y] += a
        for g,h in product(bits, repeat=2):
            for i, pi in enumerate(draw(row,frozen,g)):
                row2 = iid_binary(Q(1+i+2*s, 5))
                for j, pj in enumerate(draw(row2,paid[i],h)):
                    for y, py in enumerate(iid_binary(Q(1+j, 3) if s else Q(0))):
                        actual[g,x,s,y] += wt*pi*pj*py/4
    assert sum(true.values()) == sum(ideal_with_label.values()) == sum(actual.values()) == 1
    uniform = {(g,x,s,y): w/2 for (x,s,y),w in true.items() for g in bits}
    assert tv(ideal_with_label, actual) <= e1+e2
    frozen_error = tv(ideal_with_label, uniform)
    errors = [tv(true, {(x,s,y):2*w for (k,x,s,y),w in actual.items() if k==g}) for g in bits]
    assert sum(errors)/2 == tv(actual, uniform)
    assert min(errors) <= e1+e2+frozen_error
    return int(frozen_error>0 and e1 == 0)


def frozen_labels():
    cases = leaks = 0
    for weights in [(7,1,2,3), (1,0,0,1), (0,9,1,0), (1,1,1,2**24)]:
        prior = tuple(Q(a,sum(weights)) for a in weights)
        for pattern in product(bits,repeat=6):
            f = pattern[:2]
            p = (pattern[2:4], pattern[4:])
            for fair in bits:
                leaks += test_table(prior,f,p,fair)
                cases += 1
    assert leaks == 128
    return cases, leaks


def rates():
    count = 0
    for i in range(21):
        for j in range(i, 21):
            for k in range(j,21):
                for d in (1,2,7,25):
                    g,h,b,slack = (Q(x,20) for x in (i,j,k,d))
                    fixed = max(0,g-slack)
                    combined = max(0,h-slack)
                    paid = combined-fixed
                    wire = b-combined+slack
                    assert 0 <= paid <= h-g
                    assert b-h <= wire <= b-h+2*slack
                    assert paid+fixed+wire == b+slack
                    count += 1
    return count


def correction():
    # Three possible reports. The original target excludes one.
    # Remove a rare invalid output privately and rescale the
    # remaining law by a small correction lottery.
    count = 0
    for k in range(1,10):
        for j in range(1,50):
            e = Q(1,(j+10)**3)
            target = (Q(0),Q(k,10),Q(10-k,10))
            trial = (e,target[1]-e,target[2])
            trimmed = (Q(0),trial[1]/(1-e),trial[2]/(1-e))
            theta = 10*max(abs(x-y) for x,y in zip(trimmed,target))
            residual = [(x-(1-theta)*y)/theta for x,y in zip(target,trimmed)]
            assert sum(residual)==1 and min(residual)>=0 and 0<theta<1
            count += 1
    return count


if __name__ == '__main__':
    print("Tables, label leaks, rates, corrections:", *frozen_labels(), rates(), correction())
