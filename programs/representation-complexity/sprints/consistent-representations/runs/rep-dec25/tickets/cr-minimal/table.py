"""Generate certified dyadic input for port.cpp with the cr-rate enclosures."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cr-rate"))
from single import Box, S, certificate

N, U = 1024, 1 << 26
W, _ = certificate()
xyz = sorted(product([1, -1], repeat=3), key=lambda x: -x[0]*x[1]*x[2])


def emit(*args):
    print(*(z for x in args for z in (x.a*U//S, -(-x.b*U//S))))


def V(x):
    return W[xyz.index(tuple(a*x[0] for a in x[1:]))]


def pair_params(t):
    # u is a configuration of the other three signs with positive parity.
    pairs = []
    for u in xyz[:4]:
        p, m = [V(u[:t]+(b,)+u[t:]) for b in [1, -1]]
        pairs.append(((p+m)/2, (p-m)/2))
    return sorted(pairs, key=lambda cd: -cd[1].a)


def main():
    print(N, U)
    for t in (0, 1):
        data = pair_params(t)
        for (v, d), (v1, d1) in zip(data, pair_params(t+2)):
            assert (v.a, v.b, d.a, d.b) == (v1.a, v1.b, d1.a, d1.b)
            assert d.mag()*100 < 102*S
            emit(v.exp()/2, d)
    # K = sqrt(cosh(2x)), K' = sinh(2x)/K, K'' = K+1/K^3.
    for j in range(10*N+1):
        t = Box(j)/N
        e, f = t.exp(), (-t).exp()
        m = (e-f)/(e+f)
        ent = (e+f).ln()-t*m
        emit(m, ent)
        if j == 10*N:
            assert m.a*U > (U-1)*S and ent.b*U < 4*S
        if j <= N:
            k = (((e*e+f*f)/2).ln()/2).exp()
            emit(k, (e*e-f*f)/(2*k))
            if j == N:
                assert (sum(x.exp() for x in W)*(e+f)/2).b < k.a
    for j in range(-3*N, 4*N+1):
        emit((Box(j)/N).exp())


if __name__ == "__main__":
    main()
