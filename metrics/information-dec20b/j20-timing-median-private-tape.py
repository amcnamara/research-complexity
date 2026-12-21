"""Finite checks of the conditional pilot and the adaptive test derivative."""
from fractions import Fraction as Q
from itertools import product
from math import comb, exp
import numpy as np


def channels():
    checks = 0
    a = Q(2, 5)
    for i in range(24):
        for j in range(i+1, 25):
            u, v = Q(i, 24), Q(j, 24)
            if 2*v > 3*u or 2*(1-u) > 3*(1-v):
                continue
            left = u-a*(v-u)/(1-2*a)
            right = v+a*(v-u)/(1-2*a)
            assert 0 <= left <= right <= 1
            for k in range(i, j+1):
                p = Q(k, 24)
                r = a+(p-u)*(1-2*a)/(v-u)
                assert a <= r <= 1-a and (1-r)*left+r*right == p
                checks += 1
    return checks


def posterior():
    # Two windows, two exchangeable slots each, one cyclic level per window.
    # Explicitly condition on all pilot bits, then vary the second-batch law.
    rng = np.random.default_rng(4002)
    atoms = np.array(list(product(range(4), repeat=4)))
    idx = np.arange(4)
    groups = [0, 0, 1, 1]
    checks = 0
    gap = 0.
    for _ in range(12):
        responses = rng.uniform(.39, .61, (2, 4, 5))
        responses[1, 2] = responses[1, 3]  # some identical channel rows
        x = rng.integers(4, size=2)
        slopes = np.array([[float(a == (u-1) % 4)-float(a == (u+1) % 4)
                            for a in range(4)] for u in x])
        sig = slopes[groups, :]
        cond = responses[groups, :, :]
        mean = cond.mean(axis=1)
        q = cond[idx, atoms, :].mean(axis=1)
        for bits in product([0, 1], repeat=3):
            signs = 2*np.array(bits)-1
            baseline = .5+signs*(mean[:, :3].mean(axis=0)-.5)
            like = np.prod(.5+signs*(q[:, :3]-.5), axis=1)
            A = signs*(cond[:, :, :3]-mean[:, None, :3])/(4*baseline)
            S = A[idx, atoms, :].sum(axis=1)
            assert np.allclose(np.prod(1+S, axis=1), like/baseline.prod())
            residual = np.exp((np.log1p(S)-S).sum(axis=1))
            z = A.sum(axis=2)
            second = q[:, 3] if sum(bits) % 2 else (1-q[:, 4])
            for theta in [-.2, -.1, 0, .1, .2]:
                rho = .25 + theta*sig
                prior = rho[idx, atoms].prod(axis=1)
                post = prior*like
                post /= post.sum()
                tilt = rho*np.exp(z)
                tilt /= tilt.sum(axis=1)[:, None]
                alt = tilt[idx, atoms].prod(axis=1)*residual
                assert np.max(abs(alt/alt.sum()-post)) < 1.e-12
                f = second @ post
                proj = np.array([np.bincount(atoms[:, i], weights=(second-f)*post)
                                 for i in idx])/rho
                assert np.max(abs(proj[::2]-proj[1::2])) < 1.e-12
                analytic = (proj*sig).sum()

                def m(t):
                    raw = (.25+t*sig)[idx, atoms].prod(axis=1)*like
                    return (raw @ second)/raw.sum()

                num = (m(theta+1.e-6)-m(theta-1.e-6))/(2.e-6)
                assert abs(num-analytic) < 1.e-8
                wrong = (second*post @ (sig[idx, atoms]/rho[idx, atoms]).sum(axis=1))
                gap = max(gap, abs(wrong-analytic))
                checks += 1
    assert gap > .01
    return checks, gap


def covariance():
    # Symmetric Bernoulli labels of size 1/sqrt(n); the Gaussian limit in (11)
    # gives Var(sum) -> 1/2 for f(x)=exp(-x^2/2).
    rows = []
    for n in [2, 4, 16, 64, 256, 1024]:
        z = second = 0.
        for j in range(n+1):
            x = (2*j-n)/n**.5
            wt = (comb(n, j)/2**n)*exp(-x*x/2)
            z += wt
            second += wt*x*x
        var = second/z
        # Difference of two slots, normalized to unit variance under product.
        contrast = (n-var)/(n-1)
        assert abs(var-.5) <= 1/n and 1 < contrast < 1+1.1/n
        rows.append((n, var, contrast))
    return rows


def tensor():
    rng = np.random.default_rng(914)
    checks = 0
    for n in range(1, 9):
        for _ in range(20):
            t = 3
            bas, atom, other = rng.uniform(.39, .61, (3, n))
            fixed = (bas+(t-1)*other)/t
            alt = (atom+(t-1)*other)/t
            y = np.array(list(product([0, 1], repeat=n)))
            f = rng.uniform(-1, 1, size=len(y))

            def weights(a):
                return np.prod(np.where(y, a, 1-a), axis=1)

            # Use unit centered Bernoulli bases at the reference and at fixed.
            cols = (y-fixed)/np.sqrt(fixed*(1-fixed))
            coef = np.array([np.prod(cols[:, row > 0], axis=1) @ (weights(fixed)*f)
                             for row in y])
            u = np.prod(np.where(y, np.sqrt(bas*(1-bas)/(2*fixed*(1-fixed))), 1),
                        axis=1)*coef
            phi = np.prod(np.where(y, np.sqrt(2)*(atom-bas)/(t*np.sqrt(bas*(1-bas))), 1),
                          axis=1)
            assert u@u <= 1+1.e-12
            assert abs(u@phi-weights(alt)@f) < 1.e-12
            checks += 1
    return checks


if __name__ == "__main__":
    print("binary channels", channels())
    print("conditional derivatives, largest uncentered error", posterior())
    print("covariance limiting check", covariance())
    print("tensor contractions", tensor())
