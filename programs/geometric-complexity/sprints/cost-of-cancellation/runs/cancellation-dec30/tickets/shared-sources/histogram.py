"""Integer-scaled replay of the neighborhood test (15)-(18)."""
from itertools import product

E = 3*1024
ETA = E//128


def relu(x):
    return max(x,0)


def level(z, bound, base):
    # Integer units throughout, including between levels.
    val = 0
    penalty = 0
    exp = E
    huge = base**(1 << bound.bit_length()) + 1
    for h in reversed(range(bound.bit_length())):
        a = 1 << h
        v = z-a*E+E//2
        flag = min(E,relu(4*(v+E//8)))
        penalty += min(relu(v+E//4),relu(E//4-v))
        z -= a*flag
        val += a*flag
        signal = huge*(2*flag-E)
        exp += (base**a-1)*(relu(exp+signal)-relu(signal))
    penalty += relu(z-ETA)+relu(-z-ETA)+relu(val-(bound*E+E//2))
    if penalty < ETA:
        assert val % E == 0 and 0 <= val <= bound*E
        assert exp == E*base**(val//E) and abs(z) < 2*ETA
    return val, penalty, exp


def row_test(left, counts, steps):
    p, q = len(left), len(counts)
    K = p+1
    levels = [sum(steps[:j]) for j in range(q+1)]
    lhs = [level(z,levels[-1],K) for z in left]
    rhs = [level(z,p,K) for z in counts]
    penalty = sum(x[1] for x in lhs+rhs)
    c = [0]+[x[0] for x in rhs]+[p*E]
    jumps = [b-a for a,b in zip(c,c[1:])]
    penalty += sum(relu(-d-E//2) for d in jumps)
    diff = sum(x[2] for x in lhs)-sum(d*K**v for d,v in zip(jumps,levels))
    penalty += relu(diff-E//2)+relu(-diff-E//2)
    if penalty < ETA:
        positions = [levels.index(x[0]//E) for x in lhs]
        for j,y in enumerate(counts):
            canonical = sum(v <= j for v in positions)*E
            assert abs(y-canonical)*steps[j] < 6*ETA
    return penalty


def exhaust(p, steps):
    q = len(steps)
    levels = [sum(steps[:j]) for j in range(q+1)]
    total = accepted = noise = 0
    for z in product(range(levels[-1]+1),repeat=p):
        left = [x*E for x in z]
        valid = all(x in levels for x in z)
        for a in product(range(p+1),repeat=q):
            c = [x*E for x in a]
            ok = row_test(left,c,steps) < ETA
            expect = valid and all(x == sum(v < levels[j+1] for v in z)
                                   for j,x in enumerate(a))
            assert ok == expect
            if ok:
                accepted += 1
                for step in [-2*ETA,-2*ETA+1,-ETA,0,ETA,2*ETA-1,2*ETA]:
                    for i in range(p+q):
                        y = left+c
                        y[i] += step
                        assert (row_test(y[:p],y[p:],steps) < ETA) == (abs(step)<2*ETA)
                        noise += 1
            total += 1
    assert accepted == (q+1)**p
    print("step sizes, arrays, accepted, boundary checks",steps,total,accepted,noise)


if __name__ == "__main__":
    exhaust(3,[1,1,1])
    exhaust(3,[3,1,1])
    for v in range(-E,10*E):
        val,loss,_ = level(v,7,4)
        assert (loss < ETA) == any(abs(v-k*E) < 2*ETA for k in range(8))
    print("single-level grid",11*E)
