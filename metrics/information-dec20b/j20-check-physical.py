"""Integer convolution under tilted product fields, and zero-level controls."""
from math import log
from collections import defaultdict
from itertools import product


def conv(a, b):
    c = defaultdict(int)
    for x,u in a.items():
        for y,v in b.items():
            c[x+y] += u*v
    return c


def group(r, sign):
    a = {0:1}
    for j in range(r):
        tilt = sign * (-1)**j
        a = conv(a, {-1:8-tilt, 1:8+tilt})
    return a


def test(r):
    one = defaultdict(int)
    for (x,a),(y,b) in product(group(r,1).items(), group(r,-1).items()):
        one[x*y] += a*b
    two = conv(one, one)
    three = conv(two,one)
    peaks = defaultdict(int)
    for x,p in three.items():
        peaks[x//r] = max(peaks[x//r],p)
    rest = {0:1}
    for _ in range(13):
        rest = conv(rest, one)
    mass = sum(rest.values())*sum(three.values())
    # Every translate of an integer interval of r points.
    window = max(sum(rest.get(j-i,0) for i in range(r)) for j in rest)
    peak = max(conv(three,rest).values())
    assert peak <= window*sum(peaks.values())
    assert r*sum(peaks.values()) <= 20*sum(three.values())
    assert r*4*peak <= 20*mass
    return (round(two[0]*r/sum(two.values())/log(2*r),4),
            round(r*sum(peaks.values())/sum(three.values()),4))


def masks():
    cases = 0
    for r,m in ((1,6),(2,3),(3,2),(6,1)):
        counts = defaultdict(lambda: defaultdict(int))
        for x in product((-1,1),repeat=2*m*r):
            groups = [x[j:j+r] for j in range(0,len(x),r)]
            score = sum(sum(a)*sum(b) for a,b in zip(groups[::2],groups[1::2]))
            if abs(score) > 1:
                continue
            if r == 1:
                pattern = ()
                signs = x[::2]
            else:
                pattern = tuple(tuple(sorted(g[j:j+2])) for g in groups for j in range(0,r,2))
                signs = tuple(g[j] for g in groups for j in range(0,r-1,2) if g[j]!=g[j+1])
            counts[pattern][signs] += 1
        assert counts
        for cond in counts.values():
            assert len(set(cond.values()))==1 and len(cond)==2**len(next(iter(cond)))
            cases += 1
    return cases


if __name__=="__main__":
    for r in (1,2,3,4,5,6,7,8,9,11,12,16):
        print(r, test(r))
    print(masks(), "fair conditional orientation checks")
