"""Enumerate singular and nonsingular branch tests with a private tape on each side."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import log2, fsum


def entropy(table):
    def h(columns):
        marginal = defaultdict(Q)
        for event, p in table:
            marginal[tuple(event[i] for i in columns)] += p
        return fsum(-float(v)*log2(v) for v in marginal.values() if v)

    def cond(a, b=""):
        return h(a+b)-h(b)

    def info(a, b, c=""):
        return cond(a, c)-cond(a, c+b)
    return cond, info


def run(n, l, kind, deterministic):
    words = list(product(range(2), repeat=n))
    masks = [s for s in words if sum(s) == l]
    flags = [(1,)*n] if deterministic else words
    actual, ideal = defaultdict(Q), defaultdict(Q)
    records = []
    for s in masks:
        xs = [x for x in words if kind == 0 or x == s or (
            kind == 1 and all(not si or xi for xi, si in zip(x, s)))]
        for x in xs:
            for flag in flags:
                p = Q(1, len(masks)*len(xs)*len(flags))
                def report(word):
                    return tuple(-1 if not si else wi if fi else 2
                                 for wi, si, fi in zip(word, s, flag))
                ideal[x,s,report(x)] += p
                for seed, a_tape, b_tape in product(range(2), repeat=3):
                    # Bob can encode a deterministic or a randomized mask copy.
                    b = (s[0] & seed) ^ b_tape
                    # Alice may choose a deliberately incorrect payload.
                    a = x if a_tape or (b and x[0]) else (1-x[0],)+x[1:]
                    # Bob's private tape affects both his message and decoder.
                    z = report(a if b_tape or not seed else (0,)*n)
                    actual[x,s,z] += p/8
                    records.append((dict(x=x,s=s,z=z,j=seed,b=b,a=a,
                                         r=a_tape,t=(b_tape,flag)), p/8))
    ratio = {k:min(1, ideal[k]/p) for k,p in actual.items()}
    alpha = sum(actual[k]*ratio[k] for k in actual)
    assert Q(1,4) <= alpha <= 1
    big, small = [], []
    for e, p in records:
        x,s,z = e['x'],e['s'],e['z']
        w = p*ratio[x,s,z]/alpha
        if not w:
            continue
        big.append((e, w))
        for i in range(n):
            small.append((dict(x=x[i],s=s[i],z=z[i],
                               u=(i,x[:i],s[i+1:],e['j'],e['b']),v=e['a']),w/n))
    assert sum(w for _,w in big) == sum(w for _,w in small) == 1
    H, I = entropy(big)
    h, info = entropy(small)
    d = log2((n+1)/alpha)
    rev, fwd = n*info("s","uv","x"), n*info("x","uv","s")
    one, both = n*info("z","u","xs"), n*info("z","uv","xs")
    x = n*h("x","s")-H("x","s")
    s = n*h("s","x")-H("s","x")
    o = n*h("z","xs")-H("z","xs")
    b, a, z = I("x","jb","s"), I("s","a","xjb"), I("x","z","sjba")
    r, f = I("s","jb","x"), I("x","a","sjb")
    err = 1e-10
    assert min(x,s,o) >= -err and s+o <= d+err and x+b+a+z <= d+err
    leak = n*(info("x","u","s")+info("s","v","xu")+info("x","z","suv"))
    assert leak <= x+b+a+z+err
    assert rev <= s+r+a+err and fwd <= x+b+f+err
    assert one <= o+I("z","jb","xs")+err and both <= o+I("z","jba","xs")+err
    assert rev+one <= H("jb")+2*d+err
    assert rev+fwd+both <= H("jba")+2*d+err
    assert rev <= I("s","ba","xjr")+d+err
    assert fwd <= I("x","ba","sjt")+d+err
    return float(alpha), leak, one


if __name__ == "__main__":
    cases = [run(n, l, k, det) for n in range(2,5) for l in range(1,n)
             for k,det in product(range(3),range(2))]
    assert max(c[1] for c in cases) > 0.01
    print(len(cases), "tilts, ranges (mass, Markov leakage, first report charge)")
    print([(min(v),max(v)) for v in zip(*cases)])
