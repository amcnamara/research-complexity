"""Rebuild the deployed code on near-dependent rational inputs. Python 3.13."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from random import Random
import runpy

module = runpy.run_path(str(Path(__file__).with_name("j20-mix-profile-deployment.py")))
Code = module["Code"]
dot = module["dot"]
mv = module["mv"]


def skew(d):
    # Stereographic coordinates give exact unit Frobenius norm.
    a, t, s = F(1, 4), F(1, 2**d), F(1, 2**20)
    m = a*a+t*t+(t*s)**2
    return [[F(v)/(1+m) for v in row] for row in
            ((1-m, 2*a, 0), (0, 2*t, 0), (0, 2*t*s, 0))]


def check_code():
    total = 0
    for d in (40, 256, 1024, 4096):
        A = skew(d)
        eps = F(1, 4)
        c = Code(A, eps)
        assert c.pin == [0, 1] and c.free == [2] and c.K == 1
        assert [[dot(u, v) for v in zip(*c.V)] for u in zip(*c.U)] == A
        assert sum(dot(v, v) for v in c.V) <= 4
        e = Random(d)
        r = Random(d+1)
        for _ in range(4):
            label = c.address(e.getrandbits)
            assert label[0] == "1"
            decoder = Code(A, eps)
            w, pins = decoder.unpack(label)
            y = decoder.decode(label, r.getrandbits)
            assert y[:2] == pins
            for signs in product((-1, 1), repeat=2):
                def score(last):
                    v = mv(decoder.U, [*signs, last])
                    return -c.beta*sum((u-z)**2 for u, z in zip(v, w))/2
                center = mv(decoder.U, [*signs, 0])
                free_col = [row[2] for row in decoder.U]
                field = dot(free_col, [z-u for z, u in zip(w, center)])
                assert score(1)-score(-1) == 2*c.beta*field
                total += 1
    print("ill-conditioned frame and pin odds checks", total)


def check_weights():
    # One normal sublaw, a rare nearly singular one, and a rounded-away law.
    checked = 0
    for d in range(4, 32):
        u = F(1, 2**d)
        masses = (F(1, 2), F(1, 4), F(1, 4))
        ideal = ((F(1, 2), F(1, 4)), (u, u/2), (u/4, u/8))
        actual = [(a//u*u, b//u*u) for a, b in ideal]
        accept = sum(m*sum(a) for m, a in zip(masses, actual))
        assert accept >= F(1, 5)
        for cap in (1, 3, 12, 31):
            for max_trials in (1, 3, 9):
                reach = sum((1-accept)**i for i in range(max_trials))
                tail = shift = F(0)
                for m, a, f in zip(masses, actual, ideal):
                    weight = reach*m*sum(a)
                    if not weight:
                        continue
                    tv = abs(a[0]/sum(a)-f[0]/sum(f))
                    shift += weight*tv
                    tail += weight*(1-sum(a))**cap
                assert shift <= 10*u and tail <= F(5, cap+1)
                checked += 1
    print("finite deployed-address checks", checked)


if __name__ == "__main__":
    check_code()
    check_weights()
