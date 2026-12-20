"""Exact logarithmic comparisons and tests for selective refinement."""
from fractions import Fraction as Q
from math import lcm,log2,prod
from itertools import product


def log_test(terms, bound, above=False):
    # Compare sum weight * log_2(ratio) to a rational using only integer powers.
    k = lcm(bound.denominator, *(w.denominator for w,r in terms))
    left = prod(r**int(k*w) for w,r in terms)
    right = Q(2)**int(k*bound)
    assert left>right if above else left<right
    return sum(float(w)*log2(r) for w,r in terms)


def mark_information(d):
    # Input S uniform. Mark certain on request, Bernoulli(d) otherwise.
    return [(Q(1,2),2/(1+d)),(d/2,2*d/(1+d)),((1-d)/2,Q(2))]


def refinement(a,g):
    # Mark Y=1 always at S=1, with probability 1/2 at S=0.
    # Given Y=1, H is certain on requests, fair otherwise.
    terms = []
    for x,z,p in ((a,g,Q(7,10)),(1-a,1-g,Q(9,10))):
        terms += [(x/2,1/p),(z/8,1/(2*p)),(z/8,1/(2*(1-p)))]
    return terms


def mean(a,g,d):
    return 2 + (1000*a+2000*(1-a)+1000*d*g)/2


def triangles():
    half = Q(1,2)
    vertices = [(Q(0),half),(Q(0),Q(1)),(Q(1,4),Q(1))]
    prices = [log_test(refinement(a,g),Q(target,1000))
              for (a,g),target in zip(vertices,(184,108,153),strict=True)]
    count = 0
    for i,j in product(range(65),repeat=2):
        a,g = Q(i,64),Q(j,64)
        assert mean(a,g,Q(1,4))<=1127
        if g<=half+2*a:
            assert mean(a,g,half)<=1127
        else:
            weights = (2*(1-g),2*g-1-4*a,4*a)
            assert min(weights)>=0 and sum(weights)==1
            for m in (0,1):
                assert sum(w*u[m] for w,u in zip(weights,vertices))==(a,g)[m]
        count += 1
    return prices,count


def report_control():
    # One short and one long request. Whether baseline fits may depend
    # on the long draw, but every successful branch reproduces it.
    t = Q(1,4096)
    draws = ((0,0,Q(1,2)),(1,0,Q(1,4)),(1,1,Q(1,4)))
    cases = 0
    for off in product((0,1),repeat=3):
        for cap in range(11):
            seen = [Q(0),Q(0)]
            for seq in product(draws,repeat=len(off)):
                for l,prob in enumerate((1-t,t)):
                    y = 1+sum(short*item[0] for short,item in zip(off,seq))
                    h = 1+sum(short*item[1] for short,item in zip(off,seq))
                    baseline = (y+5*l<=cap)
                    fit = (h+5*l<=cap)
                    assert not baseline or fit
                    sent = y if baseline else h
                    assert (sent+5*l<=cap)==fit
                    if fit:
                        seen[l] += prob*prod(item[2] for item in seq)
            assert seen[0]<=1-t and seen[1]<=t
            if cap==10:
                assert seen==[1-t,t]
            cases += 1
    return cases


if __name__ == "__main__":
    print("Baseline:",log_test(mark_information(Q(1,2)),Q(312,1000)))
    print("Common bound:",log_test(mark_information(Q(263,1000)),Q(5338,10000),above=True))
    print("Refinement vertices and grid size:",triangles())
    assert Q(15,8192)<Q(2,1000)
    assert Q(999,2000)*(Q(199999,100)+263-Q(2,1000))>1130
    assert Q(5338,10000)-Q(13,2000)>Q(527,1000)
    assert Q(32+8192000,10**9)<Q(1,100) and Q(22+1000,10**6)<Q(2,1000)
    assert Q(315+200+5,1000)==Q(52,100)
    print("Toy coupled report checks:",report_control())
